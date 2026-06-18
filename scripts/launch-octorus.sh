#!/usr/bin/env bash
# Called by ScriptVisualizer. Opens a terminal window running run-octorus-review.sh.
# Env vars provided by the MCP server: REPO_PATH, BASE_REF, HEAD_REF, RESULT_PATH
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INNER="$SCRIPT_DIR/run-octorus-review.sh"
CMD="bash '$INNER' '$REPO_PATH' '$BASE_REF' '$HEAD_REF' '$RESULT_PATH'"

if [[ -n "${TMUX:-}" ]]; then
    tmux new-window "$CMD"
elif [[ "$(uname)" == "Darwin" ]]; then
    osascript \
        -e "tell application \"Terminal\" to do script \"$CMD\"" \
        -e "tell application \"Terminal\" to activate"
else
    xterm -e "bash '$INNER' '$REPO_PATH' '$BASE_REF' '$HEAD_REF' '$RESULT_PATH'" &
fi
