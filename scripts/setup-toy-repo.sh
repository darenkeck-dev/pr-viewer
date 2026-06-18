#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)/toy-repo"

if [ -d "$REPO_DIR" ]; then
    echo "toy-repo already exists at $REPO_DIR"
    exit 0
fi

mkdir -p "$REPO_DIR"

git -C "$REPO_DIR" init -b main
git -C "$REPO_DIR" config user.email "test@example.com"
git -C "$REPO_DIR" config user.name "Test User"

echo "# Toy Repo" > "$REPO_DIR/README.md"
git -C "$REPO_DIR" add README.md
git -C "$REPO_DIR" commit -m "initial commit"

git -C "$REPO_DIR" checkout -b feature/add-greet
cat > "$REPO_DIR/greet.py" << 'EOF'
def greet(name: str) -> str:
    return f"Hello, {name}!"
EOF
git -C "$REPO_DIR" add greet.py
git -C "$REPO_DIR" commit -m "add greet function"

echo "toy-repo created at $REPO_DIR"
echo "  base_ref:  main"
echo "  head_ref:  feature/add-greet"
