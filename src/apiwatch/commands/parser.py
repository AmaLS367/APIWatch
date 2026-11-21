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
    check_parser.add_argument("url")

    return parser
