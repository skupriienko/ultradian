# ultradian Technical Specification

**Package:** `ultradian` (`ultradian`) · **Version:** `0.1.1`

## Problem Statement

Ignoring circadian troughs and ultradian recovery cycles leads to burnout and elevated late-night commit defect rates.

## Architecture & Modules

- `engine.py` — `match_chronotype_slot`, `pack_ultradian_schedule`, `calibrate_hormesis`, `aequilibrium_burnout_risk`, `biorhythmic_commit_risk`.
- `rust/` — Pure Safe Rust core (`chronos_ultradian_core`) with exact Python fallback parity.

## Invariants & Verification

- Packed ATP usage never exceeds `atp_budget`.
- Burnout risk is bounded in `[0.0, 100.0]`; commit risk in `[0.0, 1.0]`.
