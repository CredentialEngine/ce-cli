"""ce iir challenge bulk-sign

  ce iir challenge bulk-sign --csv input.csv
  ce iir challenge bulk-sign --csv input.csv --output signed.csv

The pipeline is ce.implementations.iir.csv_processor.run_generate.
"""

from __future__ import annotations

import click

from ce.implementations.auth.token_manager import require_login
from ce.implementations.config.context import require_environment
from ce.implementations.iir.csv_processor import default_csv_names, run_generate
from ce.implementations.iir.did_ops import extract_user_id_from_token
from ce.implementations.utils.display import new_console
from ce.implementations.utils.errors import handle_api_errors

console = new_console()
err_console = new_console(stderr=True)


@click.command("bulk-sign")
@click.option(
    "--csv",
    "csv_path",
    required=True,
    type=click.Path(exists=True, dir_okay=False, readable=True),
    help=(
        "Input CSV file (columns: CTID, DID, VerificationMethod, Algorithm, "
        "PrivateKey, ValidFrom, ValidUntil). Algorithm is Ed25519 or RS256."
    ),
)
@click.option(
    "--output",
    "-o",
    "output_path",
    default=None,
    help="Output CSV path. Default: Output-<stem>-<UTC>.csv",
)
@click.option(
    "--errors",
    "errors_path",
    default=None,
    help="Errors CSV path. Default: Errors-<stem>-<UTC>.csv",
)
@handle_api_errors
def main(csv_path: str, output_path: str | None, errors_path: str | None) -> None:
    """Check membership & registry, validate DIDs, create challenges, sign JWTs.

    \b
    Checks per row:
      1.  CTID format
      2.  Date format validation (ValidFrom, ValidUntil if provided)
      3.  Algorithm - Ed25519 or RS256
      4.  Membership check - Is user a member of the org
      5.  Registry check - Is CTID published to the registry
      6.  DID classification (did:key key type must match Algorithm)
      7.  DID validation via API
      8.  Verification method
      9.  Create challenge
      10. Sign JWT with the row's Algorithm and verify it against the DID

    \b
    Input CSV columns (required):
      CTID, DID, VerificationMethod, Algorithm, PrivateKey

    \b
    Algorithm and PrivateKey (required on every row, did:web included):
      Ed25519  PrivateKey is the multibase seed (z...)
      RS256    PrivateKey is a PEM key file path (relative paths are read
               from the CSV's folder), PEM text with literal \\n line
               breaks, or bare base64
    A did:web with two keys needs one row per key, each with its own Algorithm.

    \b
    Input CSV columns (optional):
      ValidFrom, ValidUntil  (format: MM/DD/YYYY)

    \b
    Produces two files:
      Output-<stem>-<UTC>.csv   — signed rows ready for publish
      Errors-<stem>-<UTC>.csv   — rows that failed, fix and rerun

    \b
    Examples:
      ce iir challenge bulk-sign --csv input.csv
      ce iir challenge bulk-sign --csv input.csv --output signed.csv
    """
    access_token = require_login()
    _, env = require_environment()

    try:
        user_id = extract_user_id_from_token(access_token)
    except ValueError as e:
        err_console.print(f"Error: {e}")
        raise SystemExit(1)

    default_output, default_errors = default_csv_names(csv_path, ("Output", "Errors"))
    resolved_output = output_path or default_output
    resolved_errors = errors_path or default_errors

    console.print(f"\nEnvironment: {env.label}  ({env.publisher_base})")
    console.print(f"User ID:      {user_id}")

    ok, _errors = run_generate(
        input_path=csv_path,
        output_path=resolved_output,
        errors_path=resolved_errors,
        access_token=access_token,
        env=env,
        user_id=user_id,
    )

    if ok > 0:
        console.print(
            f'\nNext step: ce iir issuer-did publish --input "{resolved_output}"'
        )
