"""ce logging set log-level <level>"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config, save_cli_config
from ce.implementations.utils.cli_logging import LogLevelChoice
from ce.implementations.utils.logging import set_logging_level


@click.command("log-level")
@click.argument("level", type=LogLevelChoice())
def main(level: str) -> None:
    """Set the logging threshold for subsequent commands."""
    config = load_cli_config()
    config.log_level = level.upper()
    save_cli_config(config)
    set_logging_level(config.log_level)
    click.echo(config.log_level)
