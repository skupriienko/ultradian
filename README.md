# ultradian

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/ultradian/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/ultradian/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) ![Rust Core](https://img.shields.io/badge/rust-pure%20safe%20core-orange.svg)

`ultradian` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
Scheduling deep engineering work during circadian troughs and ignoring ultradian recovery drives burnout and late-night defect spikes. `ultradian` pairs chronotype task matching, 90/20 ATP block packing, Hormesis stress calibration, and circadian commit defect risk scoring with a Pure Safe Rust core.

```
Chronotype + Hour -> [Energy Match] -> [90/20 ATP Packer] -> [Hormesis / Burnout / Risk]
```

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

Optional Pure Safe Rust core build (falls back to exact-parity pure Python automatically):

```bash
cargo build --manifest-path rust/Cargo.toml --release
```

## Quickstart

Run `ultradian` locally using the Python API, CLI, or stdio MCP server below.

### Python API (`examples/quickstart.py`)

```python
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
    assert slot.energy_score > 0.0

    sched = pack_ultradian_schedule(
        [
            {"id": "t1", "atp_cost": 40, "priority": 10},
            {"id": "t2", "atp_cost": 45, "priority": 8},
        ],
        atp_budget=100,
    )
    assert "t1" in sched.packed_task_ids

    zone = calibrate_hormesis(stress=55.0, recovery=50.0)
    assert isinstance(zone, str)

    burnout = aequilibrium_burnout_risk(load=60.0, sleep_hours=7.5, debt=15.0)
    commit_risk = biorhythmic_commit_risk("lark", hour=23, loc_delta=450)
    assert 0.0 <= burnout <= 100.0 and 0.0 <= commit_risk <= 1.0
    print("ultradian quickstart passed:", slot.recommended, zone)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
ultradian --help
```

Available subcommands: `match-chronotype`, `pack-ultradian`, `hormesis`, `aequilibrium`, `biorhythm-risk`, `license`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "ultradian": {
      "command": "ultradian-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `match_chronotype_slot`, `pack_ultradian_schedule`, `calibrate_hormesis`, `aequilibrium_burnout_risk`, `biorhythmic_commit_risk`.
- `rust/` — Pure Safe Rust core (`chronos_ultradian_core`) with exact Python fallback parity.

### Verification

```bash
pytest -q
cargo test --manifest-path rust/Cargo.toml -q
```

## Competitive Comparison Matrix

| Capability | `ultradian` | Rise Science | Reclaim.ai | Motion | Google Calendar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Chronotype task matching | Deterministic | Energy curve | Smart Habits | AI auto-plan | None |
| 90/20 ATP block packing | Built-in (`engine.py`) | Sleep-only | Flexible blocks | Task blocks | Manual |
| Hormesis & burnout risk | Built-in | Sleep debt | None | None | None |
| Commit defect risk scoring | Built-in | None | None | None | None |
| Pure Safe Rust + MCP stdio | Yes (`chronos_ultradian_core`) | Mobile app | Cloud platform | Cloud platform | Cloud SaaS |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## When NOT to Use

Do not use `ultradian` as a medical diagnostic device or clinical sleep-disorder tracker.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
