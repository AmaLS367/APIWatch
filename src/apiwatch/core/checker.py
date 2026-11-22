import asyncio

import httpx

from apiwatch.core.models import CheckResult


async def check_url(
    url: str,
    client: httpx.AsyncClient,
    retries: int = 0,
    backoff_factor: float = 1.0,
) -> CheckResult:
    last_error: str | None = None

    for attempt in range(retries + 1):
        try:
            response = await client.get(url)
            return CheckResult(
                url=url,
                status_code=response.status_code,
                response_time_ms=response.elapsed.total_seconds() * 1000,
                success=response.is_success,
            )
        except httpx.RequestError as exc:
            last_error = str(exc)
            if attempt < retries:
                await asyncio.sleep(backoff_factor * (2**attempt))

    return CheckResult(
        url=url,
        status_code=None,
        response_time_ms=None,
        success=False,
        error=last_error,
    )


async def check_urls(
    urls: list[str],
    concurrency: int = 10,
    timeout: float = 5.0,
    retries: int = 0,
) -> list[CheckResult]:
    if concurrency < 1:
        raise ValueError("concurrency must be positive")

    if timeout <= 0:
        raise ValueError("timeout must be positive")

    if retries < 0:
        raise ValueError("retries must be non-negative")

    semaphore = asyncio.Semaphore(concurrency)

    async with httpx.AsyncClient(
        timeout=timeout,
        follow_redirects=True,
    ) as client:

        async def limited_check(url: str) -> CheckResult:
            async with semaphore:
                return await check_url(url, client, retries=retries)

        tasks = [limited_check(url) for url in urls]
        return await asyncio.gather(*tasks)
