"""Synchronous HTTP bridge for OpenAPI Generator 7.26.0 request serializers.

The generated httpx2 API methods are asynchronous and assume that the
response matches Swagger. The CLI uses synchronous workflows and some API
responses are not accurately described by Swagger. Keep request generation
in the SDK and retain the raw response for the calling adapter.
"""

from collections.abc import Callable
from typing import Any


def serialize_request(
    serializer: Callable[..., Any],
    *args: Any,
    form: bool = False,
    **kwargs: Any,
) -> dict[str, Any]:
    """Convert a generated request tuple into httpx2 request arguments."""
    method, url, headers, body, post_params = serializer(
        *args,
        **kwargs,
        _request_auth=None,
        _content_type="application/x-www-form-urlencoded"
        if form
        else "application/json",
        _headers={"Accept": "application/json"},
        _host_index=0,
    )
    request = {"method": method, "url": url, "headers": headers}
    if form:
        # IIR accepts repeated form keys for lists of verification method IDs.
        # These operations are described as body models, not form parameters.
        request["data"] = body if body is not None else dict(post_params or [])
    elif body is not None:
        request["json"] = body
    elif post_params:
        raise ValueError("Unexpected form parameters in JSON SDK request")
    return request
