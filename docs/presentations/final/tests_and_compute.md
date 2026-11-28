# Our tests, one by one, and what the compute cost (27 Nov 2026)

**Purpose:** a single source for the final deck, report and speaking script. It explains each test as a sequence: what we assumed first, what the test showed, what we varied next and what that showed. It also covers the compute story: what was painful, why some runs failed a check, and the likely reasons.
**Sources:** the research notes named in each row (`docs/technical/research_notes/`), the run records, `compute_constraints_2026-11-18.md`, and the run logs under `outputs/sim/`. CPU-hours are sums of per-run wall time.
**Status:** D-51 (confirmation) and D-63 to D-67 were approved by the team on 27 Nov 2026.

Measure throughout: share of ride requests **not reached within 20 min** (lower is better), in percentage points (pp). Intervals are 95% paired bootstraps over nights.

## 1. The chain of tests

Every test was frozen (question, nights, measure, pass mark) before its runs. Each test's result set up the next.

| Test | Question | What we assumed / held fixed | What we varied | What it showed | Kind | Sources |
|---|---|---|---|---|---|---|
| **M5a** (10 Nov) | Can the laptop afford our exact optimizer C at all? | First hour, 5 vans, synthetic nights from April totals | Load: base vs busy | Base: 3.6 min a night. Busy: about 35× slower (2.2 h median). Compute measured before any rider outcome was looked at | Compute probe | `m5a_compute_2026-11-10.md` |
| **M5b** (11–15 Nov) | Does re-planning (C, a MILP) beat a simple greedy dispatcher G? | Same nights for both, first hour, no Lyft, ±2 pp margin fixed in advance | Fleet (5 / 6 vans), load (base / busy), re-plan timer | C reaches more riders in every condition: −6.35 [−8.65, −4.17] at 5 vans base (the one preregistered test), −4.17 at 6 vans, −12.47 at busy | **Confirmatory** (primary row) | Figure A; `m5_preregistration_2026-11.md`; `m5b_run_record_2026-11.md` |
| **M5c** (17 Nov) | Can we make C fast enough for busy nights by fixing the drop-off order (C-F)? | Same as M5b; pass mark: median ≤ 15 min a night and no worse than C | Drop-off order: free vs fixed | **Failed its pre-set bar**: median 15.2 min, and about 2 pp more riders missed. Free reordering is worth 1–2 pp of riders | Confirmatory (failed) | `m5c_results_2026-11-17.md` |
| **M5d** (18–21 Nov) | Fix the order only in vans with 6+ parties (C-S6)? | Fresh nights r30–r59 (not the ones the threshold was chosen on) | Drop-off order only in full vans | No worse than C (+0.12 [−0.68, +0.92]); worst busy night cut 3× (6.4 h → 2.1 h); still too slow (median 38 min) | Confirmatory | `m5d_results_2026-11-21.md` |
| **Scope decision** D-51 | Where can we afford C? | — | — | Base pattern at 5 and 6 vans; busy full evenings reported as a compute limit | Decision | `compute_constraints_2026-11-18.md` |
| **M6** (21 Nov) | Can C run whole evenings (168 requests), not just the first hour? | Base pattern, 5 vans, 5 nights | First hour → full evening | Yes: median 8.5 min, max 17.9 min per evening; every re-plan proven optimal (1,591 of 1,591) | Compute sizing | `m6_results_2026-11-24.md` |
| **M7** (24 Nov) | With C fixed, which Lyft rule reaches the most riders? | C held fixed; full evenings; rider patience median 18 min, Lyft arrival median 8 min, every rider accepts Lyft; 30 nights from a power pilot | 6 Lyft rules × 5 / 6 vans | At 5 vans, rules that act on the **predicted** wait (R2(15), R3(2)) beat "after 10/15 min of waiting"; R3(2) −8.2 pp. At 6 vans all effects shrink. R1u(10) never fired | **Confirmatory** (prereg v2) | Figure D; `m7_results_2026-11-24.md` |
| **M8** (25–26 Nov) | Prof. Kearsley: do the Lyft results depend on our behaviour assumptions? | Everything as M7, 5 vans | One at a time: patience × 2/3 and × 3/2; Lyft delay × 2/3 and × 3/2; acceptance 80% and 60% | Predicted-wait rules beat no Lyft in **all 7 settings**; the "after X min" rules lose their effect in 4. Patience moves the gain most (R3(2): −4.6 to −11.0) | Sensitivity | Figure E; `m8_results_2026-11-26.md` |
| **M9-G** (26 Nov) | Does "predict, don't wait" depend on our optimizer? | Same nights and rules as M7 | Dispatcher: greedy G instead of C | Holds under greedy, even more strongly. Greedy + R2(15) beats C with no Lyft at 5 vans (−4.8 pp) at 11.4 Lyft bookings per 100 requests; so re-planning is "worth" about 11 bookings per 100 | Exploratory | `m9_results_2026-11-27.md` §2 |
| **M9-J** (27 Nov) | What if all three assumptions are bad at once? | C, 5 vans | Patience × 2/3 + Lyft delay × 3/2 + 60% acceptance together | Lyft gain nearly vanishes: R3(2) −1.0 [−2.0, −0.06]; R2(15) a tie; "after X min" rules slightly worse. Two thirds of transferred riders cancel before the Lyft arrives | Exploratory | `m9_results_2026-11-27.md` §3 |
| **M9-S** (27 Nov) | How much does the threshold matter? | C, 5 vans, base assumptions | R2 at 10/15/20 min; R3 at 0/2/5 min | Lower threshold = more riders and more bookings, with diminishing returns (about 0.45 → 0.33 extra riders per extra booking). No best threshold; it is a cost choice | Exploratory | `m9_results_2026-11-27.md` §4 |

### The story in four lines
1. **Assumed** a fixed fleet and synthetic April nights; **showed** that re-planning beats greedy (M5b).
2. **Hit a wall**: exact re-planning is too slow on busy nights; two speed-ups were tested and neither made it affordable (M5c, M5d). So we **narrowed the scope** to normal nights (D-51).
3. **Held the dispatcher fixed** and compared Lyft rules: act on the predicted wait, don't wait for the clock (M7).
4. **Varied the assumptions** we could not calibrate: one at a time the finding holds (M8); with a greedy dispatcher it holds more strongly (M9-G); all bad at once, the Lyft benefit nearly disappears (M9-J). The threshold is a cost dial (M9-S).

## 2. The assumptions we could not calibrate, and how far we moved them

| Assumption | Base value | Range tested | Why it matters | Source |
|---|---|---|---|---|
| Rider patience (time before a rider gives up) | median 18 min | 12 to 27 min (M8); 12 min with the others (M9-J) | Moves the Lyft gain most | D-50; M8 |
| Lyft arrival delay | median 8 min | 5.3 to 12 min | A slow Lyft arrives after riders leave | M8 |
| Riders accept a Lyft offer | 100% | 80%, 60% | Fewer accept, fewer rescued | M8 |
| Dispatcher | optimizer C | greedy G | Does the finding depend on C? | M9-G |
| Rule threshold | R2 15 min, R3 2 min | R2 10–20, R3 0–5 | Riders vs bookings trade-off | M9-S |
| Fleet | 5 and 6 vans | — (5 → 6 only) | The sixth van absorbs most waits | M7 |
| Load | base pattern | busy only in first-hour M5 tests | Busy full evenings unaffordable | D-51 |

## 3. The compute story

### 3a. What it cost (one Apple M4 laptop: 10 cores (4 performance), 16 GB; most grids ran 8 workers)

| Test | Runs | Machine time (CPU-h) | Elapsed | Per-run time (C) | Notes |
|---|---|---|---|---|---|
| M5b base cells | 240 | about 6 | 4 h (6 workers) | median 1.6–8.0 min, max 45 min | |
| M5b busy cell | 60 | about 58–60 | **4 days** (2 workers, incl. a 3-day pause) | median 1 h, **worst 23.3 h** (r03) | memory up to 6 GB a run, so only 2 at once |
| M5c | 60 | about 9 | 1.5 h | C-F median 15.2 min busy | gate missed by 0.2 min |
| M5d | 180 | (not summed) | about 26 h | C busy median 58 min, max 6.4 h; C-S6 38 min, max 2.1 h | 4.0–5.9 GB peaks |
| M6 | 10 | under 1 | under 1 h | 8.5 min a full evening | sized M7 |
| M7 | 380 (incl. 20 pilot) | 67 | 8 h 06 min (8 workers) | R0 median 18 min, max 61; R3(2) 3.8 min | 8 workers make each run about 3× slower, but total throughput rises |
| M8 | 780 | 177 | 32 h (incl. about 7 h of laptop sleep) | similar to M7 | |
| M9 | 540 | 28 (G: under 1 min in all) | 3 h 40 min | J median 3–6 min; S median 1–13 min, max 43 | |

Greedy G took under 1 second for any night in every test.

### 3b. What was painful, and why
1. **Busy nights.** Exact re-planning is slow when a van is nearly full and many requests are waiting. Around minute 40 of busy night r03, 15–17 requests were open while one van carried 6 riders, and each re-plan took 9–12 min. One first hour took 23.3 h. The re-plans with a van carrying 6+ parties were 11% of re-plans but 65% of the time.
   - **Why:** C builds every route for every set of up to 3 new pickups (576 sets per van with 15 open requests) and finds the best drop-off order for everyone aboard exactly; the number of orders grows very fast with the riders aboard.
   - **Why more cores did not help:** each night is a chain of re-plans that depend on each other, each solve uses one thread (so results do not depend on timing), and a busy run needs up to 6 GB, so only 2 fit at once.
   - **Consequence:** busy full evenings were never run; the scope was narrowed (D-51).
2. **Two speed-ups that did not work.** C-F (fix the drop-off order) cost riders and missed its speed bar by 0.2 min; C-S6 (fix it only in full vans) kept riders but was still 2.5× over the bar. We did not loosen either bar after seeing the results.
3. **The laptop itself.**
   - Closing the lid puts the Mac to sleep; `caffeinate` does not stop that (M8, 25–26 Nov, about 5.5 h).
   - Low battery forced hibernation (M8, 26 Nov, about 1.5 h); the laptop also died once.
   - Runs resumed in place each time. The solver's limits do not count the sleep, and each run is deterministic, so results are unaffected. Elapsed time is what suffered.
4. **Running 8 at once slows each run** about 3× (memory and cache contention), so per-run times in M7–M9 are not comparable with M6's single runs.
5. **Solve time is not simulated** (D-46). In the simulation the world waits for C to finish. On a real busy night, a 10-minute re-plan would leave riders waiting, so busy-night results are an upper bound on what C could achieve live.
6. **A pause rule that cost days.** M5b paused for 3 days on night r26 because of one failed check (D-61, D-62), even though the failure turned out to be the check's fault. We kept the rule anyway, so the preregistered test stayed clean.

### 3c. Why some nights failed a check, and what the likely reasons are
Every run checks itself. The check that failed is always the same one: **"no unexplained van ride over the guardrail"** (a rider aboard longer than their ride-time limit, without an attributed cause).

| Test | Runs failing that check | Explained | Handling |
|---|---|---|---|
| M5b | 1 (busy r26) | yes, after diagnosis | Paused 3 days; night r26 kept out of the preregistered analysis |
| M5c, M5d | 0 | — | — |
| M6 | 1 (r02) | yes; the pattern was named here | Wrote the diagnosis tool `sim.m7_explain` |
| M7 | 5 | 5 of 5 | Nights kept; strict version drops them |
| M8 | 26 | 26 of 26 | Nights kept; strict version drops 11 nights |
| M9 | 5 | 4 of 5 | Night r18 dropped from the threshold sweep |

- **What happens (the known pattern):** a van arrives for a pickup and the rider doesn't show. The van must wait up to 3 min. With two or more riders already aboard, that unplanned wait pushes someone past their limit, and **no drop-off order can keep everyone within it**. The tool checks every possible drop-off order from that moment: if every order leaves someone over, and the flagged rider is over by no more than the unavoidable minimum, the case is "explained". It is a fact of the night, not a dispatcher or simulator bug.
- **Why the check misses it:** the check allows a fixed 150 s per no-show plus 13 s of rounding, and it does not allow for excess that has to be shared among riders. The fix would change a frozen file and mean re-running everything, so we diagnose instead (D-62).
- **Why M8 had many more (likely reasons, not tested):**
  - With **patient riders** (13 of the 26), more riders stay in the system, vans carry more people, and a no-show more often lands with 2+ aboard.
  - The **same few evenings repeat** (r00, r02, r04 under several settings): changing Lyft delay or acceptance hardly changes what the vans do, so the same no-show moment recurs.
- **The one unexplained case** (M9, R2(20), 5 vans, r18): the rider was 289 s over, against an unavoidable minimum of 258 s, so 31 s more than any drop-off order had to give. Possible reasons, not investigated:
  - C's objective trades this rider's excess against other riders' waits, so it may accept a slightly larger excess to pick up a waiting rider;
  - a later re-plan may have inserted a pickup between the no-show and the drop.

  We followed the frozen rule and dropped the night from part S. The strict versions of every analysis (all failed-check nights out) give the same conclusions except in three single comparisons, all in M9: J1 for R3(2) fails (upper bound +0.02); the R3(2) to R3(0) step is not clearly better (−0.9 [−1.8, +0.05]); and at 6 vans G + R3(2) becomes a borderline match for C alone (upper bound −0.00). None changes a headline.

## 4. What to say about this in the talk (suggested, 30 seconds)
"Exactness has a price. On busy nights one hour of service took up to 23 hours to simulate, so we tested two shortcuts, kept our pass marks when they failed, and limited our claims to normal nights. Across about 2,250 runs, 38 failed a self-check; all but one trace to a rider no-show that made a late drop-off unavoidable, and dropping those nights changes no headline."
