"""The signed-in session the `ce accounts` organization commands work in."""

from __future__ import annotations

from dataclasses import dataclass

import click

from ce.implementations.auth.api_session import require_api_token
from ce.implementations.config.context import require_environment
from ce.implementations.config.environment import Environment


@dataclass(frozen=True)
class AccountSession:
    env_name: str
    env: Environment
    token: str
    user_id: str


def require_account_session() -> AccountSession:
    """Active environment, API token and user id; exits when any is missing."""
    from ce.implementations.iir.did_ops import extract_user_id_from_token

    env_name, env = require_environment()
    token = require_api_token(env_name)
    try:
        user_id = extract_user_id_from_token(token)
    except ValueError as exc:
        raise click.ClickException(str(exc)) from None
    return AccountSession(
        env_name=env_name,
        env=env,
        token=token,
        user_id=user_id,
    )
