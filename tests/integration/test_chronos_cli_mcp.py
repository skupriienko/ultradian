"""Integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from ultradian.cli import main as cli_main
from ultradian.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_end_to_end(tmp_path: Path) -> None:
    tasks_file = tmp_path / "tasks.json"
    tasks_file.write_text(
        json.dumps([{"id": "t1", "atp_cost": 40, "minutes": 45}]),
        encoding="utf-8",
    )
    assert (
        cli_main(["match-chronotype", "--chronotype", "lark", "--hour", "9", "--task", "deep_work"])
        == 0
    )
    assert cli_main(["pack-ultradian", str(tasks_file), "--atp-budget", "100"]) == 0
    assert cli_main(["hormesis", "--stress", "60", "--recovery", "65"]) == 0
    assert cli_main(["aequilibrium", "--load", "60", "--sleep-hours", "7.5", "--debt", "10"]) == 0
    assert cli_main(["biorhythm-risk", "--chronotype", "lark", "--hour", "9", "--loc", "50"]) == 0
    assert cli_main(["license"]) == 0


def test_integration_mcp_stdio_2026_07_28() -> None:
    requests = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {"protocolVersion": MCP_PROTOCOL_VERSION},
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "match_chronotype_slot",
                "arguments": {"chronotype": "lark", "hour": 9, "task_type": "deep_work"},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "calibrate_hormesis_zone",
                "arguments": {"stress": 60.0, "recovery": 65.0},
            },
        },
    ]
    stdin_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    lines = [json.loads(line) for line in stdout_buf.getvalue().splitlines() if line.strip()]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(lines[2]["result"]["tools"]) >= 4
    assert json.loads(lines[3]["result"]["content"][0]["text"])["recommended"] is True
    assert json.loads(lines[4]["result"]["content"][0]["text"])["zone"] == "hormetic"
