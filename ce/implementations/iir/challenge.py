"""Sign one CE challenge. Used by `ce iir challenge sign`.

--algorithm picks the implementation:

  Ed25519  alg=EdDSA, the private key is a multibase seed (z...).
           ce.implementations.iir.challenge_sign_ed25519
  RS256    alg=RS256, the private key is a PEM file path or the PEM text.
           ce.implementations.iir.challenge_sign_rs256
"""

from __future__ import annotations

import json
from typing import Any

import click

from ce.implementations.iir import challenge_sign_ed25519 as _ed25519
from ce.implementations.iir import challenge_sign_rs256 as _rs256
from ce.implementations.iir import did_ops

ALGORITHM_ED25519 = "Ed25519"
ALGORITHM_RS256 = "RS256"
ALGORITHMS = [ALGORITHM_ED25519, ALGORITHM_RS256]

REQUIRED_FIELDS = ["did", "challenge", "aud", "iat", "exp"]


def read_challenge(challenge_file: str) -> dict[str, Any]:
    """Load the challenge JSON and check it has the fields a Proof JWT needs."""
    try:
        with open(challenge_file, "r", encoding="utf-8") as f:
            payload_obj = json.load(f)
    except json.JSONDecodeError as e:
        raise click.ClickException(f"Challenge file is not valid JSON: {e}")

    if not isinstance(payload_obj, dict):
        raise click.ClickException("Challenge payload must be a JSON object.")

    missing = [k for k in REQUIRED_FIELDS if k not in payload_obj]
    if missing:
        raise click.ClickException(
            f"Challenge JSON missing required field(s): {', '.join(missing)}"
        )

    did_value = payload_obj.get("did")
    if not isinstance(did_value, str) or not did_value.strip():
        raise click.ClickException(
            'Challenge JSON must include a non-empty string field "did".'
        )

    return payload_obj


def looks_like_rsa_key(value: str) -> bool:
    """True when an Ed25519 private key value looks like a PEM key or a key file path."""
    if "-----BEGIN" in value or "\\n" in value:
        return True
    return _rs256.is_existing_file(value)


def sign_and_verify(
    algorithm: str,
    private_key: str,
    payload_obj: dict[str, Any],
) -> str:
    """Sign the challenge as a Proof JWT and verify it against the DID's public key."""
    kid = payload_obj["did"].strip()

    if algorithm == ALGORITHM_RS256:
        if kid.startswith("did:key:") and not did_ops.RSA_DID_KEY_ENABLED:
            raise click.ClickException(did_ops.RSA_DID_KEY_HIDDEN_MESSAGE)
        return _rs256.sign_and_verify(private_key, kid, payload_obj)

    if looks_like_rsa_key(private_key):
        raise click.ClickException(
            "This looks like an RSA/PEM key. Use --algorithm RS256 for RSA keys."
        )
    return _ed25519.sign_and_verify(private_key, kid, payload_obj)
