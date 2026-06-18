from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from pr_viewer_mcp.visualizer import get_visualizer, register_visualizer

PROJECT_ROOT = Path(__file__).parent.parent
SETUP_SCRIPT = PROJECT_ROOT / "scripts" / "setup-toy-repo.sh"
TOY_REPO = PROJECT_ROOT / "toy-repo"


@pytest.fixture
def restore_visualizer():
    """Restore the global visualizer after each test that swaps it."""
    original = get_visualizer()
    yield
    register_visualizer(original)


@pytest.fixture(scope="session")
def toy_repo() -> Path:
    """Ensure toy-repo exists (runs scripts/setup-toy-repo.sh if needed).

    The repo is not torn down after the session so it can be reused for manual
    testing. Run scripts/teardown-toy-repo.sh to remove it.

    Layout:
        main:              README.md
        feature/add-greet: + greet.py
    """
    subprocess.run(["bash", str(SETUP_SCRIPT)], check=True, capture_output=True)
    return TOY_REPO
