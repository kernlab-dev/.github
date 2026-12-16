#!/usr/bin/env bash
set -euo pipefail

if [ -n "${PROJECT_DIR:-}" ]; then cd "$PROJECT_DIR"; fi
echo "node 栈目录：$(pwd)"
if [ -f pnpm-lock.yaml ]; then
  command -v pnpm >/dev/null 2>&1 || npm install -g pnpm
  pnpm install --frozen-lockfile
elif [ -f yarn.lock ]; then
  command -v yarn >/dev/null 2>&1 || npm install -g yarn
  yarn install --immutable
elif [ -f package-lock.json ]; then
  npm ci
else
  npm install
fi
if [ -n "${NODE_BUILD:-}" ]; then
  echo "+ $NODE_BUILD"
  $NODE_BUILD
fi
