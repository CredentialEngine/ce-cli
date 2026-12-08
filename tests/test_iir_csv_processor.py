"""Bulk signing and publishing tests using local CSVs and mocked API boundaries."""

import csv
from types import SimpleNamespace
from unittest.mock import Mock

import base58
import click
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from ce.implementations.iir import csv_processor as processor

CTID = "ce-12345678-1234-1234-1234-123456789abc"
DID = "did:web:example.org"
VM = DID + "#key"
ED25519_VM = DID + "#key-1"
RSA_VM = DID + "#key-2"
ENV = SimpleNamespace(publisher_base="https://api.example", ssl_verify=True)

REAL_SIGN_CHALLENGE = processor.sign_challenge


pytestmark = pytest.mark.unit


def write_rows(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def input_row(**overrides):
    row = {
        "CTID": CTID,
        "DID": DID,
        "VerificationMethod": VM,
        "Algorithm": "Ed25519",
        "PrivateKey": "fixture",
        "ValidFrom": "01/01/2026",
        "ValidUntil": "01/01/2027",
    }
    row.update(overrides)
    return row


def run_generate(tmp_path, rows):
    source, signed, errors = [
        tmp_path / name for name in ("input.csv", "signed.csv", "errors.csv")
    ]
    write_rows(source, rows)
    counts = processor.run_generate(
        str(source), str(signed), str(errors), "fixture", ENV, "user"
    )
    return counts, read_rows(signed), read_rows(errors)


def challenges_for(vm_ids, token, base, ssl_verify):
    del token, base, ssl_verify
    return True, [{"did": vm, "challenge": f"challenge-for-{vm}"} for vm in vm_ids], ""


@pytest.fixture
def operations(monkeypatch):
    values = {
        "call_is_user_member": (True, ""),
        "call_get_registry_resource": (True, {"Name": "Example"}, ""),
        "call_validate_did_key": (True, {"verificationMethodIds": []}, ""),
        "call_validate_did_web": (
            True,
            {"verificationMethodIds": [VM, ED25519_VM, RSA_VM]},
            "",
        ),
        "call_create_challenges": (
            True,
            [{"did": VM, "challenge": "example-challenge"}],
            "",
        ),
        "sign_challenge": "fixture-proof",
        "call_verify_jwt_signature": (True, ""),
        "call_save_challenge_token": (True, ""),
        "call_get_organization_iir_detail": (True, {"LegalName": "Example Legal"}, ""),
        "call_submit_to_iir": (True, ""),
    }
    mocks = {name: Mock(return_value=value) for name, value in values.items()}
    for name, mock in mocks.items():
        monkeypatch.setattr(processor, name, mock)
    return mocks


@pytest.mark.parametrize(
    "failure,result",
    [
        (None, None),
        ("call_is_user_member", (False, "membership denied")),
        ("call_get_registry_resource", (False, {}, "not found")),
        ("call_validate_did_web", (False, {}, "invalid DID")),
        ("call_create_challenges", (False, [], "challenge failure")),
        ("call_create_challenges", (True, [], "")),
        ("sign_challenge", click.ClickException("DID resolution error: no match")),
        ("sign_challenge", ValueError("bad key")),
    ],
)
def test_generate_rows(tmp_path, operations, failure, result):
    if failure:
        if isinstance(result, Exception):
            operations[failure].side_effect = result
        else:
            operations[failure].return_value = result
    counts, signed, errors = run_generate(tmp_path, [input_row()])
    if failure:
        assert counts == (0, 1)
        assert not signed
        assert errors[0]["Error"]
        assert errors[0]["Algorithm"] == "Ed25519"
    else:
        assert counts == (1, 0)
        assert not errors
        row = signed[0]
        assert row["ProofJWT"] == "fixture-proof"
        assert row["ValidFrom"] == "2026-01-01T00:00:00Z"
        assert row["Challenge"] == "example-challenge"
        assert row["Algorithm"] == "Ed25519"


def test_signing_click_error_message_is_written_to_errors_csv(tmp_path, operations):
    operations["sign_challenge"].side_effect = click.ClickException(
        "DID resolution error: no match"
    )
    _, _, errors = run_generate(tmp_path, [input_row()])
    assert errors[0]["Error"] == "JWT signing failed: DID resolution error: no match"


@pytest.mark.parametrize("algorithm", ["Ed25519", "RS256"])
def test_generate_passes_algorithm_and_csv_folder_to_signer(
    tmp_path, operations, algorithm
):
    counts, signed, _ = run_generate(
        tmp_path, [input_row(Algorithm=algorithm, PrivateKey="keys/key.pem")]
    )
    assert counts == (1, 0)
    assert signed[0]["Algorithm"] == algorithm

    args = operations["sign_challenge"].call_args.args
    assert args[0] == algorithm
    assert args[1] == "keys/key.pem"
    assert args[2] == VM
    assert args[3]["challenge"] == "example-challenge"
    assert args[3]["ctid"] == CTID
    assert args[4] == tmp_path


def test_did_web_with_ed25519_and_rsa_keys_signs_each_row_with_its_algorithm(
    tmp_path, operations
):
    operations["call_create_challenges"].side_effect = lambda ctid, vm_ids, *rest: (
        challenges_for(vm_ids, *rest)
    )
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(VerificationMethod=ED25519_VM, Algorithm="Ed25519"),
            input_row(VerificationMethod=RSA_VM, Algorithm="RS256"),
        ],
    )
    assert counts == (2, 0)
    assert not errors
    assert [(r["VerificationMethod"], r["Algorithm"]) for r in signed] == [
        (ED25519_VM, "Ed25519"),
        (RSA_VM, "RS256"),
    ]
    calls = [c.args[:3] for c in operations["sign_challenge"].call_args_list]
    assert calls == [
        ("Ed25519", "fixture", ED25519_VM),
        ("RS256", "fixture", RSA_VM),
    ]


@pytest.mark.parametrize(
    "field,value",
    [
        ("CTID", "invalid"),
        ("ValidFrom", "invalid"),
        ("DID", "invalid"),
        ("VerificationMethod", ""),
        ("PrivateKey", ""),
        ("Algorithm", ""),
        ("Algorithm", "RSA"),
        ("Algorithm", "secp256k1"),
    ],
)
def test_invalid_input_row(tmp_path, operations, field, value):
    row = input_row(ValidFrom="", ValidUntil="")
    row[field] = value
    counts, _, errors = run_generate(tmp_path, [row])
    assert counts == (0, 1)
    assert errors[0]["Error"]
    operations["sign_challenge"].assert_not_called()


@pytest.mark.parametrize("value", ["", "RSA"])
def test_algorithm_is_checked_before_any_api_call(tmp_path, operations, value):
    _, _, errors = run_generate(tmp_path, [input_row(Algorithm=value)])
    assert "Ed25519, RS256" in errors[0]["Error"]
    operations["call_is_user_member"].assert_not_called()
    operations["call_validate_did_web"].assert_not_called()


def test_csv_files_are_written_as_utf8_with_bom(tmp_path, operations):
    failing = tmp_path / "failing"
    failing.mkdir()
    run_generate(failing, [input_row(Algorithm="")])

    errors_bytes = (failing / "errors.csv").read_bytes()
    assert errors_bytes.startswith(b"\xef\xbb\xbf")
    assert "Algorithm is required \u2014 must be one of" in errors_bytes.decode(
        "utf-8-sig"
    )

    passing = tmp_path / "passing"
    passing.mkdir()
    run_generate(passing, [input_row()])
    assert (passing / "signed.csv").read_bytes().startswith(b"\xef\xbb\xbf")


def test_publish_errors_csv_is_written_as_utf8_with_bom(tmp_path, operations):
    signed, errors = tmp_path / "signed.csv", tmp_path / "errors.csv"
    write_rows(
        signed,
        [
            {
                "CTID": CTID,
                "DID": DID,
                "VerificationMethod": VM,
                "Challenge": "example-challenge",
                "ProofJWT": "fixture-proof",
            }
        ],
    )
    operations["call_verify_jwt_signature"].return_value = (False, "bad \u2014 proof")
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    errors_bytes = errors.read_bytes()
    assert errors_bytes.startswith(b"\xef\xbb\xbf")
    assert "bad \u2014 proof" in errors_bytes.decode("utf-8-sig")


def test_did_web_row_without_algorithm_column_fails(tmp_path, operations):
    row = input_row()
    del row["Algorithm"]
    counts, _, errors = run_generate(tmp_path, [row])
    assert counts == (0, 1)
    assert "Algorithm is required" in errors[0]["Error"]


PEM_TEXT = "-----BEGIN PRIVATE KEY-----\nMIIE\n-----END PRIVATE KEY-----"


class TestResolvePrivateKey:
    def test_rs256_relative_path_is_read_from_csv_folder(self, tmp_path, monkeypatch):
        csv_folder = tmp_path / "batch"
        (csv_folder / "keys").mkdir(parents=True)
        key_file = csv_folder / "keys" / "rsa.pem"
        key_file.write_text("pem", encoding="utf-8")
        monkeypatch.chdir(tmp_path)

        resolved = processor.resolve_private_key("RS256", "keys/rsa.pem", csv_folder)
        assert resolved == str(key_file)

    def test_rs256_absolute_path_is_kept(self, tmp_path):
        key_file = tmp_path / "rsa.pem"
        key_file.write_text("pem", encoding="utf-8")
        resolved = processor.resolve_private_key(
            "RS256", str(key_file), tmp_path / "other"
        )
        assert resolved == str(key_file)

    def test_rs256_path_not_in_csv_folder_is_passed_on(self, tmp_path):
        resolved = processor.resolve_private_key("RS256", "missing.pem", tmp_path)
        assert resolved == "missing.pem"

    @pytest.mark.parametrize(
        "value",
        [PEM_TEXT, "-----BEGIN PRIVATE KEY-----\\nMIIE\\n-----END PRIVATE KEY-----"],
    )
    def test_rs256_pem_text_is_unchanged(self, tmp_path, value):
        assert processor.resolve_private_key("RS256", value, tmp_path) == value

    def test_ed25519_value_is_unchanged(self, tmp_path):
        (tmp_path / "zSeed").write_text("x", encoding="utf-8")
        assert processor.resolve_private_key("Ed25519", "zSeed", tmp_path) == "zSeed"


class TestSignChallenge:
    @pytest.fixture
    def signers(self, monkeypatch):
        ed = Mock(return_value="ed-jwt")
        rs = Mock(return_value="rs-jwt")
        monkeypatch.setattr(processor._ed25519, "sign_and_verify", ed)
        monkeypatch.setattr(processor._rs256, "sign_and_verify", rs)
        return SimpleNamespace(ed=ed, rs=rs)

    def test_ed25519_uses_ed25519_implementation(self, tmp_path, signers):
        payload = {"did": VM}
        token = processor.sign_challenge("Ed25519", "zSeed", VM, payload, tmp_path)
        assert token == "ed-jwt"
        signers.ed.assert_called_once_with("zSeed", VM, payload)
        signers.rs.assert_not_called()

    def test_rs256_uses_rs256_implementation_with_resolved_path(
        self, tmp_path, signers
    ):
        key_file = tmp_path / "rsa.pem"
        key_file.write_text("pem", encoding="utf-8")
        payload = {"did": VM}
        token = processor.sign_challenge("RS256", "rsa.pem", VM, payload, tmp_path)
        assert token == "rs-jwt"
        signers.rs.assert_called_once_with(str(key_file), VM, payload)
        signers.ed.assert_not_called()

    @pytest.mark.parametrize("value", [PEM_TEXT, "abc\\ndef"])
    def test_ed25519_with_pem_key_is_rejected(self, tmp_path, signers, value):
        with pytest.raises(click.ClickException, match="Use RS256"):
            processor.sign_challenge("Ed25519", value, VM, {}, tmp_path)
        signers.ed.assert_not_called()


def _uvarint(value):
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _did_key(codec, key_bytes):
    return "did:key:z" + base58.b58encode(_uvarint(codec) + key_bytes).decode()


def _vm_for(did_key):
    return f"{did_key}#{did_key[len('did:key:') :]}"


@pytest.fixture
def ed25519_identity():
    sk = Ed25519PrivateKey.generate()
    seed = sk.private_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PrivateFormat.Raw,
        encryption_algorithm=serialization.NoEncryption(),
    )
    pub = sk.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    private_multibase = "z" + base58.b58encode(_uvarint(0x1300) + seed).decode()
    return private_multibase, _did_key(0xED, pub)


@pytest.fixture
def rsa_identity(tmp_path):
    """RSA 2048 key written next to the CSV, plus its did:key (0x1205 + PKCS#1)."""
    sk = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = sk.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    (tmp_path / "rsa-private-key.pem").write_bytes(pem)
    der = sk.public_key().public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.PKCS1,
    )
    return "rsa-private-key.pem", _did_key(0x1205, der), pem.decode()


@pytest.fixture
def rsa_did_key_enabled(monkeypatch):
    """Turn RS256 did:key back on to test the code kept for re-enabling it."""
    monkeypatch.setattr("ce.implementations.iir.did_ops.RSA_DID_KEY_ENABLED", True)


@pytest.fixture
def real_signing(operations, monkeypatch):
    """Use the real sign_challenge; challenges are created for the row's VM."""
    monkeypatch.setattr(processor, "sign_challenge", REAL_SIGN_CHALLENGE)
    operations["call_create_challenges"].side_effect = lambda ctid, vm_ids, *rest: (
        challenges_for(vm_ids, *rest)
    )
    return operations


def _jwt_header(token):
    import base64
    import json

    part = token.split(".")[0]
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))


def test_rs256_did_key_row_is_rejected_while_hidden(
    tmp_path, real_signing, rsa_identity
):
    rsa_key_path, rsa_did, _ = rsa_identity
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=rsa_did,
                VerificationMethod=_vm_for(rsa_did),
                Algorithm="RS256",
                PrivateKey=rsa_key_path,
            )
        ],
    )
    assert counts == (0, 1)
    assert not signed
    assert (
        errors[0]["Error"]
        == "RS256 is supported for did:web only for now. RSA did:key is not supported yet."
    )
    assert errors[0]["Algorithm"] == "RS256"
    real_signing["call_validate_did_key"].assert_not_called()
    real_signing["call_create_challenges"].assert_not_called()


def test_ed25519_did_key_still_signs_while_rsa_did_key_hidden(
    tmp_path, real_signing, ed25519_identity
):
    ed_key, ed_did = ed25519_identity
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=ed_did,
                VerificationMethod=_vm_for(ed_did),
                Algorithm="Ed25519",
                PrivateKey=ed_key,
            )
        ],
    )
    assert errors == []
    assert counts == (1, 0)
    assert _jwt_header(signed[0]["ProofJWT"])["alg"] == "EdDSA"


@pytest.mark.usefixtures("rsa_did_key_enabled")
def test_real_signing_ed25519_and_rs256_did_keys(
    tmp_path, real_signing, ed25519_identity, rsa_identity
):
    ed_key, ed_did = ed25519_identity
    rsa_key_path, rsa_did, _ = rsa_identity
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=ed_did,
                VerificationMethod=_vm_for(ed_did),
                Algorithm="Ed25519",
                PrivateKey=ed_key,
            ),
            input_row(
                DID=rsa_did,
                VerificationMethod=_vm_for(rsa_did),
                Algorithm="RS256",
                PrivateKey=rsa_key_path,
            ),
        ],
    )
    assert errors == []
    assert counts == (2, 0)

    ed_row, rsa_row = signed
    assert _jwt_header(ed_row["ProofJWT"])["alg"] == "EdDSA"
    assert _jwt_header(rsa_row["ProofJWT"])["alg"] == "RS256"
    assert _jwt_header(rsa_row["ProofJWT"])["kid"] == _vm_for(rsa_did)
    assert rsa_row["Algorithm"] == "RS256"


@pytest.mark.usefixtures("rsa_did_key_enabled")
def test_real_signing_rs256_with_literal_newline_pem_in_csv(
    tmp_path, real_signing, rsa_identity
):
    _, rsa_did, pem = rsa_identity
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=rsa_did,
                VerificationMethod=_vm_for(rsa_did),
                Algorithm="RS256",
                PrivateKey=pem.strip().replace("\n", "\\n"),
            )
        ],
    )
    assert errors == []
    assert counts == (1, 0)
    assert _jwt_header(signed[0]["ProofJWT"])["alg"] == "RS256"


@pytest.mark.usefixtures("rsa_did_key_enabled")
def test_real_signing_rsa_did_key_declared_ed25519_fails_before_signing(
    tmp_path, real_signing, rsa_identity
):
    rsa_key_path, rsa_did, _ = rsa_identity
    counts, _, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=rsa_did,
                VerificationMethod=_vm_for(rsa_did),
                Algorithm="Ed25519",
                PrivateKey=rsa_key_path,
            )
        ],
    )
    assert counts == (0, 1)
    assert "mismatch" in errors[0]["Error"]
    real_signing["call_create_challenges"].assert_not_called()


@pytest.mark.usefixtures("rsa_did_key_enabled")
def test_real_signing_wrong_rsa_key_fails_verification(
    tmp_path, real_signing, rsa_identity
):
    _, rsa_did, _ = rsa_identity
    other = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    (tmp_path / "other.pem").write_bytes(
        other.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )
    counts, signed, errors = run_generate(
        tmp_path,
        [
            input_row(
                DID=rsa_did,
                VerificationMethod=_vm_for(rsa_did),
                Algorithm="RS256",
                PrivateKey="other.pem",
            )
        ],
    )
    assert counts == (0, 1)
    assert not signed
    assert errors[0]["Error"].startswith("JWT signing failed:")
    assert errors[0]["Algorithm"] == "RS256"


@pytest.mark.parametrize(
    "failure,result",
    [
        (None, None),
        ("call_verify_jwt_signature", (False, "invalid proof")),
        ("call_save_challenge_token", (False, "save failed")),
        ("call_get_registry_resource", (False, {}, "missing registry")),
        ("call_submit_to_iir", (False, "publish failed")),
        ("call_get_organization_iir_detail", (False, {}, "missing accounts")),
    ],
)
def test_publish_rows(tmp_path, operations, failure, result):
    signed, errors = tmp_path / "signed.csv", tmp_path / "errors.csv"
    write_rows(
        signed,
        [
            {
                "CTID": CTID,
                "DID": DID,
                "VerificationMethod": VM,
                "Challenge": "example-challenge",
                "ProofJWT": "fixture-proof",
            }
        ],
    )
    if failure:
        operations[failure].return_value = result
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    rows = read_rows(errors)
    if failure in (None, "call_get_organization_iir_detail"):
        assert not rows
        operations["call_submit_to_iir"].assert_called_once()
        assert operations["call_submit_to_iir"].call_args.args[2] == "Example"
    else:
        assert len(rows) == 1 and rows[0]["Error"]
        assert rows[0]["Algorithm"] == ""
        if failure != "call_submit_to_iir":
            operations["call_submit_to_iir"].assert_not_called()


@pytest.mark.parametrize("algorithm", ["Ed25519", "RS256"])
def test_publish_sends_jwt_for_either_algorithm(tmp_path, operations, algorithm):
    signed, errors = tmp_path / "signed.csv", tmp_path / "errors.csv"
    write_rows(
        signed,
        [
            {
                "CTID": CTID,
                "DID": DID,
                "VerificationMethod": RSA_VM,
                "Algorithm": algorithm,
                "Challenge": "example-challenge",
                "ProofJWT": f"{algorithm}-proof",
            }
        ],
    )
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    assert not read_rows(errors)
    assert operations["call_verify_jwt_signature"].call_args.args[:2] == (
        f"{algorithm}-proof",
        "example-challenge",
    )
    operations["call_submit_to_iir"].assert_called_once()


def test_publish_error_row_keeps_algorithm(tmp_path, operations):
    signed, errors = tmp_path / "signed.csv", tmp_path / "errors.csv"
    write_rows(
        signed,
        [
            {
                "CTID": CTID,
                "DID": DID,
                "VerificationMethod": RSA_VM,
                "Algorithm": "RS256",
                "Challenge": "example-challenge",
                "ProofJWT": "rs-proof",
            }
        ],
    )
    operations["call_verify_jwt_signature"].return_value = (
        False,
        "JWT validation failed",
    )
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    rows = read_rows(errors)
    assert rows[0]["Algorithm"] == "RS256"
    assert rows[0]["Error"] == "JWT validation failed"


def test_bulk_sign_output_feeds_publish(tmp_path, operations):
    counts, _, _ = run_generate(
        tmp_path, [input_row(VerificationMethod=VM, Algorithm="RS256")]
    )
    assert counts == (1, 0)
    publish_errors = tmp_path / "publish-errors.csv"
    processor.run_upload(
        str(tmp_path / "signed.csv"), str(publish_errors), "fixture", ENV, yes=True
    )
    assert not read_rows(publish_errors)
    operations["call_submit_to_iir"].assert_called_once()


def test_missing_and_empty_input(tmp_path, operations):
    source, signed, errors = [
        tmp_path / name for name in ("input.csv", "signed.csv", "errors.csv")
    ]
    with pytest.raises(FileNotFoundError):
        processor.run_generate(
            str(source), str(signed), str(errors), "fixture", ENV, "user"
        )
    source.write_text("CTID\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Missing required CSV"):
        processor.run_generate(
            str(source), str(signed), str(errors), "fixture", ENV, "user"
        )
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    signed.write_text("CTID,DID\n", encoding="utf-8")
    processor.run_upload(str(signed), str(errors), "fixture", ENV, yes=True)
    operations["call_verify_jwt_signature"].assert_not_called()
