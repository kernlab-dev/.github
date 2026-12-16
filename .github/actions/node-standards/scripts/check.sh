#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
if [ -f pnpm-lock.yaml ]; then RUN="pnpm exec"
elif [ -f yarn.lock ]; then RUN="yarn"
elif [ -f package-lock.json ]; then RUN="npx --no-install"
else RUN="npm exec --"; fi
fail=0
run_gate() {
  label="$1"; cmd="$2"; tool="${cmd%% *}"
  if ! $RUN "$tool" --version >/dev/null 2>&1; then
    if [ "$MODE" = "enforce" ]; then
      echo "::error::node 规范检查缺工具：$label（$tool）"
      return 1
    fi
    echo "::notice::node 规范检查缺工具：$label（$tool），advisory 跳过"
    return 0
  fi
  echo "+ $RUN $cmd"
  if $RUN $cmd; then return 0; fi
  if [ "$MODE" = "enforce" ]; then
    echo "::error::node 规范检查失败：$label"
    return 1
  fi
  echo "::warning::node 规范检查失败：$label（advisory）"
  return 0
}
[ -n "${NODE_FORMAT:-}" ] && { run_gate "format" "$NODE_FORMAT" || fail=1; }
[ -n "${NODE_LINT:-}" ] && { run_gate "lint" "$NODE_LINT" || fail=1; }
[ -n "${NODE_TYPE:-}" ] && { run_gate "type" "$NODE_TYPE" || fail=1; }
exit $fail
