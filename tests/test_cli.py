import sys
from unittest.mock import AsyncMock, Mock

import httpx
import pytest
from pytest import MonkeyPatch

from apiwatch.app import run

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


async def test_cli_returns_zero_on_success(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 200
    response.is_success = True
    response.elapsed.total_seconds.return_value = 0.25

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(return_value=response),
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["APIWatch", "check", "https://example.com"],
    )

    result = await run()

    assert result == 0


async def test_cli_returns_one_on_http_error(monkeypatch: MonkeyPatch) -> None:
    response = Mock()
    response.status_code = 500
    response.is_success = False
    response.elapsed.total_seconds.return_value = 0.25

    monkeypatch.setattr(
        httpx.AsyncClient,
        "get",
        AsyncMock(return_value=response),
    )
    monkeypatch.setattr(
        sys,
        "argv",
        ["APIWatch", "check", "https://httpbin.org/status/500"],
    )

    result = await run()

    assert result == 1


async def test_invalid_arguments(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        ["APIWatch", "six-seven-beeeeeee"],
    )

    with pytest.raises(SystemExit) as exc:
        await run()

    assert exc.value.code == 2
