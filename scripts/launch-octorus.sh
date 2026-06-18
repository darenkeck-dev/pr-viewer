#!/usr/bin/env bash
# Called by ScriptVisualizer. Opens a new Terminal.app window that runs
# run-octorus-review.sh, which sets up the diff and runs `or --local`.
# Env vars provided by the MCP server:
#   REPO_PATH, BASE_REF, HEAD_REF, RESULT_PATH
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INNER="$SCRIPT_DIR/run-octorus-review.sh"

osascript \
    -e "tell application \"Terminal\" to do script \"bash '$INNER' '$REPO_PATH' '$BASE_REF' '$HEAD_REF' '$RESULT_PATH'\"" \
    -e "tell application \"Terminal\" to activate"
