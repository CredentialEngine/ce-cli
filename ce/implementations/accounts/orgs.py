from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from urllib.parse import quote

import click
import httpx2

from ce.implementations.utils.user_agent import USER_AGENT

PAGE_SIZE = 20
DOWNLOAD_TASK = "Download"


@dataclass(frozen=True)
class Organization:
    name: str
    ctid: str
    has_third_party_relationship: bool = False


def _field(data: dict, name: str, default: Any) -> Any:
    wanted = name.casefold()
    for key, value in data.items():
        if key.casefold() == wanted:
            return value
    return default


def _accounts_base(env) -> str:
    base = (env.accounts_base or "").rstrip("/")
    if not base:
        raise click.UsageError(
            "Accounts base URL is not configured for this environment."
        )
    return base


def _client(env, token: str) -> httpx2.Client:
    return httpx2.Client(
        timeout=60.0,
        verify=env.ssl_verify,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )


def _envelope(response: httpx2.Response) -> dict:
    try:
        envelope = response.json()
    except ValueError:
        return {}
    if not isinstance(envelope, dict):
        return {}
    return envelope


def _get_data(client: httpx2.Client, url: str, params: dict, action: str) -> dict:
    try:
        response = client.get(url, params=params)
    except httpx2.HTTPError:
        raise click.ClickException("Could not reach the Accounts site.") from None

    envelope = _envelope(response)
    message = str(_field(envelope, "status", "") or "")

    if response.status_code == 401:
        raise click.ClickException(
            "Accounts site rejected your session (HTTP 401). Run ce login again."
        )
    if response.status_code == 404:
        raise click.ClickException(
            "Your user was not found on the Accounts site (HTTP 404)."
        )
    if response.status_code == 400:
        raise click.ClickException(
            f"Could not {action}: {message or 'bad request'} (HTTP 400)."
        )
    if response.status_code != 200:
        raise click.ClickException(f"Could not {action} (HTTP {response.status_code}).")
    if not envelope:
        raise click.ClickException("Accounts site returned an invalid response.")

    if not _field(envelope, "valid", False):
        raise click.ClickException(
            f"Could not {action}: {message or 'request was not valid'}"
        )

    data = _field(envelope, "data", {})
    if not isinstance(data, dict):
        raise click.ClickException("Accounts site returned an invalid response.")
    return data


def check_membership(env, token: str, user_id: str, ctid: str, task: str) -> bool:
    url = (
        f"{_accounts_base(env)}/users/{quote(user_id, safe='')}/organizations/ismember"
    )
    with _client(env, token) as client:
        data = _get_data(
            client,
            url,
            {"ctid": ctid, "task": task},
            "check organization membership",
        )
    return _field(data, "isMember", False) is True


def fetch_all_orgs(env, token: str) -> list[Organization]:
    from ce.implementations.iir.did_ops import extract_user_id_from_token

    try:
        user_id = extract_user_id_from_token(token)
    except ValueError as exc:
        raise click.ClickException(str(exc)) from None

    url = f"{_accounts_base(env)}/users/{quote(user_id, safe='')}/organizations"
    orgs: list[Organization] = []
    seen: set[str] = set()
    page = 0

    with _client(env, token) as client:
        while True:
            data = _get_data(
                client,
                url,
                {"page": page, "count": PAGE_SIZE},
                "list organizations",
            )
            items = _field(data, "organizations", [])
            total = _field(data, "total", 0)
            if not isinstance(items, list):
                items = []
            if not isinstance(total, int):
                total = 0

            for item in items:
                if not isinstance(item, dict):
                    continue
                ctid = str(_field(item, "ctid", "") or "")
                if not ctid or ctid.casefold() in seen:
                    continue
                seen.add(ctid.casefold())
                orgs.append(
                    Organization(
                        name=str(_field(item, "name", "") or ""),
                        ctid=ctid,
                        has_third_party_relationship=bool(
                            _field(item, "hasThirdPartyRelationship", False)
                        ),
                    )
                )

            page += 1
            if not items or page * PAGE_SIZE >= total:
                break

    return sorted(orgs, key=lambda o: (o.name.casefold(), o.ctid))
