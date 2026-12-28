"""Data models for ultradian."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class Chronotype(StrEnum):
    """Supported circadian chronotypes."""

    LARK = "lark"
    OWL = "owl"
    THIRD_BIRD = "third_bird"


class TaskCategory(StrEnum):
    """Cognitive task categories."""

    DEEP_WORK = "deep_work"
    ANALYTICAL = "analytical"
    CREATIVE = "creative"
    ADMIN = "admin"


@dataclass(frozen=True, slots=True)
class ChronotypeMatch:
    """Chronotype peak/trough task alignment result."""

    chronotype: Chronotype
    hour: int
    task_type: TaskCategory
    energy_score: float
    alignment_score: float
    recommended: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize chronotype match to dictionary."""
        return {
            "chronotype": self.chronotype.value,
            "hour": self.hour,
            "task_type": self.task_type.value,
            "energy_score": round(self.energy_score, 4),
            "alignment_score": round(self.alignment_score, 4),
            "recommended": self.recommended,
        }


@dataclass(frozen=True, slots=True)
class UltradianBlock:
    """Single 90-minute focus + 20-minute recovery ultradian block."""

    block_index: int
    focus_minutes: int
    recovery_minutes: int
    atp_used: int
    task_ids: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize ultradian block to dictionary."""
        return {
            "block_index": self.block_index,
            "focus_minutes": self.focus_minutes,
            "recovery_minutes": self.recovery_minutes,
            "atp_used": self.atp_used,
            "task_ids": list(self.task_ids),
        }


@dataclass(frozen=True, slots=True)
class UltradianSchedule:
    """Packed 90/20 ultradian schedule within cognitive ATP budget."""

    atp_budget: int
    atp_used: int
    atp_remaining: int
    packed_task_ids: tuple[str, ...]
    deferred_task_ids: tuple[str, ...]
    blocks: tuple[UltradianBlock, ...] = field(default_factory=tuple)
    receipt_sha256: str = ""

    def to_dict(self) -> dict[str, Any]:
        """Serialize schedule to dictionary."""
        return {
            "atp_budget": self.atp_budget,
            "atp_used": self.atp_used,
            "atp_remaining": self.atp_remaining,
            "packed_task_ids": list(self.packed_task_ids),
            "deferred_task_ids": list(self.deferred_task_ids),
            "blocks": [b.to_dict() for b in self.blocks],
            "receipt_sha256": self.receipt_sha256,
        }
