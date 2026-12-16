#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
if [ "$MODE" = "off" ]; then exit 0; fi
if [ ! -f uv.lock ] && [ ! -f pyproject.toml ]; then
  echo "::notice::无 pyproject.toml / uv.lock——跳过 Python 规范检查"
  exit 0
fi

run_tool() {
  label="$1"; cmd="$2"; tool="${cmd%% *}"
  if ! uv run --no-sync "$tool" --version >/dev/null 2>&1; then
    if [ "$MODE" = "enforce" ]; then
      echo "::error::python 规范检查缺工具：$label（$tool）"
      return 1
    fi
    echo "::notice::venv 无 $tool——跳过：$label"
    return 0
  fi
  echo "+ uv run $cmd"
  if uv run --no-sync $cmd; then return 0; fi
  if [ "$MODE" = "enforce" ]; then
    echo "::error::python 规范检查失败：$label"
    return 1
  fi
  echo "::warning::python 规范检查失败：$label（advisory）"
  return 0
}

fail=0
[ -n "${PY_FORMAT:-}" ] && { run_tool "format" "$PY_FORMAT" || fail=1; }
[ -n "${PY_LINT:-}" ] && { run_tool "lint" "$PY_LINT" || fail=1; }
[ -n "${PY_TYPE:-}" ] && { run_tool "type" "$PY_TYPE" || fail=1; }
exit $fail
