from apiwatch.commands.check import run_check
from apiwatch.commands.parser import build_parser


async def run() -> None:
    parser = build_parser()
    args = parser.parse_args()

    match args.command:
        case "check":
            await run_check(
                args.urls,
                timeout=args.timeout,
                concurrency=args.concurrency,
                retries=args.retries,
            )
