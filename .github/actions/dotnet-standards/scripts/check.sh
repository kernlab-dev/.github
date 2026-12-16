#!/usr/bin/env bash
set -euo pipefail

if [ -n "${SOLUTION:-}" ]; then set -- "$SOLUTION"; else set --; fi
if dotnet format "$@" --verify-no-changes --no-restore; then
  exit 0
fi
if [ "$MODE" = "enforce" ]; then
  echo "::error::.NET 规范检查失败：dotnet format --verify-no-changes"
  exit 1
fi
echo "::warning::.NET 规范检查失败：dotnet format --verify-no-changes（advisory）"
exit 0
