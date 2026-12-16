#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
go test ./... ${GO_TEST_ARGS:-}
