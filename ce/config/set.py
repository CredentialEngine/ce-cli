"""ce config set KEY=VALUE..."""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config, save_cli_config
from ce.implementations.config.preferences import apply_assignments
from ce.implementations.utils.display import new_console

console = new_console()
err_console = new_console(stderr=True)


@click.command("set")
@click.argument("assignments", nargs=-1, required=True, metavar="KEY=VALUE...")
def main(assignments: tuple[str, ...]) -> None:
    """Set one or more CLI configuration values.

    \b
    Examples:
      ce config set output=json
      ce config set output=table
    """
    cli_config = load_cli_config()
    changed, errors = apply_assignments(cli_config, assignments)

    for err in errors:
        err_console.print(f"Error: {err}")

    if changed:
        save_cli_config(cli_config)
        for line in changed:
            console.print(f"{line}")

    if errors:
        raise SystemExit(1)
