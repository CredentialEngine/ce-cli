"""ce config reset [--yes]"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config, save_cli_config
from ce.implementations.config.preferences import reset_preferences
from ce.implementations.utils.display import new_console

console = new_console()


@click.command("reset")
@click.option("--yes", "-y", is_flag=True, help="Skip confirmation.")
def main(yes: bool) -> None:
    """Reset all CLI configuration to defaults.

    Environments and the active environment selection are preserved.
    """
    if not yes:
        click.confirm("  Reset all CLI configuration to defaults?", abort=True)

    save_cli_config(reset_preferences(load_cli_config()))
    console.print("Configuration reset to defaults.")
