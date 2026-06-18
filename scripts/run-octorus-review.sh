#!/usr/bin/env bash
# Runs inside the Terminal.app window opened by launch-octorus.sh.
# Usage: run-octorus-review.sh <repo_path> <base_ref> <head_ref> <result_path>
set -euo pipefail

REPO_PATH="$1"
BASE_REF="$2"
HEAD_REF="$3"
RESULT_PATH="$4"

export PATH="$HOME/.cargo/bin:$PATH"

# Clone into a temp dir so the original repo is never touched.
WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT

echo "Setting up diff: $BASE_REF → $HEAD_REF"
git clone --no-hardlinks --branch "$HEAD_REF" "$REPO_PATH" "$WORK_DIR/repo" -q
cd "$WORK_DIR/repo"

# Move HEAD back to base_ref with changes staged — `or --local` reads `git diff HEAD`.
git reset --soft "origin/$BASE_REF" -q

echo "Launching octorus..."
echo "(Press q to quit octorus when done, then answer the prompt below)"
or --local --working-dir . || true   # TUI apps often exit non-zero; don't abort the script

# Accept/reject prompt after the user quits octorus.
echo ""
read -rp "Accept this diff? [a]ccept / [r]eject: " choice
if [[ "$choice" == [aA]* ]]; then
    echo "accepted" > "$RESULT_PATH"
else
    echo "rejected" > "$RESULT_PATH"
fi
echo "Result recorded: $(cat "$RESULT_PATH")"
