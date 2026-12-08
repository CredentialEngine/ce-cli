"""ce registry graphs get <ctid> [--depth N]"""

from __future__ import annotations

import click


@click.command("get")
@click.argument("identifier")
@click.option("--depth", type=click.IntRange(min=0), help="Graph traversal depth.")
@click.pass_context
def main(ctx: click.Context, identifier: str, depth: int | None) -> None:
    """Retrieve a graph by CTID."""
    from ce.implementations.registry.resources import execute_lookup

    execute_lookup(ctx, "graphs", identifier, depth=depth)
