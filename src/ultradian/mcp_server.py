"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for ultradian."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    match_chronotype_slot,
    pack_ultradian_schedule,
)
from .license_guard import check_license_status

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "ultradian-mcp"
SERVER_VERSION = "0.1.2"
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "match_chronotype_slot",
        "description": "Compute energy alignment score for chronotype, hour, and task type.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "chronotype": {"type": "string", "enum": ["lark", "owl", "third_bird"]},
                "hour": {"type": "integer"},
                "task_type": {
                    "type": "string",
                    "enum": ["deep_work", "analytical", "creative", "admin"],
                },
            },
            "required": ["chronotype", "hour", "task_type"],
        },
    },
    {
        "name": "pack_ultradian_schedule",
        "description": "Pack tasks into 90/20 ultradian blocks within cognitive ATP budget.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "tasks": {"type": "array"},
                "atp_budget": {"type": "integer", "default": 100},
            },
            "required": ["tasks"],
        },
    },
    {
        "name": "calibrate_hormesis_zone",
        "description": "Classify stress/recovery into underload, hormetic, or overstrain.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stress": {"type": "number"},
                "recovery": {"type": "number"},
            },
            "required": ["stress", "recovery"],
        },
    },
    {
        "name": "evaluate_burnout_homeostasis",
        "description": "Compute Aequilibrium burnout risk and mandatory rest advice.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "load": {"type": "number"},
                "sleep_hours": {"type": "number"},
                "debt": {"type": "number"},
            },
            "required": ["load", "sleep_hours", "debt"],
        },
    },
    {
        "name": "score_biorhythmic_commit_risk",
        "description": "Score circadian commit defect risk from chronotype, hour, and LOC delta.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "chronotype": {"type": "string"},
                "hour": {"type": "integer"},
                "loc_delta": {"type": "integer"},
            },
            "required": ["chronotype", "hour", "loc_delta"],
        },
    },
    {
        "name": "check_license_status",
        "description": "Inspect OSS MIT license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "match_chronotype_slot":
        res = match_chronotype_slot(
            str(arguments.get("chronotype", "third_bird")),
            int(arguments.get("hour", 9)),
            str(arguments.get("task_type", "deep_work")),
        )
        return _tool_text_response(res.to_dict())

    if name == "pack_ultradian_schedule":
        tasks = arguments.get("tasks")
        if not isinstance(tasks, list):
            return _tool_text_response({"error": "'tasks' array required"}, is_error=True)
        budget = int(arguments.get("atp_budget", 100))
        sched = pack_ultradian_schedule(tasks, atp_budget=budget)
        return _tool_text_response(sched.to_dict())

    if name == "calibrate_hormesis_zone":
        zone = calibrate_hormesis(float(arguments["stress"]), float(arguments["recovery"]))
        return _tool_text_response({"zone": zone})

    if name == "evaluate_burnout_homeostasis":
        risk = aequilibrium_burnout_risk(
            float(arguments["load"]),
            float(arguments["sleep_hours"]),
            float(arguments["debt"]),
        )
        return _tool_text_response({"burnout_risk": round(risk, 2), "rest_required": risk >= 70.0})

    if name == "score_biorhythmic_commit_risk":
        risk = biorhythmic_commit_risk(
            str(arguments["chronotype"]),
            int(arguments["hour"]),
            int(arguments["loc_delta"]),
        )
        return _tool_text_response({"commit_defect_risk": round(risk, 4)})

    if name == "check_license_status":
        return _tool_text_response(check_license_status().to_dict())

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
