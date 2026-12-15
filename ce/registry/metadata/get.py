"""ce registry metadata get <ctid>"""

from __future__ import annotations

import click


@click.command("get")
@click.argument("identifier")
@click.pass_context
def main(ctx: click.Context, identifier: str) -> None:
    """Retrieve metadata by CTID."""
    from ce.implementations.registry.resources import execute_lookup

    execute_lookup(ctx, "metadata", identifier)
