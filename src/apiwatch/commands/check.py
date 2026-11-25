from rich.console import Console

from apiwatch.core import check_urls

console = Console()


async def run_check(
    urls: list[str],
    timeout: float = 5.0,
    concurrency: int = 10,
    retries: int = 0,
) -> int:
    console.print("Checking urls...")
    result = await check_urls(
        urls, timeout=timeout, concurrency=concurrency, retries=retries
    )
    for check in result:
        if check.success:
            console.print(
                f"[green]SUCCESS[/green];\n"
                f"url: {check.url}\n"
                f"status code: {check.status_code}\n"
                f"response time: {check.response_time_ms:.0f} ms\n"
            )
        else:
            if check.status_code is not None:
                console.print(
                    f"[red]ERROR[/red];\n"
                    f"url: {check.url}\n"
                    f"status code: {check.status_code}\n"
                )
            else:
                console.print(
                    f"[red]NETWORK ERROR[/red];\n"
                    f"url: {check.url}\n"
                    f"error: {check.error}\n"
                )
    all_successful = all(check.success for check in result)

    return 0 if all_successful else 1
