"""Fuzz tests for scheduler robustness and MCP 4 MiB payload guard."""

from __future__ import annotations

from ultradian.engine import pack_ultradian_schedule
from ultradian.mcp_server import MAX_PAYLOAD_BYTES, handle_raw_line


def test_fuzz_empty_and_malformed_tasks() -> None:
    sched = pack_ultradian_schedule([], atp_budget=100)
    assert sched.atp_used == 0
    assert sched.blocks == ()

    sched2 = pack_ultradian_schedule([None, "bad", {"id": "x"}], atp_budget=-10)  # type: ignore[list-item]
    assert sched2.atp_budget == 0
    assert sched2.deferred_task_ids == ("x",)


def test_fuzz_mcp_oversized_payload_guard() -> None:
    oversized = (
        '{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"'
        + ("A" * (MAX_PAYLOAD_BYTES + 64))
        + '"}}'
    )
    resp = handle_raw_line(oversized)
    assert resp is not None
    assert resp["error"]["code"] == -32600
