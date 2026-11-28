# M9 run record (started 26 Nov 2026)

**Status:** a running log of compute, crashes and check failures for M9. It contains no outcomes. The design is in `m9_plan_2026-11.md` (FROZEN 26 Nov, sha `0ca50c1a6a65…`); nothing here changes it.

## Before the runs
- `src/sim/m9.py` and `tests/test_m9.py` (11 tests) written 26 Nov. Full suite: 322 passed. Code fingerprint unchanged (`1f318cef8ad4`).
- One fix before freezing: the sweep thresholds were first registered in `lyft.RULES` at import, which added an R2(10) case to the engine test grid (`test_sim_engine.py`, no answer key, 1 failure). They are now registered only while a part S run executes and removed afterwards; both suites pass.
- Engine wrapper (part G): `test_wrapper_leaves_plain_g_unchanged` shows G with R0 and with R1(10) gives byte-identical event logs with and without the wrapper; `test_frozen_engine_still_refuses_g_with_r2` shows the frozen engine is unchanged.

## Grid (plan §5)
- **Launched:** 26 Nov 23:46 ET, 8 workers, `caffeinate -ims`, on mains power.
- **Runs:** 540 (G 300, J 120, S 120). **Log:** `outputs/sim/m9/m9.log`. **Cutoff:** 29 Nov 12:00 ET.

| When (ET) | Runs finished | Notes |
|---|---|---|
| 26 Nov 23:46 | 0 / 540 | Launched; G runs take under 1 s each |
| 26 Nov 23:48 | 300 / 540 | Part G complete: 300/300 ok, no crash. Parts J and S (C) running |
| 27 Nov 01:41 | 420 / 540 | Part J complete: 118 ok, 2 failed checks, no crash |
| 27 Nov 03:25 | 540 / 540 | Part S complete: 117 ok, 3 failed checks, no crash. Grid complete, well before the cutoff |

## Crashes and failed checks
- No crash in any part.
- Part G: none.
- Five runs failed one check, all the guardrail-attribution check (a van ride over the guardrail the run check could not attribute). Each was diagnosed with `sim.m7_explain` (M7 plan §3c); output in `outputs/sim/m9/explain_failures.txt`, explained list in `outputs/sim/m9/explained.json`.

| Part | Rule | Night | Verdict |
|---|---|---|---|
| J | R1(15) | r29 | explained (unavoidable excess after a van no-show, 5 aboard) |
| J | R2(15) | r22 | explained (2 aboard) |
| S | R2(20) | r02 | explained (both excesses, 3 and 4 aboard) |
| S | R2(20) | r18 | **not explained**: excess 289 s against an unavoidable minimum of 258 s (2 aboard) |
| S | R3(5) | r00 | explained (2 aboard) |

- Under plan §5, night r18 is dropped from part S (29 nights used). Parts G and J keep all 30 nights. The strict versions (every night with any failed check out, including reused M7/M8 runs) use G 27, J 28, S 26 nights.
- The unexplained case is 31 s beyond the unavoidable minimum on one ride. It was not investigated further; it is the first unexplained case since the M7 §3c rule was written, and is noted for the report's limitations.

## Analysis-code fix after the freeze (before any part J or S result was read)
- The first `compare` (run after part G finished, to read part G) stopped with a KeyError in part S: `used_nights` built the set of runs a night needs from the rows present, so part S, with only its reused M7 rows, looked complete. It now takes that set from the plan (`sources()`), which is what plan §5 says. A new test (`test_need_comes_from_the_plan`) covers it; 12 tests pass. Part G's needed set was already complete, so its numbers do not depend on the fix.
