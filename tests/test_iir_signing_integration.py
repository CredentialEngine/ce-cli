from __future__ import annotations

import base64
import json
import os
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

import base58
import jwt
import pytest
import yaml
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from dotenv import load_dotenv

from ce.implementations.iir import challenge_sign_ed25519 as _ed25519
from ce.implementations.iir import challenge_sign_rs256 as _rs256
from ce.implementations.iir.did_ops import (
    call_create_challenges,
    call_save_challenge_token,
    call_validate_did_key,
    call_validate_did_web,
    call_verify_jwt_signature,
)

pytestmark = [pytest.mark.integration, pytest.mark.vcr]

CASSETTE_DIR = Path(__file__).parent / "cassettes"
# Key ids that make_test_did_web.py writes; other DIDs set CE_TEST_WEB_*_VM.
DEFAULT_ED25519_FRAGMENT = "#key-1"
DEFAULT_RSA_FRAGMENT = "#key-2"


# ---------------------------------------------------------------------------
# Mode and configuration
# ---------------------------------------------------------------------------


def _is_playback(request) -> bool:
    return (request.config.getoption("record_mode", default=None) or "none") == "none"


def _env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if value.casefold() == "to be filled to test":
        return ""
    return value


def _cassette_path(request) -> Path:
    return CASSETTE_DIR / f"{request.node.cls.__name__}.{request.node.name}.yaml"


def _interactions(request) -> list[dict]:
    path = _cassette_path(request)
    return yaml.safe_load(path.read_text(encoding="utf-8"))["interactions"]


def _recorded_request(request, path_suffix: str) -> dict:
    """The first recorded request whose path ends with path_suffix."""
    for interaction in _interactions(request):
        recorded = interaction["request"]
        if urlsplit(recorded["uri"]).path.endswith(path_suffix):
            return recorded
    pytest.fail(
        f"No recorded request to {path_suffix} in {_cassette_path(request).name}"
    )


def _recorded_query(request, path_suffix: str, name: str) -> str:
    query = parse_qs(urlsplit(_recorded_request(request, path_suffix)["uri"]).query)
    return query[name][0]


def _recorded_jwt(request) -> str:
    body = _recorded_request(request, "/validateJwt")["body"]
    return parse_qs(body)["Jwt"][0]


@pytest.fixture
def live(request) -> SimpleNamespace:
    """Settings for this test: from .env.test when recording, from the cassette in playback."""
    if _is_playback(request):
        if not _cassette_path(request).exists():
            pytest.skip(
                f"Not recorded yet: {_cassette_path(request).name}. "
                "Record it with --record-mode=once."
            )
        first_uri = urlsplit(_interactions(request)[0]["request"]["uri"])
        return SimpleNamespace(
            playback=True,
            base=f"{first_uri.scheme}://{first_uri.netloc}",
            token="PLAYBACK_TOKEN",
            ctid="ce-playback",
            did_web="did:web:playback.invalid",
            # Request bodies are not matched in playback, so these are placeholders.
            ed25519_vm="did:web:playback.invalid#ed25519",
            rsa_vm="did:web:playback.invalid#rsa",
            ed25519_key="",
            rsa_key_path="",
        )

    load_dotenv(Path(__file__).resolve().parents[1] / ".env.test")
    required = (
        "CE_PUBLISHER_BASE",
        "CE_TEST_ACCESS_TOKEN",
        "CE_TEST_CTID",
        "CE_TEST_DID_WEB",
    )
    missing = [name for name in required if not _env(name)]
    if missing:
        pytest.skip("Missing live recording configuration: " + ", ".join(missing))

    # The seed itself wins; otherwise read it from the key file.
    ed25519_key = _env("CE_TEST_WEB_ED25519_PRIVKEY")
    ed25519_path = _env("CE_TEST_WEB_ED25519_KEY_PATH")
    if not ed25519_key and ed25519_path:
        ed25519_key = Path(ed25519_path).read_text(encoding="ascii").strip()

    did_web = _env("CE_TEST_DID_WEB")
    return SimpleNamespace(
        playback=False,
        base=_env("CE_PUBLISHER_BASE").rstrip("/"),
        token=_env("CE_TEST_ACCESS_TOKEN"),
        ctid=_env("CE_TEST_CTID"),
        did_web=did_web,
        ed25519_vm=_verification_method_id(
            did_web, _env("CE_TEST_WEB_ED25519_VM"), DEFAULT_ED25519_FRAGMENT
        ),
        rsa_vm=_verification_method_id(
            did_web, _env("CE_TEST_WEB_RSA_VM"), DEFAULT_RSA_FRAGMENT
        ),
        ed25519_key=ed25519_key,
        rsa_key_path=_env("CE_TEST_WEB_RSA_KEY_PATH"),
    )


def _verification_method_id(did: str, value: str, default_fragment: str) -> str:
    """A full verification method id from a full id, a "#fragment", or the default."""
    if not value:
        return did + default_fragment
    if value.startswith("#"):
        return did + value
    return value


def _require(value: str, name: str) -> None:
    if not value:
        pytest.skip(f"{name} is required to record this test")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _get(challenge: dict, name: str):
    """The publisher has used both PascalCase and camelCase over time."""
    return challenge.get(name) or challenge.get(name.lower())


def _create_challenge(live: SimpleNamespace, vm_id: str) -> dict:
    ok, challenges, err = call_create_challenges(
        live.ctid, [vm_id], live.token, live.base, ssl_verify=False
    )
    assert ok, f"createChallenges failed: {err}"
    assert challenges, "createChallenges returned an empty list"
    return challenges[0]


def _payload(live: SimpleNamespace, challenge: dict) -> dict:
    return {
        "did": _get(challenge, "Did"),
        "challenge": _get(challenge, "Challenge"),
        "aud": _get(challenge, "Aud"),
        "iat": _get(challenge, "Iat"),
        "exp": _get(challenge, "Exp"),
        "ctid": live.ctid,
    }


def _jwt_header(token: str) -> dict:
    part = token.split(".")[0]
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))


def _verify(live: SimpleNamespace, token: str, challenge: dict) -> tuple[bool, str]:
    return call_verify_jwt_signature(
        token, _get(challenge, "Challenge"), live.token, live.base, ssl_verify=False
    )


def _save(live: SimpleNamespace, token: str, challenge: dict) -> None:
    ok, err = call_save_challenge_token(
        live.ctid,
        _get(challenge, "Challenge"),
        token,
        live.token,
        live.base,
        ssl_verify=False,
    )
    assert ok, f"saveChallengeToken failed: {err}"


def _uvarint(value: int) -> bytes:
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _rsa_did_key(private_key: rsa.RSAPrivateKey) -> str:
    """did:key for an RSA key: multicodec 0x1205 + PKCS#1 RSAPublicKey DER."""
    der = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.PKCS1,
    )
    return "did:key:z" + base58.b58encode(_uvarint(0x1205) + der).decode()


def _new_rsa_key() -> rsa.RSAPrivateKey:
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def _sign_raw(private_key, algorithm: str, kid: str, payload: dict) -> str:
    """Sign without the CLI's local checks, to send the API tokens it must reject."""
    return jwt.encode(
        payload, private_key, algorithm=algorithm, headers={"kid": kid, "typ": "JWT"}
    )


# ---------------------------------------------------------------------------
# DID validation
# ---------------------------------------------------------------------------


class TestValidateTwoKeyDidWebIntegration:
    def test_lists_ed25519_and_rsa_verification_methods(self, request, live):
        did_web = live.did_web
        if live.playback:
            did_web = _recorded_query(request, "/validateDidWeb", "did")

        ok, data, err = call_validate_did_web(
            did_web, live.token, live.base, ssl_verify=False
        )
        assert ok, f"validateDidWeb failed: {err}"

        vm_ids = (
            data.get("verificationMethodIds") or data.get("VerificationMethodIds") or []
        )
        assert vm_ids, f"validateDidWeb returned no verification method ids: {data}"
        if live.playback:
            assert len(vm_ids) >= 2, f"Expected an Ed25519 and an RSA key: {vm_ids}"
        else:
            assert live.ed25519_vm in vm_ids, f"{live.ed25519_vm} not in {vm_ids}"
            assert live.rsa_vm in vm_ids, f"{live.rsa_vm} not in {vm_ids}"


def _assert_rsa_did_key_rejected(request, live: SimpleNamespace, alg: str) -> None:
    did_key = _rsa_did_key(_new_rsa_key())
    if live.playback:
        did_key = _recorded_query(request, "/validateDidKey", "did")

    ok, _data, err = call_validate_did_key(
        did_key, alg, live.token, live.base, ssl_verify=False
    )
    assert not ok, "API accepted an RSA did:key; RS256 is did:web only for now"
    print(f"validateDidKey({alg}) rejected as expected: {err}")


class TestValidateRsaDidKeyIntegration:
    # One test per alg (not parametrized) so each gets a plain cassette name.
    def test_rs256_did_key_is_rejected_while_hidden(self, request, live):
        _assert_rsa_did_key_rejected(request, live, "RS256")

    def test_rsa_did_key_is_rejected_while_hidden(self, request, live):
        _assert_rsa_did_key_rejected(request, live, "RSA")


# ---------------------------------------------------------------------------
# Full flows: create -> sign -> validateJwt -> saveChallengeToken
# ---------------------------------------------------------------------------


class TestEd25519DidWebFlowIntegration:
    def test_sign_verify_save(self, request, live):
        vm_id = live.ed25519_vm
        if not live.playback:
            _require(
                live.ed25519_key,
                "CE_TEST_WEB_ED25519_PRIVKEY or CE_TEST_WEB_ED25519_KEY_PATH",
            )

        challenge = _create_challenge(live, vm_id)
        if live.playback:
            token = _recorded_jwt(request)
        else:
            # Signs and checks the JWT against #key-1 in the live did.json.
            token = _ed25519.sign_and_verify(
                live.ed25519_key, vm_id, _payload(live, challenge)
            )

        assert _jwt_header(token)["alg"] == "EdDSA"
        # The JWT is for the key the challenge was issued to (works in playback too).
        assert _jwt_header(token)["kid"] == _get(challenge, "Did")

        ok, err = _verify(live, token, challenge)
        assert ok, f"API rejected the Ed25519 did:web JWT: {err}"
        _save(live, token, challenge)


class TestRs256DidWebFlowIntegration:
    def test_sign_verify_save(self, request, live):
        vm_id = live.rsa_vm
        if not live.playback:
            _require(live.rsa_key_path, "CE_TEST_WEB_RSA_KEY_PATH")

        challenge = _create_challenge(live, vm_id)
        if live.playback:
            token = _recorded_jwt(request)
        else:
            # Signs and checks the JWT against #key-2 in the live did.json.
            token = _rs256.sign_and_verify(
                live.rsa_key_path, vm_id, _payload(live, challenge)
            )

        assert _jwt_header(token)["alg"] == "RS256"
        # The JWT is for the key the challenge was issued to (works in playback too).
        assert _jwt_header(token)["kid"] == _get(challenge, "Did")

        ok, err = _verify(live, token, challenge)
        assert ok, f"API rejected the RS256 did:web JWT: {err}"
        _save(live, token, challenge)

    def test_wrong_rsa_key_is_rejected(self, request, live):
        vm_id = live.rsa_vm

        challenge = _create_challenge(live, vm_id)
        if live.playback:
            token = _recorded_jwt(request)
        else:
            token = _sign_raw(_new_rsa_key(), "RS256", vm_id, _payload(live, challenge))

        ok, err = _verify(live, token, challenge)
        assert not ok, "API accepted an RS256 JWT signed with a key not in the DID"
        print(f"Wrong RSA key rejected as expected: {err}")

    def test_eddsa_token_for_rsa_key_is_rejected(self, request, live):
        vm_id = live.rsa_vm

        challenge = _create_challenge(live, vm_id)
        if live.playback:
            token = _recorded_jwt(request)
        else:
            token = _sign_raw(
                Ed25519PrivateKey.generate(), "EdDSA", vm_id, _payload(live, challenge)
            )

        assert _jwt_header(token)["alg"] == "EdDSA"
        ok, err = _verify(live, token, challenge)
        assert not ok, "API accepted an EdDSA JWT for the RSA verification method"
        print(f"EdDSA token for the RSA key rejected as expected: {err}")


class TestRs256DidKeyFlowIntegration:
    def test_rsa_did_key_jwt_is_rejected_while_hidden(self, request, live):
        # createChallenges does not check the DID, so the validator is what refuses it.
        private_key = _new_rsa_key()
        did_key = _rsa_did_key(private_key)
        vm_id = f"{did_key}#{did_key[len('did:key:') :]}"

        challenge = _create_challenge(live, vm_id)
        if live.playback:
            token = _recorded_jwt(request)
        else:
            token = _sign_raw(private_key, "RS256", vm_id, _payload(live, challenge))

        assert _jwt_header(token)["alg"] == "RS256"
        assert _jwt_header(token)["kid"].startswith("did:key:")
        ok, err = _verify(live, token, challenge)
        assert not ok, (
            "API accepted an RS256 did:key JWT; RS256 is did:web only for now"
        )
        print(f"RS256 did:key JWT rejected as expected: {err}")
