from apiwatch.core import check_url

def run_check(url: str) -> None:
    print(f"Checking {url}...")
    result = check_url(url)
    print(result)
