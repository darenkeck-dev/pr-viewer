from __future__ import annotations

import asyncio
import os
import tempfile
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from pr_viewer_mcp.visualizer import ScriptVisualizer, get_visualizer, register_visualizer

_env = os.environ.get("PR_VIEWER_SCRIPTS_DIR")
_SCRIPTS_DIR = Path(_env) if _env else Path(__file__).parent.parent.parent / "scripts"

mcp = FastMCP("pr-viewer")

register_visualizer(ScriptVisualizer(start_cmd=f"bash {_SCRIPTS_DIR / 'launch-octorus.sh'}"))


@mcp.tool()
def health_check() -> str:
    """Confirm the PR Viewer MCP server is running."""
    return "ok"


@mcp.tool()
async def open_review(
    repo_path: str,
    base_ref: str = "main",
    head_ref: str = "HEAD",
) -> str:
    """Open the diff visualizer for the given repo and refs.

    Blocks until the user accepts or rejects the diff in the visualizer.
    Returns "accepted" or "rejected".
    """
    fd, tmp = tempfile.mkstemp(suffix=".review_result")
    os.close(fd)
    os.unlink(tmp)
    result_path = Path(tmp)
    get_visualizer().start(repo_path, base_ref, head_ref, result_path)
    while not result_path.exists():
        await asyncio.sleep(1)
    result = result_path.read_text().strip()
    result_path.unlink(missing_ok=True)
    return result


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
