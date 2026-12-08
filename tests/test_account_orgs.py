"""Accounts site client: paged organization list and the ismember check."""

import base64
import json
from types import SimpleNamespace

import click
import httpx2
import pytest

from ce.implementations.accounts import orgs

pytestmark = pytest.mark.unit

USER_ID = "11111111-2222-3333-4444-555555555555"
ENV = SimpleNamespace(accounts_base="https://accounts.example/", ssl_verify=True)


def make_token(user_id: str = USER_ID) -> str:
    payload = base64.urlsafe_b64encode(json.dumps({"sub": user_id}).encode())
    return f"header.{payload.decode().rstrip('=')}.signature"


TOKEN = make_token()


def org(index: int, third_party: bool = False) -> dict:
    return {
        "Name": f"Org {index:02d}",
        "CTID": f"ce-{index:08d}-0000-0000-0000-000000000000",
        "HasThirdPartyRelationship": third_party,
    }


def envelope(data, valid: bool = True, status: str = "") -> dict:
    return {"valid": valid, "status": status, "data": data}


@pytest.fixture
def accounts(monkeypatch):
    """Send every request ce.implementations.accounts.orgs makes to a handler set by the test."""
    state = SimpleNamespace(requests=[], handler=None)
    real_client = orgs._client

    def handler(request):
        state.requests.append(request)
        return state.handler(request)

    def client_with_fake_transport(env, token):
        # Keep the real client's headers and timeout; only the transport is faked.
        real = real_client(env, token)
        real.close()
        return httpx2.Client(
            transport=httpx2.MockTransport(handler),
            headers=real.headers,
            timeout=real.timeout,
        )

    monkeypatch.setattr(orgs, "_client", client_with_fake_transport)
    return state


def paged(all_orgs, total=None):
    """A handler that pages all_orgs the way the server does (Skip(page * count))."""

    def handler(request):
        page = int(request.url.params["page"])
        count = int(request.url.params["count"])
        items = all_orgs[page * count : (page + 1) * count]
        body = {
            "Page": page,
            "Count": count,
            "Total": len(all_orgs) if total is None else total,
            "Organizations": items,
        }
        return httpx2.Response(200, json=envelope(body))

    return handler


# fetch_all_orgs


def test_fetches_every_page_twenty_at_a_time(accounts):
    accounts.handler = paged([org(i) for i in range(45)])

    result = orgs.fetch_all_orgs(ENV, TOKEN)

    assert len(result) == 45
    assert [r.url.params["page"] for r in accounts.requests] == ["0", "1", "2"]
    assert {r.url.params["count"] for r in accounts.requests} == {"20"}


def test_sends_the_bearer_token_to_the_users_own_path(accounts):
    accounts.handler = paged([org(1)])

    orgs.fetch_all_orgs(ENV, TOKEN)

    request = accounts.requests[0]
    assert request.url.host == "accounts.example"
    assert request.url.path == f"/users/{USER_ID}/organizations"
    assert request.headers["Authorization"] == f"Bearer {TOKEN}"
    assert request.headers["User-Agent"] == orgs.USER_AGENT


def test_a_single_page_needs_one_request(accounts):
    accounts.handler = paged([org(i) for i in range(3)])

    orgs.fetch_all_orgs(ENV, TOKEN)

    assert len(accounts.requests) == 1


def test_parses_name_ctid_and_third_party_flag_sorted_by_name(accounts):
    accounts.handler = paged([org(2), org(1, third_party=True)])

    result = orgs.fetch_all_orgs(ENV, TOKEN)

    assert result == [
        orgs.Organization("Org 01", org(1)["CTID"], True),
        orgs.Organization("Org 02", org(2)["CTID"], False),
    ]


def test_accepts_camel_case_keys(accounts):
    item = {"name": "Camel", "ctid": org(1)["CTID"], "hasThirdPartyRelationship": True}
    body = {"Valid": True, "Data": {"total": 1, "organizations": [item]}}
    accounts.handler = lambda request: httpx2.Response(200, json=body)

    assert orgs.fetch_all_orgs(ENV, TOKEN) == [
        orgs.Organization("Camel", org(1)["CTID"], True)
    ]


def test_an_org_repeated_across_pages_is_listed_once(accounts):
    items = [org(i) for i in range(25)]
    items.insert(21, org(0))
    accounts.handler = paged(items)

    result = orgs.fetch_all_orgs(ENV, TOKEN)

    assert len(result) == 25
    assert len({o.ctid for o in result}) == 25


def test_entries_without_a_ctid_are_skipped(accounts):
    accounts.handler = paged([org(1), {"Name": "No CTID"}, "not an object"])

    assert [o.name for o in orgs.fetch_all_orgs(ENV, TOKEN)] == ["Org 01"]


def test_an_empty_page_stops_paging_even_when_total_is_wrong(accounts):
    accounts.handler = paged([org(i) for i in range(45)], total=9999)

    result = orgs.fetch_all_orgs(ENV, TOKEN)

    assert len(result) == 45
    assert len(accounts.requests) == 4


def test_no_organizations(accounts):
    accounts.handler = paged([])

    assert orgs.fetch_all_orgs(ENV, TOKEN) == []
    assert len(accounts.requests) == 1


@pytest.mark.parametrize(
    "response,match",
    [
        (httpx2.Response(401), "Run ce login again"),
        (httpx2.Response(404), "not found on the Accounts site"),
        (
            httpx2.Response(400, json=envelope(None, False, "Bad page.")),
            "Bad page.",
        ),
        (httpx2.Response(500), r"list organizations \(HTTP 500\)"),
        (httpx2.Response(200, text="not json"), "invalid response"),
        (httpx2.Response(200, json=["not", "an", "object"]), "invalid response"),
        (
            httpx2.Response(200, json=envelope(None, False, "Something broke")),
            "Something broke",
        ),
        (httpx2.Response(200, json=envelope("not an object")), "invalid response"),
    ],
)
def test_errors_are_reported(accounts, response, match):
    accounts.handler = lambda request: response

    with pytest.raises(click.ClickException, match=match):
        orgs.fetch_all_orgs(ENV, TOKEN)


def test_connection_failure_is_reported(accounts):
    def offline(request):
        raise httpx2.ConnectError("offline")

    accounts.handler = offline

    with pytest.raises(click.ClickException, match="Could not reach the Accounts site"):
        orgs.fetch_all_orgs(ENV, TOKEN)


def test_missing_accounts_base_is_a_usage_error(accounts):
    env = SimpleNamespace(accounts_base="", ssl_verify=True)

    with pytest.raises(click.UsageError, match="Accounts base URL is not configured"):
        orgs.fetch_all_orgs(env, TOKEN)
    assert accounts.requests == []


def test_a_token_without_a_user_id_is_rejected(accounts):
    with pytest.raises(click.ClickException, match="userId"):
        orgs.fetch_all_orgs(ENV, "not-a-jwt")
    assert accounts.requests == []


# check_membership


def test_membership_check_sends_ctid_and_task(accounts):
    accounts.handler = lambda request: httpx2.Response(
        200, json=envelope({"isMember": True})
    )

    assert orgs.check_membership(
        ENV, TOKEN, USER_ID, org(3)["CTID"], orgs.DOWNLOAD_TASK
    )

    request = accounts.requests[0]
    assert request.url.path == f"/users/{USER_ID}/organizations/ismember"
    assert dict(request.url.params) == {"ctid": org(3)["CTID"], "task": "Download"}
    assert request.headers["Authorization"] == f"Bearer {TOKEN}"


@pytest.mark.parametrize(
    "data,expected",
    [
        ({"isMember": True}, True),
        ({"IsMember": True}, True),
        ({"isMember": False}, False),
        ({}, False),
        ({"isMember": "true"}, False),
    ],
)
def test_membership_is_true_only_for_a_real_true(accounts, data, expected):
    accounts.handler = lambda request: httpx2.Response(200, json=envelope(data))

    assert (
        orgs.check_membership(ENV, TOKEN, USER_ID, org(3)["CTID"], orgs.DOWNLOAD_TASK)
        is expected
    )


@pytest.mark.parametrize(
    "response,match",
    [
        (
            httpx2.Response(400, json=envelope(None, False, "CTID is required.")),
            r"CTID is required\. \(HTTP 400\)",
        ),
        (httpx2.Response(401), "Run ce login again"),
        (httpx2.Response(404), "not found on the Accounts site"),
    ],
)
def test_membership_errors_are_reported(accounts, response, match):
    accounts.handler = lambda request: response

    with pytest.raises(click.ClickException, match=match):
        orgs.check_membership(ENV, TOKEN, USER_ID, "", orgs.DOWNLOAD_TASK)
