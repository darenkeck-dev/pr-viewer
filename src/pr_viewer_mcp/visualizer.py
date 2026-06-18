from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


class Visualizer(Protocol):
    def start(self, repo_path: str, base_ref: str, head_ref: str, result_path: Path) -> None: ...


@dataclass
class ScriptVisualizer:
    """Launches an arbitrary shell command with repo/ref context passed as env vars.

    The script receives REPO_PATH, BASE_REF, HEAD_REF, and RESULT_PATH. It must
    write "accepted" or "rejected" to RESULT_PATH when the user finishes reviewing.
    """

    start_cmd: str

    def start(self, repo_path: str, base_ref: str, head_ref: str, result_path: Path) -> None:
        env = {
            **os.environ,
            "REPO_PATH": repo_path,
            "BASE_REF": base_ref,
            "HEAD_REF": head_ref,
            "RESULT_PATH": str(result_path),
        }
        subprocess.Popen(
            shlex.split(self.start_cmd),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )


_visualizer: Visualizer = ScriptVisualizer(start_cmd="true")


def register_visualizer(v: Visualizer) -> None:
    global _visualizer
    _visualizer = v


def get_visualizer() -> Visualizer:
    return _visualizer
