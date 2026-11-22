import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="apiwatch",
        description="CLI tool for monitoring HTTP APIs",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    check_parser = subparsers.add_parser(
        "check",
        help="Check an API endpoint",
    )
    check_parser.add_argument(
        "urls", nargs="+", help="One or more API endpoint URLs to check"
    )
    check_parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds (default: 5.0)",
    )
    check_parser.add_argument(
        "-c",
        "--concurrency",
        type=int,
        default=10,
        help="Maximum number of concurrent requests (default: 10)",
    )
    check_parser.add_argument(
        "-r",
        "--retries",
        type=int,
        default=0,
        help="Retries number (default: 0)",
    )

    return parser
