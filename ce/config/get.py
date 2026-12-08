"""ce config get KEY"""

from __future__ import annotations

import click

from ce.implementations.config.context import load_cli_config
from ce.implementations.config.preferences import SETTABLE_KEYS, unknown_key_message
from ce.implementations.utils.display import new_console

err_console = new_console(stderr=True)


@click.command("get")
@click.argument("key")
def main(key: str) -> None:
    """Print the value of a configuration key.

    \b
    Example:
      ce config get output
    """
    key = key.strip().lower()
    cli_config = load_cli_config()

    if key not in SETTABLE_KEYS:
        err_console.print(f"Error: {unknown_key_message(key)}")
        raise SystemExit(1)

    field = SETTABLE_KEYS[key]
    value = getattr(cli_config, field, None)
    click.echo(value if value is not None else "")
