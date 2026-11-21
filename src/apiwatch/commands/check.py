from rich.console import Console

from apiwatch.core import check_url

console = Console()


async def run_check(url: str) -> None:
    console.print(f"Checking {url}...")
    result = await check_url(url)
    if result.success:
        console.print(
            f"[green]SUCCESS[/green]; status code: {result.status_code}, response time: {result.response_time_ms}"
        )
    else:
        if result.status_code is not None:
            console.print(f"[red]ERROR[/red]; status code: {result.status_code}")
        else:
            console.print(f"[red]NETWORK ERROR[/red]; error: {result.error}")
