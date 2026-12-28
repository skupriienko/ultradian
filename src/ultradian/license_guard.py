"""Open-source MIT license status helper for ultradian."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class LicenseStatus:
    """License evaluation result."""

    licensed: bool
    tier: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize license status to dictionary."""
        return {
            "licensed": self.licensed,
            "tier": self.tier,
            "reason": self.reason,
        }


def check_license_status() -> LicenseStatus:
    """Return OSS MIT license status."""
    return LicenseStatus(
        licensed=True,
        tier="oss-mit",
        reason="Open-source software licensed under the MIT License",
    )
