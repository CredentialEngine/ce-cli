"""Credential Engine CLI: the root group and where every command is registered.

As in ceops and xtra, a noun is a folder and a verb is a Python file that
exposes its Click command as `main`. This file declares the noun groups and
loads each verb from COMMAND_SPECS by its module path. The shared code is in
`ce.implementations`.

A noun that is itself a group with its own options or callback defines `main`
in its __init__.py and is loaded the same way (ce.registry.search, ce.publisher).

Defined but not registered: ce/config (ce config set/get/list/reset).
"""

from __future__ import annotations

try:
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

import importlib
from dataclasses import dataclass

import click

from ce import __version__
from ce.implementations.config.context import load_cli_config
from ce.implementations.utils.cli_logging import VersionedGroup
from ce.implementations.utils.logging import DEFAULT_LOG_LEVEL, configure_logging

CONTEXT_SETTINGS = {"help_option_names": ["-h", "--help"]}


@dataclass(frozen=True, slots=True)
class CommandSpec:
    parent: tuple[str, ...]

    name: str

    module_path: str


COMMAND_SPECS: tuple[CommandSpec, ...] = (
    # ce login / logout / whoami / version
    CommandSpec(parent=(), name="login", module_path="ce.login"),
    CommandSpec(parent=(), name="logout", module_path="ce.logout"),
    CommandSpec(parent=(), name="whoami", module_path="ce.whoami"),
    CommandSpec(parent=(), name="version", module_path="ce.version"),
    # ce accounts ...  (login, logout, show are the same commands as above)
    CommandSpec(parent=("accounts",), name="login", module_path="ce.login"),
    CommandSpec(parent=("accounts",), name="logout", module_path="ce.logout"),
    CommandSpec(parent=("accounts",), name="show", module_path="ce.whoami"),
    CommandSpec(parent=("accounts",), name="set", module_path="ce.accounts.set"),
    CommandSpec(
        parent=("accounts", "organizations"),
        name="list",
        module_path="ce.accounts.organizations.list",
    ),
    # ce env ...
    CommandSpec(parent=("env",), name="list", module_path="ce.env.list"),
    CommandSpec(parent=("env",), name="use", module_path="ce.env.use"),
    CommandSpec(parent=("env",), name="show", module_path="ce.env.show"),
    # ce logging ...
    CommandSpec(parent=("logging",), name="show", module_path="ce.logging.show"),
    CommandSpec(
        parent=("logging", "set"),
        name="log-level",
        module_path="ce.logging.set.log_level",
    ),
    # ce iir ...
    CommandSpec(
        parent=("iir", "challenge"),
        name="sign",
        module_path="ce.iir.challenge.sign",
    ),
    CommandSpec(
        parent=("iir", "challenge"),
        name="bulk-sign",
        module_path="ce.iir.challenge.bulk_sign",
    ),
    CommandSpec(
        parent=("iir", "issuer-did"),
        name="publish",
        module_path="ce.iir.issuer_did.publish",
    ),
    # ce registry ...
    CommandSpec(parent=("registry",), name="search", module_path="ce.registry.search"),
    CommandSpec(
        parent=("registry", "search"),
        name="export",
        module_path="ce.registry.search.export",
    ),
    CommandSpec(
        parent=("registry", "downloads"),
        name="show",
        module_path="ce.registry.downloads.show",
    ),
    CommandSpec(
        parent=("registry", "downloads"),
        name="get",
        module_path="ce.registry.downloads.get",
    ),
    CommandSpec(
        parent=("registry", "downloads", "search"),
        name="show",
        module_path="ce.registry.downloads.search.show",
    ),
    CommandSpec(
        parent=("registry", "downloads", "search"),
        name="get",
        module_path="ce.registry.downloads.search.get",
    ),
    CommandSpec(
        parent=("registry", "resources"),
        name="get",
        module_path="ce.registry.resources.get",
    ),
    CommandSpec(
        parent=("registry", "graphs"),
        name="get",
        module_path="ce.registry.graphs.get",
    ),
    CommandSpec(
        parent=("registry", "metadata"),
        name="get",
        module_path="ce.registry.metadata.get",
    ),
    # ce publisher ...  (ce/publisher wires its own verbs)
    CommandSpec(parent=(), name="publisher", module_path="ce.publisher"),
)


def load_command(spec: CommandSpec) -> click.Command:
    module = importlib.import_module(spec.module_path)

    command = getattr(module, "main", None)

    if not isinstance(command, click.Command):
        raise click.ClickException(
            f"Command module '{spec.module_path}' does not define main"
        )

    return command


def find_group(root: click.Group, path: tuple[str, ...]) -> click.Group:
    group = root

    for name in path:
        child = group.commands.get(name)

        if not isinstance(child, click.Group):
            raise click.ClickException(
                f"Command group '{' '.join(path)}' is not registered"
            )

        group = child

    return group


def register_commands(root: click.Group) -> None:
    for spec in COMMAND_SPECS:
        group = find_group(root, spec.parent)

        group.add_command(load_command(spec), name=spec.name)


@click.group(cls=VersionedGroup, context_settings=CONTEXT_SETTINGS)
@click.version_option(version=__version__, prog_name="ce")
@click.pass_context
def cli(ctx: click.Context) -> None:
    """Credential Engine CLI.

    Manage Credential Engine platform resources and services.

    \b
    First time?
      ce env list                      List available environments
      ce env use <name>                Select your environment
      ce login                         Sign in via Keycloak device authorization
      ce whoami                        Confirm who you are signed in as

    \b
    Everyday use:
      ce logout                        Sign out
      ce env use <name>                Switch environment
      ce publisher project create      Publish CSVs or JSON-LD to the Credential Registry, step by step

    \b
    Run any command with --help for full options:
      ce login --help
      ce iir challenge bulk-sign --help
    """
    ctx.ensure_object(dict)
    level = load_cli_config().log_level or DEFAULT_LOG_LEVEL
    ctx.obj["debug"] = level == "DEBUG"
    try:
        configure_logging(log_level=level)
    except (ValueError, ImportError) as exc:
        raise click.ClickException(str(exc)) from exc


@cli.group(name="accounts")
def accounts_group() -> None:
    """Manage Credential Engine account and authentication."""


@accounts_group.group(name="organizations")
def accounts_organizations_group() -> None:
    """List the organizations you belong to."""


@cli.group(name="env")
def env_group() -> None:
    """Select or inspect a Credential Engine environment."""


@cli.group(name="logging")
def logging_group() -> None:
    """Inspect or change CLI logging preferences."""


@logging_group.group(name="set")
def logging_set_group() -> None:
    """Set logging preferences."""


@cli.group(name="iir")
def iir_group() -> None:
    """IIR (Issuer Identity Registry) commands."""


@iir_group.group(name="challenge")
def iir_challenge_group() -> None:
    """Sign IIR challenges (single or bulk)."""


@iir_group.group(name="issuer-did")
def iir_issuer_did_group() -> None:
    """Publish signed challenges to the Issuer Identity Registry."""


@cli.group(name="registry")
@click.pass_context
def registry_group(ctx: click.Context) -> None:
    """Search Credential Registry resources and manage exports."""
    ctx.ensure_object(dict)


@registry_group.group(name="downloads")
def registry_downloads_group() -> None:
    """Inspect and download completed Registry exports."""


@registry_downloads_group.group(name="search")
def registry_downloads_search_group() -> None:
    """Inspect search exports by job ID or download by URL."""


@registry_group.group(name="resources")
def registry_resources_group() -> None:
    """Retrieve individual Registry resources."""


@registry_group.group(name="graphs")
def registry_graphs_group() -> None:
    """Retrieve Registry resource graphs."""


@registry_group.group(name="metadata")
def registry_metadata_group() -> None:
    """Retrieve Registry resource metadata."""


register_commands(cli)
