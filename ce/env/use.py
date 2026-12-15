"""ce env use <name>"""

from __future__ import annotations

import click

from ce.implementations.config.cli import ENV_CHOICE
from ce.implementations.config.context import load_cli_config, save_cli_config


@click.command("use")
@click.argument("name", type=ENV_CHOICE)
def main(name: str) -> None:
    """Select the active environment."""
    config = load_cli_config()
    config.current_environment = name
    save_cli_config(config)
    click.echo(f"Switched to {name}.")
