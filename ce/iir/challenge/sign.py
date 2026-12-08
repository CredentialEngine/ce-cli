"""ce iir challenge sign

  ce iir challenge sign --algorithm Ed25519 --private-key zABC... \
    --challenge-file challenge.json --output signed-challenge.jwt

  ce iir challenge sign --algorithm RS256 --private-key rsa-key.pem \
    --challenge-file challenge.json --output signed-challenge.jwt

Signs one CE challenge and produces a Proof JWT, then verifies it against the
public key resolved from the DID (did:key or did:web). No login required.
RS256 is supported for did:web only for now. The signing code is in
ce.implementations.iir.challenge.
"""

from __future__ import annotations

import click
from rich.console import Console

from ce.implementations.iir.challenge import ALGORITHMS, read_challenge, sign_and_verify

err_console = Console(stderr=True)


@click.command(name="sign")
@click.option(
    "--algorithm",
    "algorithm",
    required=True,
    type=click.Choice(ALGORITHMS),
    help="Signing algorithm: Ed25519 (alg=EdDSA) or RS256 (RSA).",
)
@click.option(
    "--private-key",
    "private_key",
    required=True,
    metavar="KEY",
    help=(
        "Ed25519: private seed (multibase base58btc, starts with 'z'). "
        "RS256: path to an unencrypted PEM/DER key file, or the PEM text."
    ),
)
@click.option(
    "--challenge-file",
    "challenge_file",
    required=True,
    type=click.Path(exists=True, dir_okay=False, readable=True),
    metavar="PATH",
    help="Path to CE-generated challenge JSON file.",
)
@click.option(
    "--output",
    "-o",
    "out_path",
    default=None,
    type=click.Path(dir_okay=False, writable=True),
    metavar="PATH",
    help="Write JWT to this file (otherwise printed to stdout).",
)
def main(
    algorithm: str,
    private_key: str,
    challenge_file: str,
    out_path: str | None,
) -> None:
    """Sign a single CE challenge JSON file and produce a Proof JWT.

    \b
    --algorithm Ed25519 : --private-key is the multibase seed (z...).
    --algorithm RS256   : --private-key is a PEM file path or the PEM text.
                          did:web only for now (RSA did:key is not supported yet).
    The challenge JSON must include: did, challenge, aud, iat, exp.
    Signature verification uses did:key (offline) or did:web (HTTPS).

    \b
    Examples:
      ce iir challenge sign --algorithm Ed25519 \\
        --private-key zABC... \\
        --challenge-file challenge.json \\
        --output signed-challenge.jwt

    \b
      ce iir challenge sign --algorithm RS256 \\
        --private-key rsa-key.pem \\
        --challenge-file challenge.json \\
        --output signed-challenge.jwt
    """
    payload_obj = read_challenge(challenge_file)
    token = sign_and_verify(algorithm, private_key, payload_obj)

    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(token)
        err_console.print(f"Wrote Proof JWT to: [cyan]{out_path}[/cyan]")
    else:
        click.echo(token)


if __name__ == "__main__":
    main()
