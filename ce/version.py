"""ce version

  ce version
  ce version --check

Prints the CLI version and, with --check, asks PyPI for a newer release.
"""

from __future__ import annotations

import click

from ce import __version__
from ce.implementations.utils.display import new_console
from ce.implementations.utils.update_check import check_for_update

console = new_console()


@click.command("version")
@click.option(
    "--check",
    is_flag=True,
    default=False,
    help="Check for a newer version on PyPI.",
)
def main(check: bool) -> None:
    """Show the current CLI version."""
    console.print(f"ce version {__version__}")

    if check:
        check_for_update(console)
