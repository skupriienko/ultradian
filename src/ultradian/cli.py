"""CLI entrypoint for ultradian."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from .engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    match_chronotype_slot,
    pack_ultradian_schedule,
)
from .license_guard import check_license_status


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ultradian",
        description="Chronobiology & Ultradian Metabolic Scheduler",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_mc = sub.add_parser("match-chronotype", help="Match chronotype and hour to task type")
    p_mc.add_argument("--chronotype", choices=["lark", "owl", "third_bird"], required=True)
    p_mc.add_argument("--hour", type=int, required=True)
    p_mc.add_argument(
        "--task", choices=["deep_work", "analytical", "creative", "admin"], required=True
    )

    p_pk = sub.add_parser("pack-ultradian", help="Pack tasks into 90/20 ultradian blocks")
    p_pk.add_argument("tasks_json", type=Path)
    p_pk.add_argument("--atp-budget", type=int, default=100)

    p_hm = sub.add_parser("hormesis", help="Calibrate Hormesis stress-recovery zone")
    p_hm.add_argument("--stress", type=float, required=True)
    p_hm.add_argument("--recovery", type=float, required=True)

    p_ae = sub.add_parser("aequilibrium", help="Compute Aequilibrium burnout risk")
    p_ae.add_argument("--load", type=float, required=True)
    p_ae.add_argument("--sleep-hours", type=float, required=True)
    p_ae.add_argument("--debt", type=float, required=True)

    p_br = sub.add_parser("biorhythm-risk", help="Score circadian commit defect risk")
    p_br.add_argument("--chronotype", choices=["lark", "owl", "third_bird"], required=True)
    p_br.add_argument("--hour", type=int, required=True)
    p_br.add_argument("--loc", type=int, required=True)

    sub.add_parser("license", help="Check OSS MIT license status")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run CLI and return POSIX exit code."""
    parser = _build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "match-chronotype":
        res = match_chronotype_slot(args.chronotype, args.hour, args.task)
        print(json.dumps(res.to_dict(), indent=2))
        return 0

    if args.command == "pack-ultradian":
        path: Path = args.tasks_json
        if not path.is_file():
            print(json.dumps({"error": f"File not found: {path}"}), file=sys.stderr)
            return 2
        tasks = json.loads(path.read_text(encoding="utf-8"))
        sched = pack_ultradian_schedule(tasks, atp_budget=args.atp_budget)
        print(json.dumps(sched.to_dict(), indent=2))
        return 0

    if args.command == "hormesis":
        zone = calibrate_hormesis(args.stress, args.recovery)
        print(json.dumps({"zone": zone, "stress": args.stress, "recovery": args.recovery}))
        return 0

    if args.command == "aequilibrium":
        risk = aequilibrium_burnout_risk(args.load, args.sleep_hours, args.debt)
        print(json.dumps({"burnout_risk": round(risk, 2), "rest_required": risk >= 70.0}))
        return 0

    if args.command == "biorhythm-risk":
        risk = biorhythmic_commit_risk(args.chronotype, args.hour, args.loc)
        print(json.dumps({"commit_defect_risk": round(risk, 4)}))
        return 0

    if args.command == "license":
        print(json.dumps(check_license_status().to_dict(), indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
