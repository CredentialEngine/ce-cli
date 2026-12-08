"""`ce config` commands.

Not registered in ce/cli.py.

    ce config set      ce/config/set.py
    ce config get      ce/config/get.py
    ce config list     ce/config/list.py
    ce config reset    ce/config/reset.py
"""

from __future__ import annotations

import click

from ce.config.get import main as get_command
from ce.config.list import main as list_command
from ce.config.reset import main as reset_command
from ce.config.set import main as set_command


@click.group("config")
def main() -> None:
    """Manage CE CLI configuration."""


main.add_command(set_command, name="set")
main.add_command(get_command, name="get")
main.add_command(list_command, name="list")
main.add_command(reset_command, name="reset")
