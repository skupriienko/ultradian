"""Quickstart example for ultradian."""

from ultradian import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    match_chronotype_slot,
    pack_ultradian_schedule,
)


def main() -> None:
    slot = match_chronotype_slot("lark", hour=9, task_type="deep_work")
    assert slot.energy_score > 0.0  # noqa: S101

    sched = pack_ultradian_schedule(
        [
            {"id": "t1", "atp_cost": 40, "priority": 10},
            {"id": "t2", "atp_cost": 45, "priority": 8},
        ],
        atp_budget=100,
    )
    assert "t1" in sched.packed_task_ids  # noqa: S101

    zone = calibrate_hormesis(stress=55.0, recovery=50.0)
    assert isinstance(zone, str)  # noqa: S101

    burnout = aequilibrium_burnout_risk(load=60.0, sleep_hours=7.5, debt=15.0)
    commit_risk = biorhythmic_commit_risk("lark", hour=23, loc_delta=450)
    assert 0.0 <= burnout <= 100.0 and 0.0 <= commit_risk <= 1.0  # noqa: S101
    print("ultradian quickstart passed:", slot.recommended, zone)


if __name__ == "__main__":
    main()
