# ultradian — Competitive Research

## Executive Summary

Chronobiology-aware scheduling and focus tools fall into **wearable energy trackers** (**Rise Science**), **AI calendar-defense platforms** (**Reclaim.ai**, **Motion**), and **traditional calendars** (**Google Calendar**).

None of those commercial cloud apps expose a **zero-dependency, deterministic Python library, CLI, and stdio MCP server** uniting **chronotype task matching**, **90/20 ATP block packing**, **Hormesis stress-recovery calibration**, **burnout risk scoring**, and **circadian commit defect risk**. `ultradian` (`v0.1.2`) fills that developer-local, Pure Safe Rust niche.

## Key Research Findings

1. **Late-Night Commits Carry Higher Defect Rates**: In their seminal MSR/*Empirical Software Engineering* study (*"Do Time of Day and Developer Experience Affect Commit Bugginess?"*), Eyolfson, Tan, and Lam mined hundreds of thousands of commits from the Linux Kernel and PostgreSQL, finding commits between **midnight and 4:00 AM** were significantly buggier than those between **7:00 AM and noon** (https://dl.acm.org/doi/10.1145/1985441.1985469).
2. **IDE Telemetry Confirms Fatigue Degrades Efficiency**: Rodriguez, Tanaka, and Kamei (MSR 2018) showed via IDE telemetry that extended, irregular, late-night work sessions increase build failures and logic errors (https://dl.acm.org/doi/10.1145/3196398.3196452).
3. **Flexible Asynchronous Hours Still Respect Biology**: Spinellis (*Empirical Software Engineering*, 2026) analyzed a decade of GitHub commit timestamps (2015–2024), documenting rising off-hours commits while noting human circadian constraints persist (https://www.spinellis.gr/).
4. **Kleitman's BRAC Explains the 90/20 Ultradian Cycle**: Nathaniel Kleitman's Basic Rest-Activity Cycle underpins the ~90-minute focus sprint followed by 15–20 minutes of recovery rather than brute-forcing through fatigue troughs.
5. **Commercial Tools Split Energy Tracking from Calendar Packing**: **Rise Science** tracks sleep debt and circadian energy curves via wearables, while **Reclaim.ai** and **Motion** dynamically defend calendar blocks around meetings without modeling Hormesis or commit defect risk (https://www.risescience.com/, https://reclaim.ai/, https://www.usemotion.com/).
6. **Zero-Egress Privacy Matters for Developer Telemetry**: Sleep hours, stress inputs, and commit schedules are personal; `ultradian` runs completely offline with zero cloud telemetry.

## Competitor Profiles

### 1. Rise Science
- **Category**: Commercial sleep-debt & circadian energy tracking app (https://www.risescience.com/).
- **Strengths**: Wearable integration (Apple Watch, Oura) predicting daily energy peaks and dips down to the hour.
- **Limitations**: Closed mobile consumer app; no 90/20 ATP task packer, no commit defect risk scoring, and no CLI/MCP server.

### 2. Reclaim.ai
- **Category**: Commercial smart calendar automation tool (https://reclaim.ai/).
- **Strengths**: Automatically defends "Smart Habits" and deep-work blocks on Google Calendar and Outlook when meetings shift.
- **Limitations**: Cloud calendar SaaS; no Hormesis calibration, burnout risk model, or offline Pure Safe Rust library.

### 3. Motion (`UseMotion`)
- **Category**: Commercial AI-driven calendar & project scheduler (https://www.usemotion.com/).
- **Strengths**: Automatically schedules tasks and deadlines onto your calendar in real time around incoming meetings.
- **Limitations**: Paid cloud platform focused on team scheduling rather than deterministic chronotype math or commit-risk diagnostics.

### 4. Google Calendar
- **Category**: Ubiquitous team calendar platform (https://calendar.google.com/).
- **Strengths**: Universal invites, conferencing links, cross-device sync, and ecosystem integrations.
- **Limitations**: No chronotype energy curves, ATP packing, Hormesis calibration, or commit defect risk scoring.

### 5. Oura / Apple Watch Sleep Tracking
- **Category**: Consumer biometric wearables.
- **Strengths**: Continuous physiological measurements (HRV, sleep stages, skin temperature) that outperform self-reported inputs.
- **Limitations**: Hardware ecosystems rather than deterministic engineering scheduling libraries or MCP tools.

## Multi-Dimensional Comparison Matrix

| Dimension | `ultradian` | Rise Science | Reclaim.ai | Motion | Google Calendar | Wearables (Oura) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Job** | Chronotype, ATP & commit risk | Sleep debt & energy | Calendar defense | AI task scheduler | Team calendar | Biometric tracking |
| **Chronotype Task Matching** | Built-in (`engine.py`) | Energy curve | Smart Habits | Time windows | Manual | Sleep focus |
| **90/20 ATP Block Packing** | Built-in | No | Flexible blocks | Task blocks | Manual | No |
| **Hormesis & Burnout Risk** | Built-in | Sleep debt | No | No | No | Readiness score |
| **Commit Defect Risk Score** | Built-in | No | No | No | No | No |
| **Biometric Sensor Input** | No (numeric inputs) | Via wearables | No | No | No | Native sensors |
| **Shared Team Calendar Sync** | No | No | Yes | Yes | Yes | No |
| **Pure Safe Rust Core** | Yes (`chronos_ultradian_core`) | No | No | No | No | No |
| **Stdio MCP Server** | Built-in (`ultradian-mcp`) | None | None | None | None | None |
| **Offline / Zero Egress** | Yes (100% local) | No (cloud) | No (cloud) | No (cloud) | No (cloud) | Sync-based |
| **License / Cost** | MIT (free) | Subscription | Freemium / Paid | Subscription | Freemium | Hardware + sub |

## Architectural Differentiators

- **Software-Engineering Specific**: Pairs chronotype scheduling directly with `biorhythmic_commit_risk(chronotype, hour, loc_delta)`.
- **Zero-Dependency Local Execution**: Runs completely offline on Python 3.11+ stdlib or the optional Pure Safe Rust core.
- **Agent-Ready Stdio MCP**: Exposes `ultradian-mcp` so coding and planning agents can respect human energy budgets.

## When Competitors Are Strictly Superior

- Choose **Rise Science** or **Oura / Apple Watch** when you want **continuous biometric sleep-debt and HRV tracking** from hardware wearables.
- Choose **Reclaim.ai** when you want **automatic Google/Outlook calendar defense** around shifting team meetings.
- Choose **Motion** when you want **AI-managed project deadlines and auto-scheduled team calendars**.
- Choose **Google Calendar** for **shared invites, video links, and cross-device synchronization**.

## Evaluation Methodology

Each tool was evaluated on documented upstream capabilities: chronotype matching, 90/20 block packing, Hormesis/burnout modeling, commit defect risk, calendar sync, biometric sensing, and runtime footprint. No synthetic latency benchmarks against external platforms are claimed.

## Deep-Dive Trade-Offs: Deterministic Heuristics vs. Wearables

1. **Privacy & Simplicity vs. Physiological Sensing**: `ultradian` accepts simple numeric inputs (`sleep_hours`, `stress`, `recovery`) with zero cloud data; wearables measure real biometrics at the cost of hardware and cloud sync.
2. **Advisory Risk Signals vs. Hard Blocks**: Use `biorhythmic_commit_risk` to prompt extra review on late-night large diffs rather than forbidding emergency hotfixes.

## Maintenance & Update Cadence

- **Quarterly**: Re-verify upstream links and features for Rise Science, Reclaim.ai, Motion, and Google Calendar.
- **Per Release**: Re-run `pytest -q --repos ultradian` alongside `pytest -q`.

## Frequently Asked Questions (FAQ)

**Q: Is `ultradian` a medical diagnostic device?**
No. It provides deterministic engineering scheduling heuristics, not clinical sleep-disorder diagnosis.

**Q: Can `ultradian` sync with Google Calendar?**
No. It is a stateless Python library, CLI, and MCP server with no OAuth or calendar sync.

## Summary Recommendation

- **Local Chronotype, ATP & Commit-Risk Scoring**: Adopt `ultradian` (`pip install -e .`).
- **Biometrics & Calendar Automation**: Pair with **Rise Science / Oura** and **Reclaim.ai / Motion**.

## Glossary

- **BRAC**: Basic Rest-Activity Cycle (~90-minute ultradian rhythm).
- **Hormesis**: Adaptive stress zone where moderate load plus recovery builds resilience.
- **Chronotype**: Biological preference for morning (`lark`), intermediate, or evening (`owl`) peak alertness.

## Sources & References

1. Eyolfson, Tan & Lam — *Do Time of Day and Developer Experience Affect Commit Bugginess?* (MSR): https://dl.acm.org/doi/10.1145/1985441.1985469
2. Rodriguez, Tanaka & Kamei — *Developer's Working Habits and Efficiency* (MSR 2018): https://dl.acm.org/doi/10.1145/3196398.3196452
3. Rise Science: https://www.risescience.com/
4. Reclaim.ai: https://reclaim.ai/
5. Motion (`UseMotion`): https://www.usemotion.com/
6. Google Calendar: https://calendar.google.com/
7. Model Context Protocol (MCP) Specification: https://modelcontextprotocol.io/specification/

*Maintained in `skupriienko/ultradian` under MIT.*

## Additional Research Context

- **Kleitman (1963)**: Established the Basic Rest-Activity Cycle (BRAC) linking ~90-minute nocturnal sleep cycles to daytime alertness oscillations.
- **Chronotype Alignment**: Matching demanding analytical work to biological peaks reduces cortisol-driven compensation during circadian troughs.
- **Async Engineering**: Remote teams adopting flexible hours benefit from explicit commit-risk heuristics rather than invisible late-night crunch.

## Summary Verdict

- **Personal Biometrics**: Use **Rise Science** or hardware wearables.
- **Automated Calendar Defense**: Use **Reclaim.ai** or **Motion**.
- **Developer-Local Deterministic Scheduling & Commit Risk**: Use **`ultradian`**.

*Last verified against upstream documentation in 2026.*
