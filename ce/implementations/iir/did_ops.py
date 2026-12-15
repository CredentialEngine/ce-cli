"""API calls and validations"""

from __future__ import annotations

import base64
import json
import logging
import re
from datetime import UTC
from functools import partial
from types import SimpleNamespace
from typing import Any

import base58
import httpx2
import jwt
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)
from iir_client import ApiClient, Configuration
from iir_client.api.iir_api_api import IIRApiApi
from iir_client.models.create_challenges_request import CreateChallengesRequest
from iir_client.models.pub_issuer_dto import PubIssuerDTO
from iir_client.models.save_challenge_token_request import SaveChallengeTokenRequest
from iir_client.models.validate_jwt_request import ValidateJwtRequest

from ce.implementations.utils.sdk_transport import serialize_request
from ce.implementations.utils.user_agent import USER_AGENT

CE_GUID_RE = re.compile(
    r"^ce-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE,
)

ALGORITHM_ED25519 = "Ed25519"
ALGORITHM_RS256 = "RS256"

SUPPORTED_ALGORITHMS = {ALGORITHM_ED25519, ALGORITHM_RS256}

RSA_DID_KEY_ENABLED = False
RSA_DID_KEY_HIDDEN_MESSAGE = (
    "RS256 is supported for did:web only for now. RSA did:key is not supported yet."
)
RSA_PUB_MULTICODEC = 0x1205

DID_KEY_CODEC_MAP = {
    0xED: ("Ed25519", ALGORITHM_ED25519),  # ed25519-pub
    RSA_PUB_MULTICODEC: ("RSA", ALGORITHM_RS256),  # rsa-pub
}

IIR_TASK = "IIR"


def _client(token: str, base_url: str, ssl_verify: bool) -> IIRApiApi:
    config = Configuration(
        host=base_url.rstrip("/"), access_token=token, verify_ssl=ssl_verify
    )
    sdk = ApiClient(config)
    sdk.user_agent = USER_AGENT
    return IIRApiApi(sdk)


def _call_sdk(operation: str, *args, client: IIRApiApi, body=None, **kwargs):
    """Send a generated IIR request and retain the actual response shape."""
    serializer = getattr(client, f"_{operation}_serialize")
    if body is not None:
        args = (*args, body)
    request = serialize_request(serializer, *args, form=body is not None, **kwargs)
    config = client.api_client.configuration
    request["headers"]["Authorization"] = f"Bearer {config.access_token}"
    with httpx2.Client(verify=config.verify_ssl, timeout=60.0) as http:
        response = http.request(**request)
    try:
        parsed = response.json() if response.is_success else None
    except ValueError:
        parsed = None
    return SimpleNamespace(status_code=response.status_code, parsed=parsed)


# Keep the synchronous adapter boundary stable for callers and test mocks.
is_user_member_sync = partial(_call_sdk, "i_ir_api_is_user_a_member")
get_registry_resource_sync = partial(_call_sdk, "i_ir_api_get_registry_resource")
get_organization_iir_detail_sync = partial(
    _call_sdk, "i_ir_api_get_organization_iir_detail"
)
validate_did_key_sync = partial(_call_sdk, "i_ir_api_validate_key")
validate_did_web_sync = partial(_call_sdk, "i_ir_api_validate_web")
create_challenges_sync = partial(_call_sdk, "i_ir_api_create_challenges")
validate_jwt_sync = partial(_call_sdk, "i_ir_api_validate_jwt_signature")
save_challenge_token_sync = partial(_call_sdk, "i_ir_api_save_challenge_token")
submit_to_iir_sync = partial(_call_sdk, "i_ir_api_submit_to_iir")


def _parsed_to_dict(parsed: Any) -> dict:

    if not parsed:
        return {}
    if isinstance(parsed, dict):
        return parsed
    if hasattr(parsed, "to_dict"):
        try:
            d = parsed.to_dict()
            if isinstance(d, dict):
                return d
        except Exception:
            logging.getLogger(__name__).debug(
                "SDK model conversion failed", exc_info=True
            )
    return getattr(parsed, "additional_properties", {}) or {}


def validate_ctid(ctid: str) -> tuple[bool, str]:
    if not ctid:
        return False, "CTID is empty"
    if CE_GUID_RE.match(ctid):
        return True, ""
    return False, f"CTID '{ctid}' does not match ce-guid format"


def validate_date(value: str, field_name: str) -> tuple[bool, str, str]:
    if not value:
        return True, "", ""
    from datetime import datetime

    try:
        parsed = datetime.strptime(value, "%m/%d/%Y")
        utc_dt = parsed.replace(tzinfo=UTC)
        iso_value = utc_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        return True, "", iso_value
    except ValueError:
        return False, f"{field_name} must be in MM/DD/YYYY format, got '{value}'", ""


def validate_date_range(valid_from: str, valid_until: str) -> tuple[bool, str]:
    """Mirror the React page's both-or-neither + vu > vf cross-check.

    Inputs are the raw user values (any format accepted by validate_date).
    """
    vf = (valid_from or "").strip()
    vu = (valid_until or "").strip()

    if not vf and not vu:
        return True, ""
    if bool(vf) != bool(vu):
        return (
            False,
            "If you provide dates, both Valid From and Valid Until are required.",
        )

    ok_vf, err_vf, iso_vf = validate_date(vf, "Valid From")
    if not ok_vf:
        return False, err_vf
    ok_vu, err_vu, iso_vu = validate_date(vu, "Valid Until")
    if not ok_vu:
        return False, err_vu

    if iso_vu <= iso_vf:
        return False, "Valid Until must be after Valid From."
    return True, ""


def classify_did(did: str) -> tuple[str, str]:
    if not did:
        return "unknown", "DID is empty"
    if did.startswith("did:key:"):
        return "did:key", ""
    if did.startswith("did:web:"):
        return "did:web", ""
    return "unknown", f"unrecognised DID method in '{did}'"


def validate_algorithm(algorithm: str) -> tuple[bool, str]:
    if not algorithm:
        return (
            False,
            f"Algorithm is required — must be one of {', '.join(sorted(SUPPORTED_ALGORITHMS))}",
        )
    if algorithm not in SUPPORTED_ALGORITHMS:
        return (
            False,
            f"unsupported algorithm '{algorithm}' — must be one of {', '.join(sorted(SUPPORTED_ALGORITHMS))}",
        )
    return True, ""


def validate_did_key_prefix(did: str, algorithm: str) -> tuple[bool, str]:
    ok, err = validate_algorithm(algorithm)
    if not ok:
        return False, err

    key_part = did[len("did:key:") :].split("#", 1)[0]
    if not key_part:
        return False, "did:key has no key material after 'did:key:'"

    try:
        raw = _decode_multibase_base58btc(key_part)
        codec, _ = _parse_uvarint(raw)
    except ValueError as e:
        return False, f"invalid did:key encoding: {e}"

    if codec == RSA_PUB_MULTICODEC and not RSA_DID_KEY_ENABLED:
        return False, RSA_DID_KEY_HIDDEN_MESSAGE

    entry = DID_KEY_CODEC_MAP.get(codec)
    if entry is None:
        return (
            False,
            f"unsupported did:key key type (multicodec 0x{codec:X}) — supported: Ed25519, RSA",
        )

    key_type, expected = entry
    if expected != algorithm:
        message = (
            f"algorithm mismatch: did:key holds an {key_type} key (use {expected}) "
            f"but CSV declares '{algorithm}'"
        )
        return False, message
    return True, ""


def validate_verification_method(
    vm: str, did: str, api_vm_ids: list[str]
) -> tuple[bool, str]:
    if not vm:
        return False, "VerificationMethod is empty"
    if not vm.startswith(did.split("#")[0]):
        return False, f"VerificationMethod '{vm}' does not belong to DID '{did}'"
    if api_vm_ids and vm not in api_vm_ids:
        return False, (
            f"VerificationMethod '{vm}' not found in DID document. "
            f"Valid: {', '.join(api_vm_ids)}"
        )
    return True, ""


def call_is_user_member(
    user_id, ctid, token, publisher_base, ssl_verify, task: str = IIR_TASK
) -> tuple[bool, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)
        response = is_user_member_sync(user_id, client=client, task=task, ctid=ctid)

        data = _parsed_to_dict(response.parsed)
        valid = data.get("valid", False)
        if not valid:
            return False, "User is not a member of this organization"

        return True, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, f"isUserMember request failed: {e}"


def call_get_registry_resource(
    ctid, token, publisher_base, ssl_verify
) -> tuple[bool, dict, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)
        response = get_registry_resource_sync(client=client, ctid=ctid)

        data = _parsed_to_dict(response.parsed)
        exists = data.get("ExistsInRegistry", False)
        if not exists:
            return False, data, f"CTID '{ctid}' not found in registry"

        return True, data, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, {}, f"Registry API request failed: {e}"


def call_get_organization_iir_detail(
    ctid, token, publisher_base, ssl_verify
) -> tuple[bool, dict, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)
        response = get_organization_iir_detail_sync(client=client, ctid=ctid)

        envelope = _parsed_to_dict(response.parsed)
        if not envelope:
            return False, {}, "getOrganizationIIRDetail returned empty"

        if not envelope.get("valid", False):
            return False, envelope, "Organization IIR detail not available"

        inner = envelope.get("data") or {}
        if not isinstance(inner, dict):
            inner = {}

        return True, inner, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, {}, f"getOrganizationIIRDetail request failed: {e}"


def merge_autofill(registry: dict, accounts: dict) -> dict:

    name = registry.get("Name", "") or ""
    registry_uri = registry.get("CredentialRegistryUri", "") or ""
    subject_webpage = registry.get("SubjectWebpage", "") or ""
    image = registry.get("Image", "") or ""
    legal_name = registry.get("LegalName", "") or ""
    logo_base64 = registry.get("LogoBase64", "") or ""

    if accounts:
        if accounts.get("LegalName"):
            legal_name = accounts["LegalName"]
        if not image and accounts.get("LogoUrl"):
            image = accounts["LogoUrl"]

    return {
        "name": name,
        "legal_name": legal_name,
        "registry_uri": registry_uri,
        "subject_webpage": subject_webpage,
        "image": image,
        "logo_base64": logo_base64,
    }


def call_validate_did_key(
    did: str, alg: str, token: str, publisher_base: str, ssl_verify: bool
) -> tuple[bool, dict, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)

        response = validate_did_key_sync(
            client=client,
            did=did,
            alg=alg,
        )

        if response.status_code == 400:
            return False, {}, "DID validation failed"
        if response.status_code >= 400:
            return False, {}, f"validateDidKey error {response.status_code}"

        return True, _parsed_to_dict(response.parsed), ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, {}, f"validateDidKey request failed: {e}"


def call_validate_did_web(
    did: str, token: str, publisher_base: str, ssl_verify: bool
) -> tuple[bool, dict, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)

        response = validate_did_web_sync(
            client=client,
            did=did,
        )

        if response.status_code == 400:
            return False, {}, "DID validation failed"
        if response.status_code == 502:
            return False, {}, "could not fetch remote DID document (502)"
        if response.status_code >= 400:
            return False, {}, f"validateDidWeb error {response.status_code}"

        return True, _parsed_to_dict(response.parsed), ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, {}, f"validateDidWeb request failed: {e}"


def call_validate_did(
    did: str, alg: str, token: str, publisher_base: str, ssl_verify: bool
) -> tuple[bool, list[str], dict, str]:

    kind, kind_err = classify_did(did)
    if kind == "unknown":
        return False, [], {}, kind_err or "Unsupported DID method"

    if kind == "did:key":
        ok_pfx, err_pfx = validate_did_key_prefix(did, alg)
        if not ok_pfx:
            return False, [], {}, err_pfx
        ok, data, err = call_validate_did_key(
            did, alg, token, publisher_base, ssl_verify
        )
    else:
        ok, data, err = call_validate_did_web(did, token, publisher_base, ssl_verify)

    if not ok:
        return False, [], data, err

    vm_ids = data.get("VerificationMethodIds") or []
    if not isinstance(vm_ids, list):
        vm_ids = []
    return True, vm_ids, data, ""


def call_create_challenges(
    ctid: str, vm_ids: list[str], token: str, publisher_base: str, ssl_verify: bool
) -> tuple[bool, list[dict], str]:
    if not vm_ids:
        return False, [], "no verification methods to challenge"

    try:
        client = _client(token, publisher_base, ssl_verify)

        body = CreateChallengesRequest(
            ctid=ctid,
            verification_method_ids=vm_ids,
        )

        response = create_challenges_sync(
            client=client,
            body=body,
        )

        if response.status_code == 400:
            return False, [], "createChallenges failed"
        if response.status_code >= 400:
            return False, [], f"createChallenges error {response.status_code}"

        data = response.parsed
        if not data:
            return False, [], "createChallenges returned empty"

        if isinstance(data, list):
            items = [c.to_dict() if hasattr(c, "to_dict") else dict(c) for c in data]
            return True, items, ""

        single = _parsed_to_dict(data)
        if single:
            return True, [single], ""

        return False, [], "createChallenges returned unexpected shape"

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, [], f"createChallenges request failed: {e}"


def call_verify_jwt_signature(
    proof_jwt: str,
    challenge_uuid: str,
    token: str,
    publisher_base: str,
    ssl_verify: bool,
) -> tuple[bool, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)

        body = ValidateJwtRequest(
            jwt=proof_jwt,
            challenge_id=challenge_uuid,
        )

        response = validate_jwt_sync(
            client=client,
            body=body,
        )

        if response.status_code == 400:
            return False, "JWT validation failed"
        if response.status_code == 404:
            return False, "Challenge not found"
        if response.status_code >= 400:
            return False, f"validateJwt error {response.status_code}"

        return True, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, f"validateJwt request failed: {e}"


def call_save_challenge_token(
    ctid: str,
    challenge_uuid: str,
    token_jwt: str,
    token: str,
    publisher_base: str,
    ssl_verify: bool,
) -> tuple[bool, str]:
    try:
        client = _client(token, publisher_base, ssl_verify)

        body = SaveChallengeTokenRequest(
            ctid=ctid,
            challenge_id=challenge_uuid,
            token=token_jwt,
        )

        response = save_challenge_token_sync(
            client=client,
            body=body,
        )

        if response.status_code == 400:
            return False, "saveChallengeToken failed"
        if response.status_code >= 400:
            return False, f"saveChallengeToken error {response.status_code}"

        return True, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, f"saveChallengeToken request failed: {e}"


def call_submit_to_iir(
    ctid: str,
    did: str,
    name: str,
    legal_name: str,
    registry_uri: str,
    subject_web_page: str,
    token: str,
    publisher_base: str,
    ssl_verify: bool,
    logo_uri: str = "",
    logo_base64: str = "",
    valid_from: str = "",
    valid_until: str = "",
) -> tuple[bool, str]:
    from datetime import datetime

    def _to_optional_datetime(value: str):
        if not value:
            return None
        try:
            return datetime.fromisoformat(value)
        except ValueError:
            try:
                return datetime.strptime(value, "%Y-%m-%d")
            except ValueError:
                return None

    try:
        client = _client(token, publisher_base, ssl_verify)

        body = PubIssuerDTO(
            ctid=ctid,
            did=did,
            name=name,
            legal_name=legal_name,
            credential_registry_uri=registry_uri,
            subject_web_page=subject_web_page,
            logo_base64=logo_base64 if logo_base64 else None,
            logo_uri=logo_uri if logo_uri else None,
            valid_from=_to_optional_datetime(valid_from),
            valid_until=_to_optional_datetime(valid_until),
        )

        response = submit_to_iir_sync(client=client, body=body)

        if response.status_code == 409:
            return False, "Did already exists"
        if response.status_code == 400:
            return False, "submitToIIR failed"
        if response.status_code >= 400:
            return False, f"submitToIIR error {response.status_code}"

        return True, ""

    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, f"submitToIIR request failed: {e}"


def _parse_uvarint(data: bytes) -> tuple[int, int]:
    x, s = 0, 0
    for i, b in enumerate(data):
        x |= (b & 0x7F) << s
        if (b & 0x80) == 0:
            return x, i + 1
        s += 7
    raise ValueError("Invalid varint")


def _decode_multibase_base58btc(z_value: str) -> bytes:
    if not z_value.startswith("z"):
        raise ValueError("Expected multibase base58btc string starting with 'z'")
    return base58.b58decode(z_value[1:])


def _extract_ed25519_seed(private_key_multibase: str) -> bytes:
    raw = _decode_multibase_base58btc(private_key_multibase.strip())
    if len(raw) == 32:
        return raw
    if len(raw) == 33 and raw[0] == 0x00:
        return raw[1:]
    if len(raw) == 34 and raw[0] == 0x00 and raw[1] == 0x20:
        return raw[2:]
    code, n = _parse_uvarint(raw)
    if code == 0x1300 and len(raw) - n == 32:
        return raw[n:]
    raise ValueError("Unrecognized privateKey encoding")


def _extract_ed25519_pub_from_did_key(did_or_kid: str) -> bytes:
    base = did_or_kid.split("#", 1)[0].strip()
    if not base.startswith("did:key:"):
        raise ValueError("Not a did:key DID")
    mb = base[len("did:key:") :]
    raw = _decode_multibase_base58btc(mb)
    if len(raw) == 32:
        return raw
    code, n = _parse_uvarint(raw)
    if code == 0xED and (len(raw) - n) == 32:
        return raw[n:]
    raise ValueError("Invalid did:key encoding")


def _did_web_to_url(did_web: str) -> str:
    method_specific = did_web[len("did:web:") :]
    parts = method_specific.split(":")
    host = parts[0]
    path_parts = parts[1:]
    if not path_parts:
        return f"https://{host}/.well-known/did.json"
    return f"https://{host}/{'/'.join(path_parts)}/did.json"


def _fetch_did_json(did_web_base: str) -> dict:
    url = _did_web_to_url(did_web_base)
    r = httpx2.get(
        url,
        headers={
            "Accept": "application/did+json, application/json",
            "User-Agent": USER_AGENT,
        },
        timeout=15,
        follow_redirects=True,
    )
    r.raise_for_status()
    doc = r.json()
    if not isinstance(doc, dict):
        raise ValueError("did.json must be a JSON object")  # noqa: TRY004 - malformed remote data.
    return doc


def _public_key_from_did_doc(*, kid: str, did_doc: dict) -> bytes:
    did_base = kid.split("#", 1)[0].strip()
    kid = kid.strip()
    vms = did_doc.get("verificationMethod", [])

    def normalize(vm_id: str) -> str:
        return did_base + vm_id if vm_id.startswith("#") else vm_id

    for vm in vms:
        if not isinstance(vm, dict):
            continue
        if normalize(vm.get("id", "")) != kid:
            continue
        pkmb = vm.get("publicKeyMultibase", "")
        if not isinstance(pkmb, str) or not pkmb.startswith("z"):
            raise ValueError("Invalid publicKeyMultibase")
        raw = _decode_multibase_base58btc(pkmb)
        if len(raw) == 32:
            return raw
        code, n = _parse_uvarint(raw)
        if code == 0xED and (len(raw) - n) == 32:
            return raw[n:]
        raise ValueError("publicKeyMultibase is not an Ed25519 key we recognise")
    raise ValueError(f"kid not found in did.json: {kid}")


def _resolve_public_key_bytes(kid: str) -> bytes:
    base = kid.split("#", 1)[0].strip()
    if base.startswith("did:key:"):
        return _extract_ed25519_pub_from_did_key(kid)
    if base.startswith("did:web:"):
        return _public_key_from_did_doc(kid=kid, did_doc=_fetch_did_json(base))
    raise ValueError(f"Unsupported DID method: {base}")


def sign_proof_jwt(private_key_multibase: str, kid: str, payload_obj: dict) -> str:
    seed = _extract_ed25519_seed(private_key_multibase)
    private_key = Ed25519PrivateKey.from_private_bytes(seed)
    token = jwt.encode(
        payload=payload_obj,
        key=private_key,
        algorithm="EdDSA",
        headers={"typ": "JWT", "alg": "EdDSA", "kid": kid},
    )
    return token if isinstance(token, str) else token.decode("utf-8")


def verify_proof_jwt(token: str, kid: str) -> tuple[bool, str]:
    try:
        pub_bytes = _resolve_public_key_bytes(kid)
        pub_key = Ed25519PublicKey.from_public_bytes(pub_bytes)
        jwt.decode(
            token,
            key=pub_key,
            algorithms=["EdDSA"],
            options={
                "verify_signature": True,
                "verify_aud": False,
                "verify_exp": False,
                "verify_iat": False,
                "verify_nbf": False,
                "verify_iss": False,
            },
        )
        return True, ""
    except jwt.exceptions.InvalidSignatureError:
        return (
            False,
            "signature verification failed — private key does not match verification method",
        )
    except jwt.PyJWTError as e:
        return False, f"JWT error: {e}"
    except Exception as e:  # noqa: BLE001 - preserve the API adapter error contract.
        return False, f"verification error: {e}"


def extract_user_id_from_token(access_token: str) -> str:
    import uuid

    try:
        payload_part = access_token.split(".")[1]
        padding = 4 - len(payload_part) % 4
        payload_part += "=" * (padding % 4)
        decoded = json.loads(base64.urlsafe_b64decode(payload_part))
        user_id = decoded.get("sub", "")
        if not user_id:
            raise ValueError("'sub' claim missing from token")
        try:
            uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"'sub' claim '{user_id}' is not a valid GUID")
        return user_id
    except ValueError:
        raise
    except Exception as e:
        raise ValueError(f"Failed to extract userId from token: {e}") from e
