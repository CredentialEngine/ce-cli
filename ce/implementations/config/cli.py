"""What the `ce env` commands share."""

from __future__ import annotations

import click

from ce.implementations.config.environment import ENV_NAMES

ENV_CHOICE = click.Choice(ENV_NAMES, case_sensitive=False)
