"""ce accounts set --organization-ctid <ctid>"""

from __future__ import annotations

import click


@click.command("set")
@click.option(
    "--organization-ctid",
    "ctid",
    required=True,
    help="CTID of one of your organizations (ce-<guid>).",
)
def main(ctid: str) -> None:
    """Select the organization used by org-scoped commands."""
    from ce.implementations.accounts.orgs import fetch_all_orgs
    from ce.implementations.accounts.selected_org import SelectedOrg, save_selected_org
    from ce.implementations.accounts.session import require_account_session
    from ce.implementations.iir.did_ops import validate_ctid

    ok, err = validate_ctid(ctid)
    if not ok:
        raise click.UsageError(err)

    session = require_account_session()
    match = next(
        (
            org
            for org in fetch_all_orgs(session.env, session.token)
            if org.ctid.casefold() == ctid.casefold()
        ),
        None,
    )
    if match is None:
        raise click.ClickException(
            f"You are not a member of {ctid} in {session.env.label}. "
            "Run ce accounts organizations list to list your organizations."
        )

    save_selected_org(
        session.env_name,
        SelectedOrg(user_id=session.user_id, ctid=match.ctid, name=match.name),
    )
    click.echo(f"Selected organization: {match.name or '-'} ({match.ctid})")
