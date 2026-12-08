"""Check PyPI for a newer release of ce-cli. Used by `ce version --check`."""

from __future__ import annotations

from rich.console import Console

from ce import __version__
from ce.implementations.utils.user_agent import USER_AGENT


def check_for_update(console: Console) -> None:
    """Query PyPI for the latest published version of ce-cli."""
    import httpx2

    try:
        with console.status("Checking for updates…"):
            resp = httpx2.get(
                "https://pypi.org/pypi/ce-cli/json",
                timeout=5,
                headers={"User-Agent": USER_AGENT},
                follow_redirects=True,
            )
        if not resp.is_success:
            console.print("Could not reach PyPI.")
            return

        latest = resp.json()["info"]["version"]
    except (httpx2.HTTPError, ValueError, KeyError, TypeError) as exc:
        console.print(f"Update check failed: {exc}")
        return

    if latest == __version__:
        console.print("You are up to date.")
    else:
        console.print(
            f"Warning: A newer version is available: "
            f"{latest}  (you have {__version__})\n"
            f"  Upgrade with: pip install --upgrade ce-cli"
        )
