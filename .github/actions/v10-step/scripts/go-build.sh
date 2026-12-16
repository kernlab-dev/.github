#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
echo "go 栈目录：$(pwd)"
go build ./...
go vet ./...
