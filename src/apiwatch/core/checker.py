import httpx

from apiwatch.core.models import CheckResult


def check_url(url: str) -> CheckResult:
    try:
        response = httpx.get(
            url,
            timeout=5.0,
            follow_redirects=True,
        )
    except httpx.RequestError as exc:
        return CheckResult(
                url=url,
                status_code=None,
                response_time_ms=None,
                success=False,
                error=str(exc)
            )

    return CheckResult(
        url=url,
        status_code=response.status_code,
        response_time_ms=response.elapsed.total_seconds() * 1000,
        success=response.is_success,
    )
