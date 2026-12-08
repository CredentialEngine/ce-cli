"""ce config list"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config
from ce.implementations.config.preferences import KEY_HELP, SETTABLE_KEYS
from ce.implementations.utils.display import new_console, plain_table

console = new_console()


@click.command("list")
def main() -> None:
    """List all CLI configuration values."""
    cli_config = load_cli_config()

    table = plain_table(["Key", "Value", "Description"])

    for key, field in sorted(SETTABLE_KEYS.items()):
        value = getattr(cli_config, field, "")
        table.add_row(
            key,
            str(value) if value else "-",
            KEY_HELP.get(key, ""),
        )

    console.print()
    console.print(table)
    console.print()
