import asyncio
import sys

from .app import run


def main() -> int:
    return asyncio.run(run())


if __name__ == "__main__":
    sys.exit(main())
