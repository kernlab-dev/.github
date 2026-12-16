#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
if [ ! -f uv.lock ] && [ ! -f pyproject.toml ]; then
  echo "::notice::无 pyproject.toml / uv.lock——跳过 Python 测试"
  exit 0
fi
tool="${PY_TEST%% *}"
if uv run --no-sync "$tool" --version >/dev/null 2>&1; then
  echo "+ uv run $PY_TEST"
  uv run --no-sync $PY_TEST
else
  echo "::notice::venv 无 $tool——跳过：$PY_TEST"
fi
