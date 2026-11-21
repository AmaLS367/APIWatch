from apiwatch.commands.parser import build_parser
from apiwatch.commands.check import run_check


def run() -> None:
    parser = build_parser()
    args = parser.parse_args()

    match args.command:
        case "check":
            run_check(args.url)