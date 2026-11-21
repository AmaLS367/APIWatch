from apiwatch.commands.check import run_check
from apiwatch.commands.parser import build_parser


def run() -> None:
    parser = build_parser()
    args = parser.parse_args()

    match args.command:
        case "check":
            run_check(args.url)
