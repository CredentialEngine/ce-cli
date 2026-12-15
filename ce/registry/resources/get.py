"""ce registry resources get <identifier>"""

from __future__ import annotations

import click


@click.command("get")
@click.argument("identifier")
@click.pass_context
def main(ctx: click.Context, identifier: str) -> None:
    """Retrieve a resource by CTID or blank-node GUID (JSON-LD)."""
    from ce.implementations.registry.resources import execute_lookup

    execute_lookup(ctx, "resources", identifier)
