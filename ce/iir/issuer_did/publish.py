"""ce iir issuer-did publish

  ce iir issuer-did publish --input Output-input-20240101T000000Z.csv
  ce iir issuer-did publish --input signed.csv --yes

The pipeline is ce.implementations.iir.csv_processor.run_upload.
"""

from __future__ import annotations

import click

from ce.implementations.auth.token_manager import require_login
from ce.implementations.config.context import require_environment
from ce.implementations.iir.csv_processor import default_csv_names, run_upload
from ce.implementations.utils.display import new_console
from ce.implementations.utils.errors import handle_api_errors

console = new_console()


@click.command("publish")
@click.option(
    "--input",
    "input_path",
    required=True,
    type=click.Path(exists=True, dir_okay=False, readable=True),
    help="Signed-challenges CSV produced by `ce iir challenge bulk-sign`.",
)
@click.option(
    "--publish-errors",
    "publish_errors_path",
    default=None,
    help="Publish errors CSV path. Default: PublishErrors-<stem>-<UTC>.csv",
)
@click.option(
    "--yes",
    "-y",
    is_flag=True,
    default=False,
    help="Skip confirmation prompt.",
)
@handle_api_errors
def main(input_path: str, publish_errors_path: str | None, yes: bool) -> None:
    """Verify JWT signatures and publish issuers to the IIR.

    \b
    Steps per row:
      1. JWT signature verify
      2. Save token
      3. Submit to IIR

    \b
    Examples:
      ce iir issuer-did publish --input Output-input-20240101T000000Z.csv
      ce iir issuer-did publish --input signed.csv --yes
    """
    access_token = require_login()
    _, env = require_environment()

    (default_pub_errors,) = default_csv_names(input_path, ("PublishErrors",))
    resolved_pub_errors = publish_errors_path or default_pub_errors

    console.print(f"\nEnvironment: {env.label}  ({env.publisher_base})")

    run_upload(
        output_path=input_path,
        publish_errors_path=resolved_pub_errors,
        access_token=access_token,
        env=env,
        yes=yes,
    )
