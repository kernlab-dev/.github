#!/usr/bin/env bash
set -euo pipefail

ACTION_PATH="${GITHUB_ACTION_PATH//\\//}"
SCRIPT="$ACTION_PATH/../../../standards/tools/ci-standards.py"
if [ ! -f "$SCRIPT" ]; then
  echo "::error::composite action 包内缺少 standards/tools/ci-standards.py（$SCRIPT）"
  exit 1
fi
if command -v python3 >/dev/null 2>&1 && python3 -c 'pass' >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "::error::standards 阶段需要 python3/python"
  exit 1
fi
"$PY" "$SCRIPT" \
  --mode "$MODE" --stacks "$STACKS" --baseline "$BASELINE" --root "$GITHUB_WORKSPACE" \
  --node-dir "$NODE_DIR" --python-dir "$PYTHON_DIR" --go-dir "$GO_DIR"
