#!/usr/bin/env bash
set -euo pipefail

fail=0
need() { command -v "$1" >/dev/null 2>&1 || { echo "::error::runner 缺 $1（$2）"; fail=1; }; }
if [ "${GET_DOTNET:-false}" = "true" ]; then
  need dotnet '.NET SDK'
  dotnet --list-sdks 2>/dev/null | head -3 || true
fi
if [ "${GET_NODE:-false}" = "true" ]; then
  need node 'Node.js'; need npm 'npm'
  if command -v node >/dev/null 2>&1; then
    got=$(node --version | sed 's/^v//' | cut -d. -f1)
    [ "$got" = "${NODE_WANT%%.*}" ] || { echo "::error::node major=$got，期望 ${NODE_WANT%%.*}"; fail=1; }
  fi
fi
if [ "${GET_PYTHON:-false}" = "true" ]; then
  need uv 'uv（Python）'
  uv python find "$PY_WANT" >/dev/null 2>&1 || { echo "::error::uv 找不到 CPython $PY_WANT（UV_PYTHON_INSTALL_DIR 未生效？）"; fail=1; }
fi
if [ "${GET_GO:-false}" = "true" ]; then
  need go 'Go'
  if command -v go >/dev/null 2>&1; then
    gv=$(go env GOVERSION)
    want="go${GO_WANT}"
    case "$want" in
      *.*.*) [ "$gv" = "$want" ] || { echo "::error::go=$gv，期望 $want"; fail=1; } ;;
      *) case "$gv" in "$want".*) ;; *) echo "::error::go=$gv，期望 $want.x"; fail=1 ;; esac ;;
    esac
  fi
fi
if [ "$fail" -ne 0 ]; then
  echo "::error::自建机工具链基线缺失——按 ops-kit/images/ci-runner/install.sh 补齐后重跑（CI-GATE §8）"
  exit 1
fi
echo "工具链就绪：$(dotnet --version 2>/dev/null || true) | $(node --version 2>/dev/null || true) | $(uv --version 2>/dev/null || true) | $(go env GOVERSION 2>/dev/null || true)"
