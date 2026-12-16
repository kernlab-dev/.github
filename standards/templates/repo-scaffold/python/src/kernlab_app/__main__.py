"""CLI 入口：python -m kernlab_app。"""

from __future__ import annotations

import argparse

from kernlab_app import __version__, greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kernlab-app", description="<一句话定位>")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("name", nargs="?", default="world", help="问候对象")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
