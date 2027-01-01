"""Offline tests of the Swegon Casa client protocol."""

import json
from unittest.mock import AsyncMock

import pytest

from custom_components.swegon_casa.client import SwegonCasaClient


@pytest.fixture
def client():
    """Return a client whose requests never reach a device."""
    instance = SwegonCasaClient("example.invalid", "user", "secret")
    instance._make_request = AsyncMock()
    return instance


@pytest.mark.parametrize(
    ("response", "expected"), [(None, False), ((401, None), False), ((200, {}), True)]
)
async def test_login(client, response, expected):
    """Login reports failure for missing/error responses and success for HTTP 200."""
    client._make_request.return_value = response

    assert await client.login() is expected
    client._make_request.assert_awaited_once_with(
        "/handle_login", "username=user&password=secret"
    )


async def test_fetch_data_keeps_zero_and_ignores_missing_values(client):
    """Only reported measurements become states, including numeric zero."""
    client.login = AsyncMock(return_value=True)
    client._make_request.return_value = (
        200,
        {
            "result": {
                "objects": [
                    {"id": "17", "properties": {"85": {"value": 20.5}}},
                    {"id": "27", "properties": {"85": {"value": 0}}},
                    {"id": "28", "properties": {"85": {"value": None}}},
                    {"id": "29", "properties": {}},
                ]
            }
        },
    )

    assert await client.fetch_data() == {"17": 20.5, "27": 0}
    path, body = client._make_request.await_args.args
    assert path == "/api"
    payload = json.loads(body)
    assert payload["method"] == "read"
    assert {obj["id"] for obj in payload["params"]["objects"]} >= {"17", "27"}


@pytest.mark.parametrize("response", [None, (500, {}), (200, None)])
async def test_fetch_data_handles_invalid_responses(client, response):
    """Network errors, HTTP errors, and malformed bodies produce no data."""
    client.login = AsyncMock(return_value=True)
    client._make_request.return_value = response

    assert await client.fetch_data() is None


async def test_fetch_data_stops_after_failed_login(client):
    """A failed login never submits the read request."""
    client.login = AsyncMock(return_value=False)

    assert await client.fetch_data() is None
    client._make_request.assert_not_awaited()


async def test_set_value_sends_write_request(client):
    """A write contains the selected object, value and device address."""
    client.login = AsyncMock(return_value=True)
    client._make_request.return_value = (200, {})

    assert await client.set_value("111", 3) is True
    path, body = client._make_request.await_args.args
    assert path == "/api"
    payload = json.loads(body)
    assert payload["method"] == "write"
    assert payload["params"]["objects"] == [
        {"id": "111", "properties": {"85": {"value": 3}}, "device": 255}
    ]


@pytest.mark.parametrize("response", [None, (403, {})])
async def test_set_value_handles_failed_write(client, response):
    """Failed requests do not report a successful write."""
    client.login = AsyncMock(return_value=True)
    client._make_request.return_value = response

    assert await client.set_value("111", 3) is False


async def test_set_value_stops_after_failed_login(client):
    """A write is not submitted when authentication fails."""
    client.login = AsyncMock(return_value=False)

    assert await client.set_value("111", 3) is False
    client._make_request.assert_not_awaited()
