"""Wire-level regression tests for the generated IIR SDK bridge."""

from urllib.parse import parse_qs

import httpx2
import pytest

from ce.implementations.iir import did_ops
from ce.implementations.utils.user_agent import USER_AGENT

pytestmark = pytest.mark.unit


def test_iir_challenges_preserve_form_keys_and_array_response(monkeypatch):
    requests = []
    real_client = httpx2.Client

    def handler(request):
        requests.append(request)
        return httpx2.Response(200, json=[{"Challenge": "one"}, {"Challenge": "two"}])

    def make_client(**kwargs):
        assert kwargs["verify"] is True
        assert kwargs["timeout"] == 60.0
        return real_client(transport=httpx2.MockTransport(handler), **kwargs)

    monkeypatch.setattr(did_ops.httpx2, "Client", make_client)
    ok, result, error = did_ops.call_create_challenges(
        "ce-example",
        ["did:key:first", "did:key:second"],
        "token",
        "https://iir.example/",
        True,
    )
    assert ok, error
    assert result == [{"Challenge": "one"}, {"Challenge": "two"}]
    request = requests[0]
    assert request.url.path == "/iir-api/createChallenges"
    assert request.headers["Authorization"] == "Bearer token"
    assert request.headers["User-Agent"] == USER_AGENT
    assert request.headers["Accept"] == "application/json"
    assert request.headers["Content-Type"] == "application/x-www-form-urlencoded"
    assert parse_qs(request.content.decode()) == {
        "Ctid": ["ce-example"],
        "VerificationMethodIds": ["did:key:first", "did:key:second"],
    }


@pytest.mark.parametrize(
    "status, expected", [(400, "JWT validation failed"), (404, "Challenge not found")]
)
def test_iir_preserves_http_error_contract(monkeypatch, status, expected):
    real_client = httpx2.Client

    def handler(request):
        assert request.url.path == "/iir-api/validateJwt"
        assert parse_qs(request.content.decode()) == {
            "Jwt": ["test-token"],
            "ChallengeId": ["00000000-0000-0000-0000-000000000001"],
        }
        return httpx2.Response(status, text="not JSON")

    monkeypatch.setattr(
        did_ops.httpx2,
        "Client",
        lambda **kwargs: real_client(transport=httpx2.MockTransport(handler), **kwargs),
    )
    assert did_ops.call_verify_jwt_signature(
        "test-token",
        "00000000-0000-0000-0000-000000000001",
        "token",
        "https://iir.example",
        True,
    ) == (False, expected)
