from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, call, patch

import pytest

from pr_viewer_mcp.visualizer import ScriptVisualizer, get_visualizer, register_visualizer


def test_script_visualizer_passes_env_vars(tmp_path: Path) -> None:
    result_path = tmp_path / "result"
    v = ScriptVisualizer(start_cmd="echo noop")

    with patch("pr_viewer_mcp.visualizer.subprocess.Popen") as mock_popen:
        v.start("/my/repo", "main", "feature/x", result_path)

    _, kwargs = mock_popen.call_args
    env = kwargs["env"]
    assert env["REPO_PATH"] == "/my/repo"
    assert env["BASE_REF"] == "main"
    assert env["HEAD_REF"] == "feature/x"
    assert env["RESULT_PATH"] == str(result_path)


def test_script_visualizer_splits_command(tmp_path: Path) -> None:
    v = ScriptVisualizer(start_cmd="bash /path/to/launch.sh --flag")

    with patch("pr_viewer_mcp.visualizer.subprocess.Popen") as mock_popen:
        v.start("/repo", "main", "HEAD", tmp_path / "result")

    args, _ = mock_popen.call_args
    assert args[0] == ["bash", "/path/to/launch.sh", "--flag"]


def test_register_and_get_visualizer(restore_visualizer: None) -> None:
    mock_v = MagicMock()
    register_visualizer(mock_v)
    assert get_visualizer() is mock_v
