"""ce registry downloads show [--version latest|YYYY-MM-DD]"""

from __future__ import annotations

import click

from ce.implementations.registry.cli import export_version_option


@click.command("show")
@export_version_option
@click.pass_context
def main(ctx: click.Context, date_or_latest: str) -> None:
    """Show Registry classes, counts and archive download links."""
    # Import transfer code only when the command runs.
    from ce.implementations.registry.downloads import execute

    execute(ctx, "show", date_or_latest)
