"""Unit tests for Chronos, Ultradian 90/20, Hormesis, Aequilibrium & Biorhythm."""

from __future__ import annotations

from ultradian.engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    chronotype_energy_score,
    match_chronotype_slot,
    pack_ultradian_schedule,
)


def test_chronotype_peak_matching() -> None:
    lark_am = match_chronotype_slot("lark", 9, "deep_work")
    lark_night = match_chronotype_slot("lark", 22, "deep_work")
    assert lark_am.energy_score > lark_night.energy_score
    assert lark_am.recommended is True
    assert lark_night.recommended is False


def test_ultradian_90_20_atp_packing() -> None:
    tasks = [
        {"id": "t1", "atp_cost": 30, "minutes": 45},
        {"id": "t2", "atp_cost": 40, "minutes": 50},
        {"id": "t3", "atp_cost": 20, "minutes": 40},
        {"id": "t4", "atp_cost": 30, "minutes": 30},
    ]
    sched = pack_ultradian_schedule(tasks, atp_budget=100)
    assert sched.atp_used == 90
    assert sched.atp_remaining == 10
    assert sched.packed_task_ids == ("t1", "t2", "t3")
    assert sched.deferred_task_ids == ("t4",)
    assert len(sched.blocks) == 2
    assert all(b.recovery_minutes == 20 for b in sched.blocks)


def test_hormesis_aequilibrium_and_biorhythm() -> None:
    assert calibrate_hormesis(60.0, 65.0) == "hormetic"
    assert calibrate_hormesis(20.0, 80.0) == "underload"
    assert calibrate_hormesis(90.0, 30.0) == "overstrain"
    assert aequilibrium_burnout_risk(90.0, 5.0, 60.0) > 60.0
    assert biorhythmic_commit_risk("lark", 2, 450) > biorhythmic_commit_risk("lark", 9, 50)
    assert 0.1 <= chronotype_energy_score("owl", 17) <= 1.0


def test_admin_task_fits_trough_hours() -> None:
    admin_night = match_chronotype_slot("lark", 22, "admin")
    assert admin_night.recommended is True
    assert admin_night.alignment_score >= 0.5
