"""ce env show [name] [--verbose]"""

from __future__ import annotations

import click

from ce.implementations.config.cli import ENV_CHOICE
from ce.implementations.config.context import load_cli_config
from ce.implementations.config.environment import DEFAULT_ENVIRONMENTS
from ce.implementations.utils.display import new_console, print_pairs

console = new_console()


@click.command("show")
@click.argument("name", type=ENV_CHOICE, required=False)
@click.option(
    "--verbose", is_flag=True, help="Show detailed environment configuration."
)
def main(name: str | None, verbose: bool) -> None:
    """Show the active or explicitly named environment."""
    config = load_cli_config()
    target = name or config.current_environment
    if not target:
        click.echo("No environment selected. Run 'ce env use <name>'.")
        return
    if not verbose:
        click.echo(target)
        return
    env = DEFAULT_ENVIRONMENTS[target]
    print_pairs(
        console,
        [
            ("Name", target),
            ("Label", env.label),
            ("Active", str(target == config.current_environment)),
            ("Keycloak URL", env.keycloak_url),
            ("Realm", env.realm),
            ("Client ID", env.client_id),
            ("Device auth URL", env.device_auth_url),
            ("Token URL", env.token_url),
            ("Scopes", env.scopes),
            ("Publisher base (IIR)", env.publisher_base),
            ("Publisher API base", env.publisher_api_base),
            ("Consumer API base", env.consumer_api_base or "Not configured"),
            ("SSL verify", str(env.ssl_verify)),
        ],
    )
