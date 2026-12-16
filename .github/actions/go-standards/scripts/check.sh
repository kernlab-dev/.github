#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
if [ "$MODE" = "off" ]; then exit 0; fi
fail=0
fmt_out=$(find . -type f -name '*.go' -not -path './vendor/*' -not -path './.git/*' -print0 | xargs -0 -r gofmt -l)
if [ -n "$fmt_out" ]; then
  echo "$fmt_out" | sed 's/^/  /'
  if [ "$MODE" = "enforce" ]; then
    echo "::error::go 规范检查失败：以下文件未 gofmt"
    fail=1
  else
    echo "::warning::go 规范检查：以下文件未 gofmt（advisory）"
  fi
fi
if command -v golangci-lint >/dev/null 2>&1; then
  if golangci-lint run ./...; then
    :
  elif [ "$MODE" = "enforce" ]; then
    echo "::error::go 规范检查失败：golangci-lint"
    fail=1
  else
    echo "::warning::go 规范检查失败：golangci-lint（advisory）"
  fi
elif [ "$MODE" = "enforce" ]; then
  echo "::error::runner 缺 golangci-lint——按 ops-kit/images/ci-runner/install.sh 补齐基线（CI-GATE §8）"
  fail=1
else
  echo "::notice::runner 未预装 golangci-lint——命名/体量仅审查（advisory）"
fi
exit $fail
