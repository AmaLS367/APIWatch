import asyncio

import httpx

from apiwatch.core.models import CheckResult


async def check_url(url: str, client: httpx.AsyncClient) -> CheckResult:
    try:
        response = await client.get(url)
    except httpx.RequestError as exc:
        return CheckResult(
            url=url,
            status_code=None,
            response_time_ms=None,
            success=False,
            error=str(exc),
        )

    return CheckResult(
        url=url,
        status_code=response.status_code,
        response_time_ms=response.elapsed.total_seconds() * 1000,
        success=response.is_success,
    )


async def check_urls(
    urls: list[str],
    concurrency: int = 10,
    timeout: float = 5.0,
) -> list[CheckResult]:
    if concurrency < 1:
        raise ValueError("concurrency must be positive")

    if timeout <= 0:
        raise ValueError("timeout must be positive")

    semaphore = asyncio.Semaphore(concurrency)

    async with httpx.AsyncClient(
        timeout=timeout,
        follow_redirects=True,
    ) as client:

        async def limited_check(url: str) -> CheckResult:
            async with semaphore:
                return await check_url(url, client)

        tasks = [limited_check(url) for url in urls]
        return await asyncio.gather(*tasks)
