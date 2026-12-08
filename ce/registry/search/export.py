"""ce registry search export"""

from __future__ import annotations

import click

from ce.implementations.registry.search import (
    IndexedFilterCommand,
    execute_search,
    search_options,
)


@click.command("export", cls=IndexedFilterCommand)
@search_options
@click.pass_context
def main(ctx: click.Context, **params) -> None:
    """Create a search export job and return its ID."""
    execute_search(ctx, export=True, **params)
