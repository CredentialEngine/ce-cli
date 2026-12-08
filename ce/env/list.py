"""ce env list"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config
from ce.implementations.config.environment import ENV_NAMES


@click.command("list")
def main() -> None:
    """List valid environment names."""
    active = load_cli_config().current_environment
    for name in ENV_NAMES:
        marker = "*" if name == active else " "
        click.echo(f"{marker} {name}")
