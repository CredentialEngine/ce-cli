"""The selected organization, saved per environment and per user."""

import pytest

from ce.implementations.accounts import selected_org
from ce.implementations.accounts.selected_org import (
    NO_ORG,
    SelectedOrg,
    delete_selected_org,
    load_selected_org,
    save_selected_org,
)
from ce.implementations.config import settings

pytestmark = pytest.mark.unit

USER_ID = "11111111-2222-3333-4444-555555555555"
OTHER_USER = "99999999-2222-3333-4444-555555555555"
CTID = "ce-00000003-0000-0000-0000-000000000000"


@pytest.fixture(autouse=True)
def config_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "CONFIG_DIR", tmp_path)
    return tmp_path


def test_nothing_saved_is_no_org():
    assert load_selected_org("dev", USER_ID) == NO_ORG
    assert not NO_ORG.is_set


def test_save_and_load():
    org = SelectedOrg(USER_ID, CTID, "Org 03")

    save_selected_org("dev", org)

    assert load_selected_org("dev", USER_ID) == org
    assert load_selected_org("dev", USER_ID).is_set


def test_follows_config_dir_changed_after_import(config_dir):
    # settings.CONFIG_DIR is patched after ce.implementations.accounts.selected_org was imported;
    # the file must still land in the patched folder, never in the real ~/.ce.
    save_selected_org("dev", SelectedOrg(USER_ID, CTID, "Org 03"))

    assert (config_dir / "org-dev.json").exists()


def test_another_users_org_is_ignored():
    save_selected_org("dev", SelectedOrg(USER_ID, CTID, "Org 03"))

    assert load_selected_org("dev", OTHER_USER) == NO_ORG


def test_user_id_match_ignores_case():
    save_selected_org("dev", SelectedOrg(USER_ID.upper(), CTID, "Org 03"))

    assert load_selected_org("dev", USER_ID).ctid == CTID


def test_each_environment_has_its_own_org():
    save_selected_org("dev", SelectedOrg(USER_ID, CTID, "Org 03"))

    assert load_selected_org("sandbox", USER_ID) == NO_ORG


def test_delete():
    save_selected_org("dev", SelectedOrg(USER_ID, CTID, "Org 03"))

    delete_selected_org("dev")

    assert load_selected_org("dev", USER_ID) == NO_ORG


def test_delete_when_nothing_is_saved():
    delete_selected_org("dev")


@pytest.mark.parametrize("content", ["{not json", '["a", "list"]', ""])
def test_a_damaged_file_is_no_org(config_dir, content):
    (config_dir / "org-dev.json").write_text(content)

    assert load_selected_org("dev", USER_ID) == NO_ORG


def test_environment_name_cannot_escape_the_config_folder(config_dir):
    path = selected_org._org_file("../evil/env")

    assert path.parent == config_dir
    assert path.name == "org-.._evil_env.json"
