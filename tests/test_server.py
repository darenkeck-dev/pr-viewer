from __future__ import annotations

from devflow_mcp.server import health_check


def test_health_check_returns_ok() -> None:
    assert health_check() == "ok"
