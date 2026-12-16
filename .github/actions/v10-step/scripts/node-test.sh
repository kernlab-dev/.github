#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
echo "+ $NODE_TEST"
$NODE_TEST
