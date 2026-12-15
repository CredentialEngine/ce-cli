"""ce accounts organizations list / set, and the ce accounts command group."""

import base64
import json
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from ce.cli import accounts_group as auth_group
from ce.implementations.accounts import orgs
from ce.implementations.accounts import session as account_session
from ce.implementations.accounts.orgs import Organization
from ce.implementations.accounts.selected_org import (
    SelectedOrg,
    load_selected_org,
    save_selected_org,
)
from ce.implementations.config import settings

pytestmark = pytest.mark.unit

USER_ID = "11111111-2222-3333-4444-555555555555"
ORG_A = Organization("Alpha College", "ce-aaaaaaaa-0000-0000-0000-000000000000")
ORG_B = Organization("Beta University", "ce-bbbbbbbb-0000-0000-0000-000000000000")


def make_token(user_id: str = USER_ID) -> str:
    payload = base64.urlsafe_b64encode(json.dumps({"sub": user_id}).encode())
    return f"header.{payload.decode().rstrip('=')}.signature"


@pytest.fixture
def session(tmp_path, monkeypatch):
    """Signed in to 'dev' as USER_ID; the org list comes from state.orgs."""
    state = SimpleNamespace(orgs=[ORG_A, ORG_B])
    env = SimpleNamespace(label="Development", accounts_base="https://accounts.example")
    monkeypatch.setattr(settings, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(account_session, "require_environment", lambda: ("dev", env))
    monkeypatch.setattr(account_session, "require_api_token", lambda name: make_token())
    monkeypatch.setattr(orgs, "fetch_all_orgs", lambda env, token: list(state.orgs))
    return state


def run(*args):
    return CliRunner().invoke(auth_group, list(args))


# ce accounts organizations list


def test_list_shows_only_name_and_ctid(session):
    result = run("organizations", "list")

    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert lines[1].split() == ["Name", "CTID"]
    assert lines[3].split() == ["Alpha", "College", ORG_A.ctid]
    assert lines[4].split() == ["Beta", "University", ORG_B.ctid]
    assert "Selected" not in result.output
    assert "Third party" not in result.output
    assert "2 organization(s) in Development." in result.output


def test_list_hints_how_to_select_when_nothing_is_selected(session):
    result = run("organizations", "list")

    assert "Run ce accounts set --organization-ctid <ctid>." in result.output


def test_list_has_no_hint_once_an_org_is_selected(session):
    save_selected_org("dev", SelectedOrg(USER_ID, ORG_A.ctid, ORG_A.name))

    result = run("organizations", "list")

    assert "No organization selected" not in result.output


def test_list_with_no_organizations(session):
    session.orgs = []

    result = run("organizations", "list")

    assert result.exit_code == 0
    assert "You are not a member of any organization in Development." in result.output


# ce accounts set --organization-ctid


def test_set_saves_the_org(session):
    result = run("set", "--organization-ctid", ORG_B.ctid)

    assert result.exit_code == 0, result.output
    assert f"Selected organization: Beta University ({ORG_B.ctid})" in result.output
    assert load_selected_org("dev", USER_ID) == SelectedOrg(
        USER_ID, ORG_B.ctid, ORG_B.name
    )


def test_set_saves_the_servers_spelling_of_the_ctid(session):
    typed = "ce-BBBBBBBB-0000-0000-0000-000000000000"

    result = run("set", "--organization-ctid", typed)

    assert result.exit_code == 0, result.output
    assert load_selected_org("dev", USER_ID).ctid == ORG_B.ctid


def test_set_refuses_an_org_you_are_not_a_member_of(session):
    other = "ce-cccccccc-0000-0000-0000-000000000000"

    result = run("set", "--organization-ctid", other)

    assert result.exit_code == 1
    assert f"You are not a member of {other} in Development" in result.output
    assert "ce accounts organizations list" in result.output
    assert not load_selected_org("dev", USER_ID).is_set


def test_set_rejects_a_malformed_ctid_before_calling_the_api(session, monkeypatch):
    def fail(env, token):
        raise AssertionError("must not fetch organizations")

    monkeypatch.setattr(orgs, "fetch_all_orgs", fail)

    result = run("set", "--organization-ctid", "not-a-ctid")

    assert result.exit_code == 2
    assert "does not match ce-guid format" in result.output


def test_set_requires_the_option(session):
    result = run("set")

    assert result.exit_code == 2
    assert "--organization-ctid" in result.output


# ce accounts command group


def test_accounts_group_lists_its_commands():
    result = run("--help")

    assert result.exit_code == 0
    commands = result.output.split("Commands:")[1].split()
    for name in ("login", "logout", "show", "organizations", "set"):
        assert name in commands


@pytest.mark.parametrize(
    "top_level,grouped",
    [("login", "login"), ("logout", "logout"), ("whoami", "show")],
)
def test_top_level_commands_are_the_same_as_accounts_commands(top_level, grouped):
    from ce.cli import cli

    assert cli.commands[top_level] is cli.commands["accounts"].commands[grouped]


@pytest.mark.parametrize(
    "args",
    [
        ["account", "--help"],
        ["accounts", "myorgs", "--help"],
        ["accounts", "organizations", "show"],
        ["accounts", "set", "--ctid", "ce-aaaaaaaa-0000-0000-0000-000000000000"],
    ],
)
def test_old_command_names_are_gone(args):
    from ce.cli import cli

    result = CliRunner().invoke(cli, args)

    assert result.exit_code == 2
