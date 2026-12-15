"""ce registry downloads search get --url URL..."""

from __future__ import annotations

from pathlib import Path

import click

from ce.implementations.registry.cli import target_location_option


@click.command("get")
@click.option(
    "--url",
    "urls",
    multiple=True,
    required=True,
    help="Archive download URL. Repeat for multiple files.",
)
@target_location_option
@click.pass_context
def main(ctx: click.Context, target_location: Path, urls: tuple[str, ...]) -> None:
    """Download completed search export archives to disk."""
    # Import transfer code only when the command runs.
    from ce.implementations.registry.downloads import execute

    execute(ctx, "get", None, search=True, target_location=target_location, urls=urls)
