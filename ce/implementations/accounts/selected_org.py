from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from ce.implementations.config import settings


@dataclass(frozen=True)
class SelectedOrg:
    user_id: str = ""
    ctid: str = ""
    name: str = ""

    @property
    def is_set(self) -> bool:
        return bool(self.ctid)


NO_ORG = SelectedOrg()


def _org_file(env_name: str) -> Path:
    # Read settings.CONFIG_DIR on every call: it can change after import
    # (tests point it at a temp folder), and a copied value would not follow.
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", env_name)
    return settings.CONFIG_DIR / f"org-{safe}.json"


def load_selected_org(env_name: str, user_id: str) -> SelectedOrg:
    path = _org_file(env_name)
    if not path.exists():
        return NO_ORG
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return NO_ORG
    if not isinstance(data, dict):
        return NO_ORG

    saved = SelectedOrg(
        user_id=str(data.get("user_id", "")),
        ctid=str(data.get("ctid", "")),
        name=str(data.get("name", "")),
    )
    if saved.user_id.casefold() != user_id.casefold():
        return NO_ORG
    return saved


def save_selected_org(env_name: str, org: SelectedOrg) -> None:
    settings.ensure_config_dir()
    path = _org_file(env_name)
    path.write_text(json.dumps(asdict(org), indent=2))
    path.chmod(0o600)


def delete_selected_org(env_name: str) -> None:
    path = _org_file(env_name)
    if path.exists():
        path.unlink()
