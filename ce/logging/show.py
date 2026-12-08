"""ce logging show"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config
from ce.implementations.utils.logging import DEFAULT_LOG_LEVEL


@click.command("show")
def main() -> None:
    """Show the current logging level."""
    click.echo(load_cli_config().log_level or DEFAULT_LOG_LEVEL)
