"""Deterministic chronobiology, ultradian ATP packing, hormesis & biorhythm engine."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from .models import (
    Chronotype,
    ChronotypeMatch,
    TaskCategory,
    UltradianBlock,
    UltradianSchedule,
)

RULE_ENGINE_VERSION = "1.0.0"
ULTRADIAN_FOCUS_MIN = 90
ULTRADIAN_RECOVERY_MIN = 20


def _sha256_canonical(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def chronotype_energy_score(chronotype: Chronotype | str, hour: int) -> float:
    """Return normalized cognitive energy (0.1..1.0) matching Rust core."""
    ct = chronotype.value if isinstance(chronotype, Chronotype) else chronotype.strip().lower()
    h = float(hour % 24)
    if ct == "lark":
        peak = 9.5
    elif ct == "owl":
        peak = 17.5
    else:
        peak = 11.5
    diff = abs(h - peak)
    wrapped = min(diff, 24.0 - diff)
    raw = 1.0 - (wrapped / 12.0)
    return max(0.1, min(1.0, raw))


def match_chronotype_slot(
    chronotype: Chronotype | str,
    hour: int,
    task_type: TaskCategory | str,
) -> ChronotypeMatch:
    """Match chronotype peak/trough to task category at hour 0..23."""
    ct_enum = Chronotype(chronotype) if isinstance(chronotype, str) else chronotype
    task_enum = TaskCategory(task_type) if isinstance(task_type, str) else task_type
    energy = chronotype_energy_score(ct_enum, hour)
    if task_enum in {TaskCategory.DEEP_WORK, TaskCategory.ANALYTICAL}:
        alignment = energy
        recommended = alignment >= 0.65
    elif task_enum == TaskCategory.CREATIVE:
        # Creative insight often benefits from moderate/rebound energy
        alignment = 1.0 - abs(energy - 0.65)
        recommended = alignment >= 0.60
    else:
        # Admin tasks fit trough hours well
        alignment = 1.0 - (energy * 0.5)
        recommended = True
    return ChronotypeMatch(
        chronotype=ct_enum,
        hour=hour % 24,
        task_type=task_enum,
        energy_score=energy,
        alignment_score=max(0.0, min(1.0, alignment)),
        recommended=recommended,
    )


def pack_ultradian_schedule(
    tasks: list[dict[str, Any]],
    atp_budget: int = 100,
) -> UltradianSchedule:
    """Pack tasks into 90/20 ultradian blocks within a cognitive ATP budget."""
    budget = max(0, atp_budget)
    used_total = 0
    packed_ids: list[str] = []
    deferred_ids: list[str] = []
    blocks: list[UltradianBlock] = []

    cur_block_tasks: list[str] = []
    cur_block_mins = 0
    cur_block_atp = 0

    for idx, task in enumerate(tasks, start=1):
        if not isinstance(task, dict):
            continue
        tid = str(task.get("id", f"task-{idx}"))
        atp_cost = max(0, int(task.get("atp_cost", 20)))
        dur_mins = max(5, int(task.get("minutes", 30)))

        if used_total + atp_cost > budget:
            deferred_ids.append(tid)
            continue

        if cur_block_tasks and (cur_block_mins + dur_mins > ULTRADIAN_FOCUS_MIN):
            blocks.append(
                UltradianBlock(
                    block_index=len(blocks) + 1,
                    focus_minutes=cur_block_mins,
                    recovery_minutes=ULTRADIAN_RECOVERY_MIN,
                    atp_used=cur_block_atp,
                    task_ids=tuple(cur_block_tasks),
                )
            )
            cur_block_tasks = []
            cur_block_mins = 0
            cur_block_atp = 0

        used_total += atp_cost
        packed_ids.append(tid)
        cur_block_tasks.append(tid)
        cur_block_mins += dur_mins
        cur_block_atp += atp_cost

    if cur_block_tasks:
        blocks.append(
            UltradianBlock(
                block_index=len(blocks) + 1,
                focus_minutes=cur_block_mins,
                recovery_minutes=ULTRADIAN_RECOVERY_MIN,
                atp_used=cur_block_atp,
                task_ids=tuple(cur_block_tasks),
            )
        )

    receipt = _sha256_canonical(
        {
            "engine_version": RULE_ENGINE_VERSION,
            "atp_budget": budget,
            "atp_used": used_total,
            "packed_task_ids": packed_ids,
            "deferred_task_ids": deferred_ids,
        }
    )
    return UltradianSchedule(
        atp_budget=budget,
        atp_used=used_total,
        atp_remaining=budget - used_total,
        packed_task_ids=tuple(packed_ids),
        deferred_task_ids=tuple(deferred_ids),
        blocks=tuple(blocks),
        receipt_sha256=receipt,
    )


def calibrate_hormesis(stress: float, recovery: float) -> str:
    """Calibrate Hormesis stress-recovery zone matching Rust core."""
    if stress < 30.0:
        return "underload"
    if stress <= 75.0 and recovery >= stress * 0.8:
        return "hormetic"
    if stress > 85.0 or recovery < stress * 0.5:
        return "overstrain"
    return "adaptation_borderline"


def aequilibrium_burnout_risk(load: float, sleep_hours: float, debt: float) -> float:
    """Compute Aequilibrium burnout risk score (0.0..100.0) matching Rust core."""
    sleep_deficit = max(0.0, 8.0 - sleep_hours) * 10.0
    raw = (load * 0.45) + (debt * 0.35) + sleep_deficit
    return max(0.0, min(100.0, raw))


def biorhythmic_commit_risk(chronotype: Chronotype | str, hour: int, loc_delta: int) -> float:
    """Score circadian commit defect risk (0.0..1.0) matching Rust core."""
    energy = chronotype_energy_score(chronotype, hour)
    fatigue = 1.0 - energy
    size_factor = min(1.0, max(0, loc_delta) / 500.0)
    return max(0.0, min(1.0, 0.65 * fatigue + 0.35 * size_factor))
