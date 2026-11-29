# Miles Lyft budget results: Phase 2 hard cap (28 Nov 2026)

**Design doc:** `docs/technical/miles_dispatcher_lyft_budget_design.md` (21 rounds of independent review,
finalized 2026-11-27). **Proposal:** MP-1 (`docs/technical/decision_log_miles.md`). **Status:** personal,
additive work on `miles-dev`, not yet reviewed by the team or promoted to a `P-`/`D-` id.

**Command:** `cd src && ../.venv/bin/python -m sim.miles_lyft_budget run` → `outputs/sim/miles_lyft_budget_v1/`
(git-ignored); `../.venv/bin/python -m sim.miles_lyft_budget compare` → `comparison.md`, `pair_intervals.csv`,
`dominance.csv`.

**Runs:** 30 L5 nights (r00-r29), rule `R1(10)` with a hard per-night cap of 3 Lyft transfers
(`Engine._lyft_remaining`), against the team's existing Phase 1 baseline (`sim.batch`, D-57: R0, R1(10),
R1(15), R1u(10), R2(15), R3(2), same 30 nights, run this session since it had not been run locally). Baseline
code fingerprint `9bb74db9fe06` (pristine `engine.py`, before this session's Lyft-budget field was added); the
budgeted arm runs on the same `engine.py` with `Policy.lyft_budget` added, off by default, so the field's mere
existence does not change R0-R3's own behavior (design doc §2's fingerprinting note). All 180 baseline runs and
30 budgeted runs passed every run check.

**Scope:** only **Phase 2 (hard per-night cap)** is implemented and tested here. Phase 3 (flexible,
demand-aware pacing threshold), Phase 4 (per-night demand flex) and Phase 5 (month-spread allocation) are
fully specified in the design doc but not yet built. **This report is meant to grow**: each later phase's
result will be added below as its own dated section, run against the same Phase 1 baseline, the same way the
team's M5a→M5d results were recorded as separate milestones against one shared comparison.

**Budgeted variants tested so far:**

| Tag | Base rule | Cap (transfers/night) |
|---|---|---|
| `R1(10)+B3` | R1(10) | 3 |
| `R1(10)+B1` | R1(10) | 1 |
| `R1(10)+B5` | R1(10) | 5 |
| `R2(15)+B5` | R2(15) | 5 |

## Phase 2: hard per-night cap — result (28 Nov 2026, extended 2026-11-28)

| Rule | Lyft bookings/night | Not reached within 20 min (primary, %) | Not reached within 15 min (sensitivity, %) | P90 passenger wait (min) |
|---|---|---|---|---|
| R0 (no transfer) | 0.0 | 45.8 | 52.3 | 20.1 |
| R1(10), unbudgeted | 5.9 | 40.2 | 48.6 | 17.4 |
| R1(15) | 3.1 | 44.5 | 50.5 | 19.2 |
| R1u(10) | 0.2 | 45.4 | 52.4 | 19.6 |
| R2(15), unbudgeted | 9.3 | 23.6 | 26.5 | 13.2 |
| R3(2) | 10.5 | 22.7 | 25.0 | 12.7 |
| **R1(10), budget 1/night** | **0.9** | **44.6** | **51.7** | **19.4** |
| **R1(10), budget 3/night** | **2.7** | **42.4** | **50.1** | **18.8** |
| **R1(10), budget 5/night** | **4.6** | **41.1** | **49.5** | **18.2** |
| **R2(15), budget 5/night** | **4.8** | **32.1** | **38.0** | **15.8** |

**Each budgeted rule against the six fixed rules** (D-50 methodology, 95% paired percentile bootstrap over
the 30 nights, `src/sim/intervals.py`'s `verdict`/`dominance` generalized to this rule set; full tables in
`pair_intervals.csv`):

| Budgeted rule | vs. R0 | vs. R1(10) | vs. R1(15) | vs. R1u(10) | vs. R2(15) | vs. R3(2) |
|---|---|---|---|---|---|---|
| R1(10)+B1 | −1.2pp, non-inferior | +4.4pp, R1(10) better | +0.1pp, non-inferior | −0.7pp, non-inferior | +21.1pp, R2(15) better | +21.9pp, R3(2) better |
| R1(10)+B3 | −3.5pp, better | +2.1pp, R1(10) better | −2.1pp, better | −3.0pp, better | +18.8pp, R2(15) better | +19.6pp, R3(2) better |
| R1(10)+B5 | −4.8pp, better | +0.8pp, within margin | −3.5pp, better | −4.3pp, better | +17.5pp, R2(15) better | +18.3pp, R3(2) better |
| R2(15)+B5 | −13.7pp, better | −8.1pp, better | −12.4pp, better | −13.2pp, better | +8.6pp, R2(15) better | +9.4pp, R3(2) better |

(pp = percentage points on the primary measure, not reached within 20 min; negative = the budgeted rule does
better)

**Dominance (D-50 amendment 1), across all ten rules now tested, both primary definitions and both bookings
margins (1 and 2 per 100 requests):**
- **`R2(15)+B5` dominates `R1(10)` and `R1(10)+B5`** — better on the primary measure and P90 wait, and
  non-inferior on Lyft bookings, against both. This holds at every margin checked.
- No other dominance pairs found, either direction, among `R1(10)+B1`, `R1(10)+B3`, `R0`, `R1(15)`, `R1u(10)`,
  `R2(15)`, `R3(2)`.

### How to read it
- **The cap scales roughly as expected.** Tightening R1(10)'s cap from 5→3→1 per night brings realized Lyft
  bookings down from 4.6→2.7→0.9/night, with primary-measure cost rising smoothly (41.1%→42.4%→44.6% not
  reached within 20 min) — no cliff or non-monotonic surprise across the three cap values tested.
- **At cap 1, R1(10) is statistically indistinguishable from R0, R1(15) and R1u(10)** on the primary measure
  (all "non-inferior", none "better") — a cap this tight erases nearly all of R1(10)'s advantage over doing
  nothing.
- **The most useful finding this round: budgeting a more aggressive base rule beats budgeting a mild one.**
  `R2(15)+B5` (R2(15) capped at 5/night) uses less Lyft than unbudgeted R1(10) (4.8 vs. 5.9/night) while
  *dominating* it — strictly better on both primary measure and P90 wait, non-inferior on spend. The same
  holds against `R1(10)+B5`. Whatever Lyft budget is available, spending it through R2(15)'s predicted-ETA
  rule rather than R1(10)'s elapsed-wait rule gets more service for the same (or less) spend.
- **R2(15)+B5 still falls short of unbudgeted R2(15)/R3(2)** (+8.6pp, +9.4pp respectively) — capping R2(15) at
  5 does cost real quality relative to letting it run uncapped (9.3/night), just less than capping R1(10) does
  relative to its own uncapped version.

### What this does not show
- Whether a cap on `R3(2)` (not yet tested), or a different cap value on `R2(15)` (only 5 tested), extends
  this pattern further — only one budgeted `R2(15)` point was run.
- Phase 3's pacing mechanism, Phase 4's per-night demand flex, or Phase 5's month-level spread — none built
  yet (see Scope above).
- Anything at L6/full-evening scale. This is L5 (2 vans, 28 requests, 1 hour), the same pipeline-verification
  panel Phase 1's own baseline uses — not evidence about the real service, the same caveat `batch.py`'s own
  docstring and `src/sim/intervals.py` already carry for R0-R3.

## Status and next
Phase 2 (hard cap) is implemented (`src/sim/engine.py`: `Policy.lyft_budget`, `Engine._lyft_remaining`),
hand-checked on L4, and `tests/test_sim_engine.py` still passes 32/32 with the field added (off by default).
Four budgeted variants are now tested (`R1(10)` at caps 1/3/5, `R2(15)` at cap 5) against the full R0-R3
baseline. Not yet reviewed by the team, not promoted to a `P-`/`D-` id, not merged past `miles-dev`
(`src/sim/batch.py`/`m5.py`/`m6.py` and `outputs/sim/batch_L5_v1/` are untouched by this work).

**Pending phases, to be added here under their own dated heading once run:**
- Phase 3 — flexible, demand-aware pacing threshold (MP-1 §2-3).
- Phase 4 — per-night demand flex (MP-1 §4).
- Phase 5 — month-spread budget allocation across a 30-night month (MP-1 §5).
- Possible further Phase 2 sensitivity: a budgeted `R3(2)`, or other cap values on `R2(15)`, to see how far
  the "budget the aggressive rule" pattern above extends.
