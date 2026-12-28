"""Property-based invariant tests for ATP budgets, energy bounds, and determinism."""

from __future__ import annotations

import random

from ultradian.engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    chronotype_energy_score,
    pack_ultradian_schedule,
)


def test_property_energy_and_risk_bounds() -> None:
    rng = random.Random(208)
    for _ in range(40):
        ct = rng.choice(["lark", "owl", "third_bird"])
        hr = rng.randint(0, 23)
        e = chronotype_energy_score(ct, hr)
        assert 0.1 <= e <= 1.0
        r = biorhythmic_commit_risk(ct, hr, rng.randint(0, 1000))
        assert 0.0 <= r <= 1.0
        b = aequilibrium_burnout_risk(
            rng.uniform(0.0, 120.0), rng.uniform(3.0, 10.0), rng.uniform(0.0, 100.0)
        )
        assert 0.0 <= b <= 100.0


def test_property_atp_budget_never_exceeded() -> None:
    rng = random.Random(9020)
    for _ in range(25):
        tasks = [
            {"id": f"t{i}", "atp_cost": rng.randint(5, 60), "minutes": rng.randint(15, 60)}
            for i in range(8)
        ]
        budget = rng.randint(30, 150)
        sched = pack_ultradian_schedule(tasks, atp_budget=budget)
        assert sched.atp_used <= budget
        assert sched.atp_used + sched.atp_remaining == budget
        assert all(b.focus_minutes <= 90 for b in sched.blocks)


def test_property_schedule_receipt_determinism() -> None:
    tasks = [{"id": "a", "atp_cost": 40, "minutes": 45}, {"id": "b", "atp_cost": 30, "minutes": 30}]
    s1 = pack_ultradian_schedule(tasks, atp_budget=100)
    s2 = pack_ultradian_schedule(tasks, atp_budget=100)
    assert s1.receipt_sha256 == s2.receipt_sha256
