"""Mutation tests verifying chronobiology and metabolic thresholds."""

from __future__ import annotations

from ultradian.engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    match_chronotype_slot,
)


def test_mutation_owl_vs_lark_inversion() -> None:
    owl_night = match_chronotype_slot("owl", 18, "deep_work")
    owl_early = match_chronotype_slot("owl", 6, "deep_work")
    assert owl_night.recommended is True
    assert owl_early.recommended is False


def test_mutation_hormesis_overstrain_vs_hormetic() -> None:
    assert calibrate_hormesis(65.0, 60.0) == "hormetic"
    assert calibrate_hormesis(90.0, 20.0) == "overstrain"


def test_mutation_sleep_deprivation_spikes_burnout_and_commit_risk() -> None:
    rested = aequilibrium_burnout_risk(50.0, 8.0, 10.0)
    deprived = aequilibrium_burnout_risk(50.0, 4.0, 10.0)
    assert deprived - rested >= 35.0
    assert biorhythmic_commit_risk("lark", 3, 400) > biorhythmic_commit_risk("lark", 9, 400)


def test_mutation_creative_task_moderate_energy() -> None:
    res = match_chronotype_slot("third_bird", 14, "creative")
    assert 0.0 <= res.alignment_score <= 1.0
