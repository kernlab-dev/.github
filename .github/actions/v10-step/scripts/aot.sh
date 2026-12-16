#!/usr/bin/env bash
set -euo pipefail

if [ "${MODE:-setup}" = "preinstalled" ]; then
  command -v clang >/dev/null 2>&1 || { echo "::error::runner 缺 clang（NativeAOT）——ops-kit/images/ci-runner/install.sh"; exit 1; }
  dpkg -s zlib1g-dev >/dev/null 2>&1 || { echo "::error::runner 缺 zlib1g-dev（NativeAOT）"; exit 1; }
  echo "AOT 工具链已预装：$(clang --version | head -1)"
else
  sudo apt-get update
  sudo apt-get install -y clang zlib1g-dev
fi
