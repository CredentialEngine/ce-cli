"""ce registry downloads get (--url URL | --class LABEL | --class-name TERM)"""

from __future__ import annotations

from pathlib import Path

import click

from ce.implementations.registry.cli import (
    export_version_option,
    target_location_option,
)


@click.command("get")
@export_version_option
@click.option(
    "--url",
    "urls",
    multiple=True,
    help="Archive download URL. Repeat for multiple files.",
)
@click.option(
    "--class",
    "classes",
    multiple=True,
    help="Class label from show (e.g. Credential). Repeatable.",
)
@click.option(
    "--class-name",
    "class_names",
    multiple=True,
    help="Schema class name from show (e.g. ceterms:Credential or full). Repeatable.",
)
@target_location_option
@click.pass_context
def main(
    ctx: click.Context,
    date_or_latest: str,
    target_location: Path,
    urls: tuple[str, ...],
    classes: tuple[str, ...],
    class_names: tuple[str, ...],
) -> None:
    """Download Registry export archives to disk for your selected organization.

    Select one first with ce accounts set --organization-ctid <ctid>.
    """
    if sum(map(bool, (urls, classes, class_names))) != 1:
        raise click.UsageError(
            "Specify exactly one of --url, --class or --class-name. "
            "Use downloads show to find links and classes."
        )

    # Import transfer code only when the command runs.
    from ce.implementations.registry.downloads import execute

    execute(
        ctx,
        "get",
        date_or_latest,
        target_location=target_location,
        urls=urls,
        classes=classes,
        class_names=class_names,
    )
