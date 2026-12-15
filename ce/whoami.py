"""ce whoami  (also: ce accounts show)"""

from __future__ import annotations

import click

from ce.implementations.auth.device_flow import (
    DeviceFlowError,
    KeycloakDeviceFlowClient,
)
from ce.implementations.auth.token_manager import (
    CLIENT_CONFIGURATION,
    UNREACHABLE,
    login_required_message,
    resolve_access_token,
)
from ce.implementations.config.context import get_current_environment
from ce.implementations.config.settings import load_tokens
from ce.implementations.utils.display import new_console, print_pairs

console = new_console()
err_console = new_console(stderr=True)


@click.command("whoami")
def main() -> None:
    """Show the currently signed-in account."""
    tokens = load_tokens()
    if tokens is None:
        console.print("Not signed in. Run ce login.")
        return

    result = get_current_environment()
    if result is None:
        err_console.print("No active environment.")
        return
    active_name, env = result

    session = resolve_access_token()
    token = session.access_token
    if not token:
        err_console.print(
            login_required_message(session), highlight=False, soft_wrap=True
        )
        if session.reason in (UNREACHABLE, CLIENT_CONFIGURATION):
            raise SystemExit(1)
        return

    # The token may just have been renewed; show the saved one's expiry.
    tokens = load_tokens() or tokens

    client = KeycloakDeviceFlowClient(env)
    try:
        userinfo = client.get_userinfo(token)
    except DeviceFlowError as exc:
        err_console.print(f"Error fetching account info: {exc}")
        return

    from ce.implementations.accounts.selected_org import load_selected_org

    selected = load_selected_org(active_name, str(userinfo.get("sub", "")))
    if selected.is_set:
        organization = f"{selected.name or '-'} ({selected.ctid})"
    else:
        organization = "- (run ce accounts set --organization-ctid <ctid>)"

    rows = [
        ("Environment", f"{active_name} ({env.label})"),
        ("API endpoint base", env.publisher_base),
        ("Name", userinfo.get("name", "-")),
        ("Username", userinfo.get("preferred_username", "-")),
        ("Email", userinfo.get("email", "-")),
        ("UserId", userinfo.get("sub", "-")),
        ("Organization", organization),
    ]
    if tokens.scope:
        rows.append(("Scopes", tokens.scope))
    if tokens.expires_at:
        import datetime

        exp = datetime.datetime.fromtimestamp(tokens.expires_at).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        rows.append(("Token expires", exp))

    console.print()
    print_pairs(console, rows)
    console.print()
