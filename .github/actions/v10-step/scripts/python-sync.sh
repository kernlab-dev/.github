#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
echo "python 栈目录：$(pwd)"
if [ -f uv.lock ]; then
  uv sync --frozen
elif [ -f pyproject.toml ]; then
  uv sync
else
  echo "::notice::无 pyproject.toml / uv.lock——python 栈只做解释器断言"
fi
