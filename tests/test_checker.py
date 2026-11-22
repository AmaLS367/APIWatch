import asyncio
from unittest.mock import AsyncMock, Mock

import httpx
import pytest
from pytest import MonkeyPatch

from apiwatch.core import check_url, check_urls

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

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client)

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

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client)

    assert result.success is False
    assert result.status_code == 500
    assert result.response_time_ms == 250


async def test_check_url_network_error(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(side_effect=httpx.ConnectError("Connection failed")),
    )

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client)

    assert result.success is False
    assert result.status_code is None
    assert result.response_time_ms is None
    assert result.error == "Connection failed"


async def test_check_url_retry_succeeds_with_backoff(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.is_success = True
    response.elapsed.total_seconds.return_value = 0.1

    get_mock = AsyncMock(
        side_effect=[
            httpx.ConnectError("Attempt 1 failed"),
            httpx.ConnectError("Attempt 2 failed"),
            response,
        ]
    )
    sleep_delays: list[float] = []

    async def fake_sleep(delay: float) -> None:
        sleep_delays.append(delay)

    monkeypatch.setattr(httpx.AsyncClient, "get", get_mock)
    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client, retries=2)

    assert result.success is True
    assert result.status_code == 200
    assert result.error is None
    assert get_mock.await_count == 3
    assert sleep_delays == [1.0, 2.0]


async def test_check_url_retries_exhausted(monkeypatch: MonkeyPatch) -> None:
    get_mock = AsyncMock(
        side_effect=[
            httpx.ConnectError("Error 1"),
            httpx.ConnectError("Error 2"),
            httpx.ConnectError("Final error"),
        ]
    )
    sleep_delays: list[float] = []

    async def fake_sleep(delay: float) -> None:
        sleep_delays.append(delay)

    monkeypatch.setattr(httpx.AsyncClient, "get", get_mock)
    monkeypatch.setattr(asyncio, "sleep", fake_sleep)

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client, retries=2)

    assert result.success is False
    assert result.status_code is None
    assert result.response_time_ms is None
    assert result.error == "Final error"
    assert get_mock.await_count == 3
    assert sleep_delays == [1.0, 2.0]


async def test_check_url_no_retry_on_http_error(
    monkeypatch: MonkeyPatch,
) -> None:
    response = Mock()
    response.status_code = 500
    response.is_success = False
    response.elapsed.total_seconds.return_value = 0.2

    get_mock = AsyncMock(return_value=response)
    sleep_mock = AsyncMock()

    monkeypatch.setattr(httpx.AsyncClient, "get", get_mock)
    monkeypatch.setattr(asyncio, "sleep", sleep_mock)

    async with httpx.AsyncClient(timeout=1) as client:
        result = await check_url("https://example.com", client, retries=3)

    assert result.success is False
    assert result.status_code == 500
    assert get_mock.await_count == 1
    sleep_mock.assert_not_awaited()


async def test_check_urls_multiple(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.elapsed.total_seconds.return_value = 0.25

    urls = [
        "https://example.com",
        "https://github.com",
        "https://google.com",
    ]

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(return_value=response),
    )

    results = await check_urls(urls)
    results_urls = [result.url for result in results]

    assert len(results) == 3
    assert results_urls == urls


async def test_check_urls_forwards_retries(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.is_success = True
    response.elapsed.total_seconds.return_value = 0.1

    get_mock = AsyncMock(
        side_effect=[
            httpx.ConnectError("Temporary failure"),
            response,
        ]
    )
    sleep_mock = AsyncMock()

    monkeypatch.setattr(httpx.AsyncClient, "get", get_mock)
    monkeypatch.setattr(asyncio, "sleep", sleep_mock)

    results = await check_urls(["https://example.com"], retries=1)

    assert len(results) == 1
    assert results[0].success is True
    assert get_mock.await_count == 2
    sleep_mock.assert_awaited_once_with(1.0)


async def test_check_urls_empty() -> None:
    results = await check_urls([])

    assert results == []


async def test_check_urls_invalid_concurrency() -> None:
    with pytest.raises(ValueError):
        await check_urls([], concurrency=-12)

    with pytest.raises(ValueError):
        await check_urls([], concurrency=0)


async def test_check_urls_invalid_timeout() -> None:
    with pytest.raises(ValueError):
        await check_urls([], timeout=-12)

    with pytest.raises(ValueError):
        await check_urls([], timeout=0)


async def test_check_urls_invalid_retries() -> None:
    with pytest.raises(ValueError):
        await check_urls([], retries=-12)


async def test_check_urls_concurrency_limit(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.is_success = True
    response.elapsed.total_seconds.return_value = 0.25

    urls = [
        "https://example.com",
        "https://github.com",
        "https://google.com",
        "https://httpbin.org/get",
        "https://www.python.org",
    ]

    active: int = 0
    max_active: int = 0

    async def fake_get(self: httpx.AsyncClient, url: str) -> Mock:
        nonlocal active
        nonlocal max_active

        active += 1
        max_active = max(active, max_active)
        await asyncio.sleep(0.05)
        active -= 1

        return response

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        fake_get,
    )

    results = await check_urls(urls, concurrency=2)

    assert len(results) == 5
    assert max_active == 2
