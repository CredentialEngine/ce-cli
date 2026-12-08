"""ce registry search

  ce registry search --query nursing --type ceterms:Credential
  ce registry search --filter[0].field ceterms:ownedBy --filter[0].value <ctid>
  ce registry search export --query nursing

`ce registry search` runs a search itself; `ce registry search export`
(ce/registry/search/export.py, registered in ce/cli.py) creates an
asynchronous export of the same search instead.
"""

from __future__ import annotations

import click

from ce.implementations.registry.search import (
    IndexedFilterGroup,
    execute_search,
    search_options,
)


@click.group("search", cls=IndexedFilterGroup, invoke_without_command=True)
@search_options
@click.option(
    "-o",
    "--output",
    "output_fmt",
    type=click.Choice(["table", "json", "tsv"], case_sensitive=False),
    default="table",
    show_default=True,
)
@click.pass_context
def main(ctx: click.Context, **params) -> None:
    """Search Registry resources or create an asynchronous search export."""
    if ctx.invoked_subcommand is None:
        if (
            ctx.get_parameter_source("output_fmt")
            != click.core.ParameterSource.COMMANDLINE
        ):
            params.pop("output_fmt", None)
        execute_search(ctx, **params)
    elif any(
        ctx.get_parameter_source(k) == click.core.ParameterSource.COMMANDLINE
        for k in params
    ):
        raise click.UsageError(
            "For an export, specify search options after the export command."
        )
