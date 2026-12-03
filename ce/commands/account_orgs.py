from __future__ import annotations

import click

from ce.auth.api_session import require_api_token
from ce.config.context import require_environment


def _session():
    from ce.iir.did_ops import extract_user_id_from_token

    env_name, env = require_environment()
    token = require_api_token(env_name)
    try:
        user_id = extract_user_id_from_token(token)
    except ValueError as exc:
        raise click.ClickException(str(exc)) from None
    return env_name, env, token, user_id


@click.group("organizations")
def organizations_group() -> None:
    """List the organizations you belong to."""


@organizations_group.command("list")
def list_organizations() -> None:
    """Show every organization you belong to."""
    from ce.account.orgs import fetch_all_orgs
    from ce.account.selected_org import load_selected_org
    from ce.utils.display import print_table

    env_name, env, token, user_id = _session()
    orgs = fetch_all_orgs(env, token)
    selected = load_selected_org(env_name, user_id)

    if not orgs:
        click.echo(f"You are not a member of any organization in {env.label}.")
        return

    rows = [(org.name or "-", org.ctid) for org in orgs]
    click.echo()
    print_table(("Name", "CTID"), rows)
    click.echo()
    click.echo(f"{len(orgs)} organization(s) in {env.label}.")
    if not selected.is_set:
        click.echo(
            "No organization selected. Run ce accounts set --organization-ctid <ctid>."
        )


@click.command("set")
@click.option(
    "--organization-ctid",
    "ctid",
    required=True,
    help="CTID of one of your organizations (ce-<guid>).",
)
def set_organization(ctid: str) -> None:
    """Select the organization used by org-scoped commands."""
    from ce.account.orgs import fetch_all_orgs
    from ce.account.selected_org import SelectedOrg, save_selected_org
    from ce.iir.did_ops import validate_ctid

    ok, err = validate_ctid(ctid)
    if not ok:
        raise click.UsageError(err)

    env_name, env, token, user_id = _session()
    match = next(
        (
            org
            for org in fetch_all_orgs(env, token)
            if org.ctid.casefold() == ctid.casefold()
        ),
        None,
    )
    if match is None:
        raise click.ClickException(
            f"You are not a member of {ctid} in {env.label}. "
            "Run ce accounts organizations list to list your organizations."
        )

    save_selected_org(
        env_name,
        SelectedOrg(user_id=user_id, ctid=match.ctid, name=match.name),
    )
    click.echo(f"Selected organization: {match.name or '-'} ({match.ctid})")
