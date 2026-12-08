"""ce registry downloads search show <job-id>"""

from __future__ import annotations

import click


@click.command("show")
@click.argument("job_id")
@click.pass_context
def main(ctx: click.Context, job_id: str) -> None:
    """Show your search export status and one-time links when completed."""
    # Import transfer code only when the command runs.
    from ce.implementations.registry.downloads import execute

    execute(ctx, "show", job_id, search=True)
