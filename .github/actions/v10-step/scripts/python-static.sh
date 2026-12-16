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
  exit 0
fi
run_tool() {
  cmd="$1"; tool="${cmd%% *}"
  if uv run --no-sync "$tool" --version >/dev/null 2>&1; then
    echo "+ uv run $cmd"
    uv run --no-sync $cmd
  else
    echo "::notice::venv 无 $tool——跳过：$cmd"
  fi
}
if [ -n "${PY_FORMAT:-}" ]; then run_tool "$PY_FORMAT"; fi
if [ -n "${PY_LINT:-}" ]; then run_tool "$PY_LINT"; fi
if [ -n "${PY_TYPE:-}" ]; then run_tool "$PY_TYPE"; fi
