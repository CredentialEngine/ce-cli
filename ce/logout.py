"""ce logout  (also: ce accounts logout)"""

from __future__ import annotations

import click

from ce.implementations.auth.device_flow import (
    DeviceFlowError,
    KeycloakDeviceFlowClient,
)
from ce.implementations.config.context import get_current_environment
from ce.implementations.config.settings import delete_tokens, load_tokens
from ce.implementations.utils.display import new_console

console = new_console()
err_console = new_console(stderr=True)


@click.command("logout")
@click.option("--yes", "-y", is_flag=True, help="Skip confirmation prompt.")
def main(yes: bool) -> None:
    """Sign out and remove stored credentials."""
    tokens = load_tokens()
    if tokens is None:
        console.print("You are not currently signed in.")
        return

    if not yes:
        click.confirm("  Sign out of Credential Engine?", abort=True)

    result = get_current_environment()
    if result and tokens.refresh_token:
        _, env = result
        try:
            KeycloakDeviceFlowClient(env).revoke_token(
                tokens.refresh_token, "refresh_token"
            )
        except DeviceFlowError as exc:
            err_console.print(
                f"Warning: the session could not be ended at the sign-in service: {exc}",
                highlight=False,
                soft_wrap=True,
            )

    delete_tokens()
    if result:
        from ce.implementations.accounts.selected_org import delete_selected_org

        delete_selected_org(result[0])
    console.print("Signed out successfully.")
