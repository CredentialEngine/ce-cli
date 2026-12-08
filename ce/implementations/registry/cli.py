"""What the `ce registry downloads` commands share."""

from __future__ import annotations

from pathlib import Path

import click


def target_location_option(fn):
    return click.option(
        "--target-location",
        type=click.Path(file_okay=False, path_type=Path),
        default=Path("."),
        show_default=True,
    )(fn)


def export_version_option(fn):
    return click.option(
        "--version",
        "date_or_latest",
        default="latest",
        show_default=True,
        help="Export version: latest or a UTC date (YYYY-MM-DD).",
    )(fn)
