from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from devflow_mcp.server import open_branch


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def test_clean_tree_creates_branch(toy_repo: Path) -> None:
    result = open_branch(str(toy_repo), "test-open-branch", "main")
    assert "Created branch" in result
    _git(toy_repo, "switch", "main")
    _git(toy_repo, "branch", "-D", "test-open-branch")


def test_dirty_tree_returns_error(toy_repo: Path) -> None:
    dirty_file = toy_repo / "dirty.txt"
    dirty_file.write_text("dirty")
    try:
        result = open_branch(str(toy_repo), "test-dirty-branch", "main")
        assert result.startswith("Error: working tree is not clean")
    finally:
        dirty_file.unlink(missing_ok=True)


def test_duplicate_branch_returns_error(toy_repo: Path) -> None:
    open_branch(str(toy_repo), "test-duplicate-branch", "main")
    try:
        result = open_branch(str(toy_repo), "test-duplicate-branch", "main")
        assert result.startswith("Error:")
    finally:
        _git(toy_repo, "switch", "main")
        _git(toy_repo, "branch", "-D", "test-duplicate-branch")
