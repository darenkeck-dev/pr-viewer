#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)/toy-repo"

if [ ! -d "$REPO_DIR" ]; then
    echo "toy-repo not found at $REPO_DIR"
    exit 0
fi

rm -rf "$REPO_DIR"
echo "toy-repo removed"
