#!/usr/bin/env python3
"""v10 .NET 测试：solution 一次成型或逐工程，带重试与过滤。"""
from __future__ import annotations

import os
import subprocess
import sys
import time

# Windows runner 默认 cp1252，中文日志会抛 UnicodeEncodeError；统一按 UTF-8 输出。
for _stream in (sys.stdout, sys.stderr):
    _reconfigure = getattr(_stream, "reconfigure", None)
    if _reconfigure is not None:
        _reconfigure(encoding="utf-8", errors="replace")

BUILD_CONFIG = os.environ.get("BUILD_CONFIG", "Release")
SOLUTION_MODE = os.environ.get("TEST_SOLUTION_MODE", "false").lower() == "true"
SOLUTION = os.environ.get("SOLUTION", "")
PROJECTS = os.environ.get("TEST_PROJECTS", "")
FILTER = os.environ.get("TEST_FILTER", "")
RETRIES = int(os.environ.get("RETRIES", "0") or "0")


def test_once(target: str) -> int:
    cmd = ["dotnet", "test", target, "-c", BUILD_CONFIG, "--no-build", "--nologo"]
    if FILTER:
        cmd += ["--filter", FILTER]
    print("+ " + " ".join(cmd), flush=True)
    return subprocess.call(cmd)


def run_with_retry(target: str) -> bool:
    attempts = RETRIES + 1
    for i in range(1, attempts + 1):
        if test_once(target) == 0:
            return True
        if i < attempts:
            print(f"::warning::{target} 第 {i} 次失败，10s 后重试（吸收 runner 噪音）", flush=True)
            time.sleep(10)
    print(f"::error::{target} 重试 {RETRIES} 次后仍红", flush=True)
    return False


def main() -> int:
    if SOLUTION_MODE:
        if not SOLUTION:
            print("::error::test_solution=true 需要 solution", flush=True)
            return 1
        return 0 if run_with_retry(SOLUTION) else 1

    failed = False
    for proj in PROJECTS.split():
        if not os.path.exists(proj):
            continue
        if not run_with_retry(proj):
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
