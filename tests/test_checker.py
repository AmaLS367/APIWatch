from unittest.mock import AsyncMock, Mock

import httpx
import pytest
from pytest import MonkeyPatch

from apiwatch.core import check_url

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


async def test_check_url_success(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.is_success = True
    response.elapsed.total_seconds.return_value = 0.12

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(return_value=response),
    )

    result = await check_url("https://example.com")

    assert result.success is True
    assert result.status_code == 200
    assert result.response_time_ms == 120
    assert result.error is None


async def test_check_url_http_error(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 500
    response.is_success = False
    response.elapsed.total_seconds.return_value = 0.25

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(return_value=response),
    )

    result = await check_url("https://example.com")

    assert result.success is False
    assert result.status_code == 500
    assert result.response_time_ms == 250


async def test_check_url_network_error(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(side_effect=httpx.ConnectError("Connection failed")),
    )

    result = await check_url("https://example.com")

    assert result.success is False
    assert result.status_code is None
    assert result.response_time_ms is None
    assert result.error == "Connection failed"
