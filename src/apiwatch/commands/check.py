from apiwatch.core import check_url
from rich.console import Console

console = Console()

def run_check(url: str) -> None:
    console.print(f"Checking {url}...")
    result = check_url(url)
    if result.success:
        console.print(f"[green]SUCCESS[/green]; status code: {result.status_code}, response time: {result.response_time_ms}")
    else:
        console.print(f"[red]ERROR[/red]; error: {result.error}")
