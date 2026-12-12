"""Chronobiology & Ultradian Metabolic Scheduler with Rust parity."""

from __future__ import annotations

from .engine import (
    aequilibrium_burnout_risk,
    biorhythmic_commit_risk,
    calibrate_hormesis,
    chronotype_energy_score,
    match_chronotype_slot,
    pack_ultradian_schedule,
)
from .license_guard import LicenseStatus, check_license_status
from .models import Chronotype, ChronotypeMatch, TaskCategory, UltradianBlock, UltradianSchedule

__version__ = "0.1.2"

__all__ = [
    "Chronotype",
    "ChronotypeMatch",
    "LicenseStatus",
    "TaskCategory",
    "UltradianBlock",
    "UltradianSchedule",
    "__version__",
    "aequilibrium_burnout_risk",
    "biorhythmic_commit_risk",
    "calibrate_hormesis",
    "check_license_status",
    "chronotype_energy_score",
    "match_chronotype_slot",
    "pack_ultradian_schedule",
]
