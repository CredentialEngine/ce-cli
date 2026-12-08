"""CSV processing for bulk DID upload.

Two phases, mirroring the CLI commands:

  ce iir challenge bulk-sign
      - CTID format validation
      - Algorithm check (Ed25519 or RS256, required on every row)
      - Membership check
      - Registry lookup
      - DID classification + validation
      - Verification method check
      - Challenge creation
      - JWT signing + local verification, by Algorithm:
          Ed25519 -> ce.implementations.iir.challenge_sign_ed25519
          RS256   -> ce.implementations.iir.challenge_sign_rs256
      - writes Output CSV and Errors CSV

  ce iir issuer-did publish
      - JWT signature verification
      - Save challenge token
      - Submit issuer to IIR
      - writes PublishErrors CSV
"""

from __future__ import annotations

import csv
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import click

from ce.implementations.iir import challenge_sign_ed25519 as _ed25519
from ce.implementations.iir import challenge_sign_rs256 as _rs256
from ce.implementations.iir.did_ops import (
    ALGORITHM_RS256,
    call_create_challenges,
    call_get_organization_iir_detail,
    call_get_registry_resource,
    call_is_user_member,
    call_save_challenge_token,
    call_submit_to_iir,
    call_validate_did_key,
    call_validate_did_web,
    call_verify_jwt_signature,
    classify_did,
    merge_autofill,
    validate_algorithm,
    validate_ctid,
    validate_date,
    validate_did_key_prefix,
    validate_verification_method,
)
from ce.implementations.utils.display import new_console, plain_table

console = new_console()
err_console = new_console(stderr=True)


OUTPUT_FIELDS = [
    "CTID",
    "DID",
    "VerificationMethod",
    "Algorithm",
    "Challenge",
    "ProofJWT",
    "ValidFrom",
    "ValidUntil",
]
ERROR_FIELDS = ["CTID", "DID", "VerificationMethod", "Algorithm", "Error"]
PUBLISH_ERR_FIELDS = [
    "CTID",
    "DID",
    "VerificationMethod",
    "Algorithm",
    "Challenge",
    "Error",
]


def is_pem_text(value: str) -> bool:
    """True when value is PEM key text (real or literal \\n line breaks), not a path."""
    return "-----BEGIN" in value or "\\n" in value


def resolve_private_key(algorithm: str, private_key: str, csv_folder: Path) -> str:
    if algorithm != ALGORITHM_RS256:
        return private_key
    if is_pem_text(private_key):
        return private_key

    candidate = csv_folder / Path(private_key).expanduser()
    if _rs256.is_existing_file(str(candidate)):
        return str(candidate)
    return private_key


def sign_challenge(
    algorithm: str,
    private_key: str,
    kid: str,
    payload: dict[str, Any],
    csv_folder: Path,
) -> str:
    if algorithm == ALGORITHM_RS256:
        key_value = resolve_private_key(algorithm, private_key, csv_folder)
        return _rs256.sign_and_verify(key_value, kid, payload)

    if is_pem_text(private_key):
        raise click.ClickException(
            "PrivateKey looks like an RSA/PEM key but Algorithm is Ed25519. "
            "Use RS256 for RSA keys."
        )
    return _ed25519.sign_and_verify(private_key, kid, payload)


def run_generate(
    input_path: str,
    output_path: str,
    errors_path: str,
    access_token: str,
    env,
    user_id: str,
) -> tuple[int, int]:
    """Validate membership, registry, DIDs, create challenges, sign JWTs.

    Steps per row:
      1. Validate CTID format (and ValidFrom / ValidUntil)
      2. Algorithm check        — Ed25519 or RS256, required on every row
      3. Membership check       — is the user a member of this org?
      4. Registry check         — is the CTID published in the registry?
      5. Classify DID + did:key key type check (multicodec vs Algorithm)
      6. DID API validation
      7. Validate verification method
      8. Create challenge
      9. Sign JWT with the Algorithm's implementation, then verify it locally

    PrivateKey per Algorithm:
      Ed25519  multibase seed (z...)
      RS256    PEM key file path (relative paths are read from the CSV's folder),
               PEM text with literal \\n line breaks, or bare base64

    Returns (ok_count, error_count).
    """
    input_file = Path(input_path)
    output_file = Path(output_path)
    errors_file = Path(errors_path)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with input_file.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        norm_map = {field: field.strip().lower() for field in (reader.fieldnames or [])}
        rows = [
            {norm_map[k]: (v.strip() if v is not None else "") for k, v in row.items()}
            for row in reader
        ]

    missing = [
        c for c in ("ctid", "did", "verificationmethod") if c not in norm_map.values()
    ]
    if missing:
        raise ValueError(f"Missing required CSV column(s): {', '.join(missing)}")

    ok_rows: list[dict] = []
    error_rows: list[dict] = []
    total = len(rows)

    table = plain_table(
        ["#", "CTID", "Member", "Registry", "DID type", "Result"],
        widths=[4, 44, 8, 10, 10, 36],
    )

    console.print(f"\nProcessing {total} row(s) from '{input_path}'…\n")

    for i, row in enumerate(rows, 1):
        ctid = row.get("ctid", "")
        did = row.get("did", "")
        vm = row.get("verificationmethod", "")
        alg = row.get("algorithm", "")
        privkey = row.get("privatekey", "")
        valid_from = row.get("validfrom", "")
        valid_until = row.get("validuntil", "")
        did_type = "unknown"
        error = ""
        member_icon = "-"
        registry_icon = "-"

        def fail(reason: str) -> None:
            nonlocal error
            error = reason

        ctid_ok, ctid_err = validate_ctid(ctid)
        if not ctid_ok:
            fail(ctid_err)

        if not error:
            ok, err, valid_from = validate_date(valid_from, "ValidFrom")
            if not ok:
                fail(err)
        if not error:
            ok, err, valid_until = validate_date(valid_until, "ValidUntil")
            if not ok:
                fail(err)
        if not error:
            ok, err = validate_algorithm(alg)
            if not ok:
                fail(err)

        if not error:
            ok, err = call_is_user_member(
                user_id, ctid, access_token, env.publisher_base, env.ssl_verify
            )
            member_icon = "ok" if ok else "fail"
            if not ok:
                fail(err)

        if not error:
            ok, _registry_data, err = call_get_registry_resource(
                ctid, access_token, env.publisher_base, env.ssl_verify
            )
            registry_icon = "ok" if ok else "fail"
            if not ok:
                fail(err)

        if not error:
            did_type, type_err = classify_did(did)
            if type_err:
                fail(type_err)
            elif did_type == "did:key":
                ok, err = validate_did_key_prefix(did, alg)
                if not ok:
                    fail(err)

        api_vm_ids: list[str] = []
        if not error:
            if did_type == "did:key":
                ok, data, err = call_validate_did_key(
                    did, alg, access_token, env.publisher_base, env.ssl_verify
                )
            else:
                ok, data, err = call_validate_did_web(
                    did, access_token, env.publisher_base, env.ssl_verify
                )
            if not ok:
                fail(err)
            else:
                api_vm_ids = (
                    data.get("VerificationMethodIds")
                    or data.get("verificationMethodIds")
                    or []
                )

        if not error:
            ok, err = validate_verification_method(vm, did, api_vm_ids)
            if not ok:
                fail(err)

        challenge_uuid = ""
        challenge_payload = {}
        if not error:
            ok, challenges_list, err = call_create_challenges(
                ctid, [vm], access_token, env.publisher_base, env.ssl_verify
            )
            if not ok:
                fail(err)
            elif not challenges_list:
                fail("createChallenges returned no challenges")
            else:
                challenge = next(
                    (
                        c
                        for c in challenges_list
                        if (c.get("Did") or c.get("did")) == vm
                    ),
                    challenges_list[0],
                )
                challenge_uuid = challenge.get("Challenge") or challenge.get(
                    "challenge", ""
                )
                challenge_payload = {
                    "did": challenge.get("Did") or challenge.get("did", did),
                    "challenge": challenge_uuid,
                    "aud": challenge.get("Aud") or challenge.get("aud", ""),
                    "iat": challenge.get("Iat") or challenge.get("iat", 0),
                    "exp": challenge.get("Exp") or challenge.get("exp", 0),
                    "ctid": ctid,
                }

        proof_jwt = ""
        if not error:
            if not privkey:
                fail("PrivateKey is required for JWT signing")
            else:
                try:
                    proof_jwt = sign_challenge(
                        alg,
                        privkey,
                        vm,
                        challenge_payload,
                        input_file.parent,
                    )
                except click.ClickException as e:
                    fail(f"JWT signing failed: {e.format_message()}")
                except Exception as e:  # noqa: BLE001 - isolate signing failures to the current CSV row.
                    fail(f"JWT signing failed: {e}")

        ctid_short = (ctid[:42] + "…") if len(ctid) > 43 else ctid

        if not error:
            result = f"ok {challenge_uuid[:20]}…"
            ok_rows.append(
                {
                    "CTID": ctid,
                    "DID": did,
                    "VerificationMethod": vm,
                    "Algorithm": alg,
                    "Challenge": challenge_uuid,
                    "ProofJWT": proof_jwt,
                    "ValidFrom": valid_from,
                    "ValidUntil": valid_until,
                }
            )
        else:
            result = f"fail {error[:36]}"
            error_rows.append(
                {
                    "CTID": ctid,
                    "DID": did,
                    "VerificationMethod": vm,
                    "Algorithm": alg,
                    "Error": error,
                }
            )

        table.add_row(str(i), ctid_short, member_icon, registry_icon, did_type, result)

    console.print(table)

    with output_file.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(ok_rows)

    with errors_file.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=ERROR_FIELDS)
        writer.writeheader()
        writer.writerows(error_rows)

    console.print(f"\n{len(ok_rows)} succeeded: {output_file}")
    if error_rows:
        console.print(f"{len(error_rows)} failed: {errors_file}")
        console.print(
            f"  Fix errors and rerun: "
            f"ce iir challenge bulk-sign --csv {errors_file.name}"
        )

    return len(ok_rows), len(error_rows)


def run_upload(
    output_path: str,
    publish_errors_path: str,
    access_token: str,
    env,
    yes: bool = False,
) -> None:

    output_file = Path(output_path)
    publish_err_file = Path(publish_errors_path)

    if not output_file.exists() or output_file.stat().st_size == 0:
        console.print("\nOutput file is empty or missing — nothing to upload.")
        return

    with output_file.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        console.print("Output CSV has no rows.")
        return

    if not yes:
        import click

        click.confirm(
            f"\n  Publish {len(rows)} issuer(s) from '{output_path}'?", abort=True
        )

    publish_error_rows: list[dict] = []

    table = plain_table(["#", "CTID", "JWT", "Publish"], widths=[4, 44, 6, 9])

    console.print(f"\nPublishing {len(rows)} issuer(s)…\n")

    for i, row in enumerate(rows, 1):
        ctid = row["CTID"]
        did = row["DID"]
        proof_jwt = row["ProofJWT"]
        challenge_uuid = row["Challenge"]
        vm = row["VerificationMethod"]
        alg = row.get("Algorithm", "")
        valid_from = row.get("ValidFrom", "")
        valid_until = row.get("ValidUntil", "")
        ctid_short = (ctid[:42] + "…") if len(ctid) > 43 else ctid
        pub_error = ""
        publish_icon = "-"

        def pub_fail(reason: str) -> None:
            nonlocal pub_error
            pub_error = reason

        ok, err = call_verify_jwt_signature(
            proof_jwt, challenge_uuid, access_token, env.publisher_base, env.ssl_verify
        )
        jwt_icon = "ok" if ok else "fail"
        if not ok:
            pub_fail(err)

        if not pub_error:
            ok, err = call_save_challenge_token(
                ctid,
                challenge_uuid,
                proof_jwt,
                access_token,
                env.publisher_base,
                env.ssl_verify,
            )
            if not ok:
                pub_fail(err)

        if not pub_error:
            ok, registry_data, err = call_get_registry_resource(
                ctid, access_token, env.publisher_base, env.ssl_verify
            )
            if not ok:
                pub_fail(err)
            else:
                ok_acc, accounts_data, _acc_err = call_get_organization_iir_detail(
                    ctid, access_token, env.publisher_base, env.ssl_verify
                )
                if not ok_acc:
                    accounts_data = {}

                merged = merge_autofill(registry_data, accounts_data)
                ok, err = call_submit_to_iir(
                    ctid,
                    did,
                    merged["name"],
                    merged["legal_name"],
                    merged["registry_uri"],
                    merged["subject_webpage"],
                    access_token,
                    env.publisher_base,
                    env.ssl_verify,
                    logo_uri=merged["image"],
                    logo_base64=merged["logo_base64"],
                    valid_from=valid_from,
                    valid_until=valid_until,
                )
                publish_icon = "ok" if ok else "fail"
                if not ok:
                    pub_fail(err)

        if pub_error:
            publish_error_rows.append(
                {
                    "CTID": ctid,
                    "DID": did,
                    "VerificationMethod": vm,
                    "Algorithm": alg,
                    "Challenge": challenge_uuid,
                    "Error": pub_error,
                }
            )

        table.add_row(str(i), ctid_short, jwt_icon, publish_icon)

    console.print(table)

    with publish_err_file.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=PUBLISH_ERR_FIELDS)
        writer.writeheader()
        writer.writerows(publish_error_rows)

    ok_count = len(rows) - len(publish_error_rows)
    console.print(f"\n{ok_count} published successfully.")
    if publish_error_rows:
        console.print(f"{len(publish_error_rows)} error(s): {publish_err_file}")


def default_csv_names(input_path: str, prefixes: tuple[str, ...]) -> tuple[str, ...]:
    """<prefix>-<input stem>-<UTC>.csv for each prefix, all with one timestamp."""
    stem = Path(input_path).stem
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    return tuple(f"{prefix}-{stem}-{timestamp}.csv" for prefix in prefixes)
