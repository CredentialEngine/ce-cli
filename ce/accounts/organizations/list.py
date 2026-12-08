"""ce accounts organizations list"""

from __future__ import annotations

import click


@click.command("list")
def main() -> None:
    """Show every organization you belong to."""
    from ce.implementations.accounts.orgs import fetch_all_orgs
    from ce.implementations.accounts.selected_org import load_selected_org
    from ce.implementations.accounts.session import require_account_session
    from ce.implementations.utils.display import print_table

    session = require_account_session()
    orgs = fetch_all_orgs(session.env, session.token)
    selected = load_selected_org(session.env_name, session.user_id)

    if not orgs:
        click.echo(f"You are not a member of any organization in {session.env.label}.")
        return

    rows = [(org.name or "-", org.ctid) for org in orgs]
    click.echo()
    print_table(("Name", "CTID"), rows)
    click.echo()
    click.echo(f"{len(orgs)} organization(s) in {session.env.label}.")
    if not selected.is_set:
        click.echo(
            "No organization selected. Run ce accounts set --organization-ctid <ctid>."
        )
