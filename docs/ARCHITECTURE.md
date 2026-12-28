# ultradian — Architecture

## 1. Architectural Overview

`ultradian` (`v0.1.2`) is a zero-runtime-dependency, deterministic chronotype task matcher, 90/20 ATP ultradian block packer, Hormesis stress-recovery calibrator, burnout risk estimator, and circadian commit-defect risk scorer. Built on Python 3.11+ standard library alone (`dependencies = []`), it pairs a typed Python API (`src/ultradian/`), a 6-subcommand CLI (`ultradian`), and a stdio JSON-RPC 2.0 MCP server (`ultradian-mcp`) with an optional Pure Safe Rust core (`chronos_ultradian_core`).

## 2. Dual-Plane Pipeline Diagram

```text
+-----------------------------------------------------------------------------+
|                         CONTROL PLANE (Python 3.11+)                        |
|                                                                             |
|  Chronotype + Hour + Tasks (atp_cost, priority) + Stress/Sleep/LOC Delta    |
|                                     |                                       |
|                                     v                                       |
|  [engine.py]  -> [rust/ chronos_ultradian_core | exact Python fallback]     |
|                                     |                                       |
|         +-------------------+-------+-------+-------------------+           |
|         v                   v               v                   v           |
|  match_chronotype_   pack_ultradian_  calibrate_          aequilibrium_     |
|  slot()              schedule()       hormesis()          burnout_risk() &  |
|  (energy_score,      (90/20 ATP       (adaptive vs        biorhythmic_      |
|   recommended)        budget pack)     overload zone)     commit_risk()     |
|         |                   |               |                   |           |
|         +-------------------+-------+-------+-------------------+           |
|                                     v                                       |
|  [cli.py]  match-chronotype | pack-ultradian | hormesis | [mcp_server.py]   |
|            aequilibrium | biorhythm-risk | license         stdio JSON-RPC   |
+-----------------------------------------------------------------------------+
```

## 3. Source Module Map (`src/ultradian/`)

| Module | Primary Responsibility | Key Contracts / Guarantees |
| :--- | :--- | :--- |
| `engine.py` | `match_chronotype_slot`, `pack_ultradian_schedule`, `calibrate_hormesis`, `aequilibrium_burnout_risk`, `biorhythmic_commit_risk` | Pure deterministic math; zero side effects |
| `rust/` | Pure Safe Rust core (`chronos_ultradian_core`) | Exact parity fallback to pure Python |
| `cli.py` | CLI entrypoint (`ultradian`) | 6 subcommands (`match-chronotype`, `pack-ultradian`, `hormesis`, `aequilibrium`, `biorhythm-risk`, `license`) |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`ultradian-mcp`) | Bounded stdio framing; no stdout log leakage |

## 4. Core Capabilities

1. **Chronotype Task Matching (`match_chronotype_slot`)**: Computes `energy_score` and `recommended` fit for `(chronotype, hour, task_type)` such as `"lark"` at `hour=9` for `"deep_work"`.
2. **90/20 ATP Block Packing (`pack_ultradian_schedule`)**: Selects highest-priority tasks fitting within an `atp_budget` aligned to Nathaniel Kleitman's ~90-minute Basic Rest-Activity Cycle (BRAC).
3. **Hormesis Calibration (`calibrate_hormesis`)**: Classifies `(stress, recovery)` pairs into adaptive vs overload zones.
4. **Burnout Risk (`aequilibrium_burnout_risk`)**: Scores `[0.0, 100.0]` burnout risk from load, sleep hours, and recovery debt.
5. **Circadian Commit Defect Risk (`biorhythmic_commit_risk`)**: Scores `[0.0, 1.0]` defect risk from `(chronotype, hour, loc_delta)`.

## 5. Core Design Invariants

1. **Zero Runtime Dependencies**: `pyproject.toml` declares `dependencies = []` — runs on Python 3.11+ stdlib.
2. **1:1 Rust/Python Parity**: `chronos_ultradian_core` and pure Python return identical scores and packed task IDs.
3. **Strict Typing & Mutation Testing**: Configured with `mypy --strict` and `mutmut` targeting `src/ultradian`.
4. **Local-Only Privacy**: Personal sleep, stress, and commit-timing inputs never leave the local machine.

## 6. AIAG-VDA FMEA (Failure Mode and Effects Analysis)

| ID | Failure Mode | Potential Effect | S | O | D | RPN | Mitigation & Control |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| F1 | Rust core binary not built | Native acceleration skipped | 3 | 4 | 1 | 12 | Automatic exact-parity pure-Python fallback |
| F2 | Out-of-range hour or sleep input | Skewed energy/burnout score | 5 | 3 | 2 | 30 | Bounded validation inside `engine.py` |
| F3 | `atp_budget` smaller than all tasks | Empty `packed_task_ids` | 4 | 2 | 1 | 8 | Clean deterministic return without error |
| F4 | Clinical/medical misuse | Unsafe reliance on heuristic | 9 | 1 | 2 | 18 | Explicit non-goal under `When NOT to Use` |
| F5 | Mistaking `biorhythmic_commit_risk` for CI bug finder | Unreviewed late-night PR merged | 6 | 2 | 2 | 24 | Risk heuristic only; keep tests & review enabled |
| F6 | Invalid chronotype string | Unexpected fallback curve | 4 | 2 | 1 | 8 | Strict typed input validation |

## 7. CLI & MCP Integration Surface

- **CLI**: `ultradian match-chronotype`, `pack-ultradian`, `hormesis`, `aequilibrium`, `biorhythm-risk`, `license`.
- **MCP Server**: `ultradian-mcp` over stdio JSON-RPC 2.0 for scheduling and developer-wellbeing agents.

## 8. Verification & Quality Gates

- **Python Test Suite**: `pytest -q`
- **Rust Test Suite**: `cargo test --manifest-path rust/Cargo.toml -q`
- **Lint & Strict Typing**: `ruff check` and `mypy --strict`
- **Mutation Testing**: `mutmut` targeting `src/ultradian`
- **Runnable Example**: `python examples/quickstart.py`

## 9. Scope Boundaries

`ultradian` is **not** a medical diagnostic device, **not** a clinical sleep-disorder tracker, and **not** a team calendar sync service.

## 10. Operational Notes

- Build the optional Rust core with `cargo build --manifest-path rust/Cargo.toml --release`.
- Integrate `biorhythm-risk` as an advisory warning on late-night commits rather than a hard merge block.

## 11. Glossary

- **BRAC (Basic Rest-Activity Cycle)**: ~90-minute ultradian alertness/recovery cycle described by Nathaniel Kleitman.
- **Chronotype**: Individual circadian preference (`lark`, `intermediate`, `owl`).
- **Hormesis**: Adaptive response to moderate stress paired with adequate recovery.
- **Allostatic Load**: Cumulative physiological cost of chronic stress exceeding recovery.

## 12. Related Specifications

- Technical specification: `docs/spec.md`
- Competitive comparison: `docs/COMPETITIVE_RESEARCH.md`
- License: `MIT` (`LICENSE`)

*Verified for `ultradian` `v0.1.2` (`MIT`).*

## 13. Example Quickstart Summary

- `match_chronotype_slot("lark", hour=9, task_type="deep_work")` returns `slot.energy_score > 0.0`.
- `pack_ultradian_schedule(..., atp_budget=100)` packs priority tasks into the 90/20 ATP budget.
- `calibrate_hormesis(stress=55.0, recovery=50.0)` returns the adaptive vs overload zone name.
- `aequilibrium_burnout_risk(...)` returns `[0.0, 100.0]` and `biorhythmic_commit_risk(...)` returns `[0.0, 1.0]`.

*Run `python examples/quickstart.py` to verify locally.*
