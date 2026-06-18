"""Integration test: runs an in-process MCP client against the real server.

The toy_repo fixture (see conftest.py) creates:
    main:              README.md
    feature/add-greet: + greet.py

The FakeVisualizer immediately writes a result so the blocking poll loop exits
without any real wall-clock delay.

Manual equivalent with mcp dev (see README.md):
    uv run mcp dev src/pr_viewer_mcp/server.py
"""

from __future__ import annotations

from pathlib import Path

import pytest
from mcp.shared.memory import create_connected_server_and_client_session

from pr_viewer_mcp.server import mcp
from pr_viewer_mcp.visualizer import register_visualizer


class FakeVisualizer:
    """Writes the result file immediately so the blocking loop exits at once."""

    def __init__(self, result: str = "accepted") -> None:
        self._result = result

    def start(self, repo_path: str, base_ref: str, head_ref: str, result_path: Path) -> None:
        result_path.write_text(self._result)


@pytest.mark.asyncio
async def test_open_review_returns_accepted(
    toy_repo: Path,
    restore_visualizer: None,
) -> None:
    register_visualizer(FakeVisualizer(result="accepted"))
    async with create_connected_server_and_client_session(mcp) as client:
        result = await client.call_tool(
            "open_review",
            {"repo_path": str(toy_repo), "base_ref": "main", "head_ref": "feature/add-greet"},
        )
    assert result.content[0].text == "accepted"  # type: ignore[union-attr]


@pytest.mark.asyncio
async def test_open_review_returns_rejected(
    toy_repo: Path,
    restore_visualizer: None,
) -> None:
    register_visualizer(FakeVisualizer(result="rejected"))
    async with create_connected_server_and_client_session(mcp) as client:
        result = await client.call_tool(
            "open_review",
            {"repo_path": str(toy_repo), "base_ref": "main", "head_ref": "feature/add-greet"},
        )
    assert result.content[0].text == "rejected"  # type: ignore[union-attr]
