#!/usr/bin/env bash
set -euo pipefail

s=",$(echo "${STACKS:-dotnet}" | tr -d ' '),"
for id in dotnet node python go; do
  case "$s" in
    *",$id,"*) echo "$id=true" >> "$GITHUB_OUTPUT" ;;
    *)         echo "$id=false" >> "$GITHUB_OUTPUT" ;;
  esac
done
unknown=$(echo "${STACKS:-dotnet}" | tr ',' '\n' | sed '/^$/d' | grep -vxE 'dotnet|node|python|go' || true)
if [ -n "$unknown" ]; then
  echo "::error::未知 stack：$unknown（允许 dotnet,node,python,go）"
  exit 1
fi
