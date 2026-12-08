"""ce login  (also: ce accounts login)"""

from __future__ import annotations

import click

from ce.implementations.auth.device_flow import (
    AccessDeniedError,
    DeviceFlowError,
    KeycloakDeviceFlowClient,
    TokenExpiredError,
)
from ce.implementations.auth.token_manager import (
    CLIENT_CONFIGURATION,
    UNREACHABLE,
    login_required_message,
    resolve_access_token,
)
from ce.implementations.config.context import get_current_environment, load_cli_config
from ce.implementations.config.settings import save_tokens
from ce.implementations.utils.display import new_console

console = new_console()
err_console = new_console(stderr=True)


@click.command("login")
@click.option(
    "--env",
    "env_name",
    default=None,
    metavar="NAME",
    help="Environment to log in to (default: active environment).",
)
def main(env_name: str | None) -> None:
    """Sign in to Credential Engine via Keycloak device authorization.

    Uses the active environment's device_auth_url, token_url, and client_id.
    Override with --env to target a specific environment.
    """
    config = load_cli_config()

    if env_name:
        if env_name not in config.environments:
            err_console.print(
                f"Unknown environment {env_name}. "
                f"Run ce env list to see available environments."
            )
            raise SystemExit(1)
        env = config.environments[env_name]
        active_name = env_name
    else:
        result = get_current_environment()
        if result is None:
            err_console.print("No active environment. Run ce env use <name> first.")
            raise SystemExit(1)
        active_name, env = result

    # Reuse this environment's session rather than starting a second sign-in.
    # An expired access token is renewed here; if it cannot be, sign-in goes ahead.
    session = resolve_access_token(active_name)
    if session.access_token:
        console.print(
            f"Already signed in to {active_name} "
            f"({env.label}). Run ce whoami for details."
        )
        console.print("  To switch accounts, run ce logout first.")
        return

    if session.reason in (UNREACHABLE, CLIENT_CONFIGURATION):
        raise click.ClickException(login_required_message(session))

    client = KeycloakDeviceFlowClient(env)

    console.print()
    with console.status(f"Contacting {env.label} Keycloak..."):
        try:
            device_auth = client.request_device_code()
        except DeviceFlowError as exc:
            err_console.print(f"Error: {exc}")
            raise SystemExit(1)

    console.print(f"Sign in to Credential Engine: {active_name} ({env.label})")
    console.print()
    console.print("Open a browser and go to:")
    console.print(f"  {device_auth.verification_uri}")
    console.print("Then enter the code:")
    console.print(f"  {device_auth.user_code}")
    if device_auth.verification_uri_complete:
        console.print("Or open the direct link:")
        console.print(f"  {device_auth.verification_uri_complete}")
    console.print()

    try:
        with console.status(
            "Waiting for you to approve in the browser...", spinner="dots"
        ):
            token_resp = client.poll_for_token(
                device_code=device_auth.device_code,
                interval=device_auth.interval,
                expires_in=device_auth.expires_in,
            )
    except AccessDeniedError:
        console.print()
        err_console.print("Authorization was denied.")
        raise SystemExit(1)
    except TokenExpiredError:
        console.print()
        err_console.print("The device code expired. Run ce login again.")
        raise SystemExit(1)
    except DeviceFlowError as exc:
        console.print()
        err_console.print(f"Error: {exc}")
        raise SystemExit(1)

    stored = KeycloakDeviceFlowClient.to_stored_tokens(token_resp)
    save_tokens(stored, active_name)

    try:
        userinfo = client.get_userinfo(stored.access_token)
        name = userinfo.get("name") or userinfo.get("preferred_username") or "there"
        email = userinfo.get("email", "")
    except DeviceFlowError:
        name, email = "there", ""

    console.print()
    greeting = f"Signed in as {name}"
    if email:
        greeting += f" ({email})"
    greeting += f"  -> {active_name} ({env.label})"
    console.print(greeting)
    console.print("  Run ce whoami to view your account details.")
    console.print()
