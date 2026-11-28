# Scenario-design methodology and build contract (v1.9, 27 Nov 2026)

**What this is.** This document explains how the simulated Night Ride evenings are built from April 2026's aggregate dashboard, what each design choice rests on, and what has to be built next. It is the methodology material planned in Phase 3 plan v4. It reflects the consolidation review of 21 Oct 2026 (decisions D-45 to D-51) and, in v1.1, what the first simulator milestone actually built and verified on 22 Oct (D-51 update, D-52, D-53); v1.2 adds the D-53 decision experiment and the curb-wait convention D-54; v1.3 adds the approval of A and M2; v1.4 adds the research pivot from the proposal (§1a), the L5 pilot and 30-night batch with a descriptive trade-off analysis (§7a), and how the results relate to Pareto and leader–follower framings (§7b). v1.5 is a narrow factual update: the Pushback list no longer says that no rule comparison has run or that D-53 is unsettled, and the §1a reason for holding the dispatcher fixed is stated as a scope choice. v1.6 adds four narrow corrections from the midterm technical review: the patience interpretation of the L5 losses after transfer (§7a), how the 15-minute service measure interacts with transfer timing (§7a, §7b), the leader–follower wording (§7b), and a recorded spec–code difference on the off-duty trigger (§7b limitations). It makes no new modelling decision. v1.7 records the approved decision criteria (D-50 approval and amendments 1–2: a 20-minute primary measure, margins, the power rule, the multiplicity rule and a single dominance rule) and the paired-interval rehearsal on the saved L5 batch (D-58, new §7c); it changes no modelling choice or simulator behaviour. v1.8 records milestones M4–M8 as run under plans frozen before each run (the L6 nights, C against a greedy baseline and two faster variants of C, one timed full evening, the Lyft-rule grid on 30 full evenings and a one-at-a-time sensitivity analysis; D-59 to D-66, new §7d–§7h), rewrites §8 and §9 for a study whose compute is done, and updates the governing-documents table; it changes no modelling choice, and every D-63 to D-66 outcome it reports is still a proposal. v1.9 records milestone M9, three exploratory follow-ups run under a plan frozen before the runs (the Lyft rules under the greedy dispatcher G, all three behaviour assumptions worse at once, and a threshold sweep of the predicted-wait rules; D-67, new §7i), adds M9 to §8, and records that the team approved the D-51 confirmation and D-63 to D-67 on 27 Nov (§9); it changes no modelling choice or simulator behaviour, and corrects the `model_design.md` version in the governing-documents table and Appendix E (v0.6, not v0.5). v1.0–v1.8 are archived in `archive/`; the methodology PDF (`methodology_pdf/`) is rebuilt for v1.9.

**How to read it.** The core (§1–§9) is meant to be read straight through. The appendices hold the arithmetic, the full reconciliation register and the document map.

**Which document governs what:**

| Question | Authoritative document |
|---|---|
| What was decided, when and why | `decision_log.md` (wins any conflict) |
| What the simulator must do: inputs, states, event order, outputs | `scenario_spec.md` v0.9, especially **§17 (build contract)** |
| The mathematics of the dispatcher and the Lyft rules | `model_design.md` v0.6 draft |
| What was built and how it was checked | `src/sim/` and §7 of this document |
| An explanatory companion for readers | `methodology_pdf/BlueJay_Scenario_Methodology.pdf` (not authoritative) |
| Why the scenario looks the way it does | this document |
| How the Lyft-rule results are judged | `preregistration_v2.md` (criteria approved 10 Nov, D-50 and amendments 1–2; **FROZEN 24 Nov**, before the M7 power pilot) |
| How each M5–M9 run was judged, fixed before it ran | `research_notes/m5_preregistration_2026-11.md` (M5b, FROZEN 11 Nov), `m5c_preregistration_2026-11.md` (FROZEN 17 Nov), `m5d_preregistration_2026-11.md` (FROZEN 18 Nov), `m6_plan_2026-11.md` (FROZEN 19 Nov), `m7_plan_2026-11.md` (FROZEN 24 Nov), `m8_plan_2026-11.md` (FROZEN 25 Nov), `m9_plan_2026-11.md` (FROZEN 26 Nov) |
| The results of M4–M9 (numbers quoted in §7d–§7i) | the result notes in `research_notes/`: `m4_l6_build_2026-11-10.md`, `m5a_compute_2026-11-10.md`, `m5b_preview_2026-11-16.md`, `m5c_results_2026-11-17.md`, `m5c_diagnostic_results_2026-11-18.md`, `m5d_results_2026-11-21.md`, `m6_results_2026-11-24.md`, `m7_results_2026-11-24.md`, `m8_results_2026-11-26.md`, `m9_results_2026-11-27.md`; compute and check failures in the `*_run_record_2026-11.md` notes |
| The order of work | `docs/plans/phase4/plan.md` (sequencing only) |
| The midterm presentation package | `docs/presentations/midterm/` (deck, script, slide explanations) |

---

## 1. Verdict on the direction
**The direction still supports the research question.** The question is: holding the van dispatcher fixed, which dispatcher-initiated Lyft transfer rule gives riders the best outcomes for the resources it uses (Lyft bookings, van-km)?

The scenario design keeps three things apart:
- **inputs** that are identical for every rule;
- the **policy**, which is the only thing that changes;
- **outcomes**, which only the simulation produces.

That separation is what makes a paired comparison of rules valid.

**Pushback, kept short:**
1. **The rule comparison has run, on one pattern only (updated in v1.8 and v1.9).** The six Lyft rules were compared on 30 full five- and six-van base evenings under the frozen pre-registration (M7, §7g), and their sensitivity to patience, Lyft delay and acceptance was checked one at a time (M8, §7h). Exploratory follow-ups ran the rules under the greedy dispatcher, moved all three assumptions together and swept the thresholds (M9, §7i). The burst, far-trip and high-load patterns were not run, and behaviour is not calibrated, so levels rest on ASSUMED inputs; the differences between rules are the claim.
2. **The held-fixed dispatcher is C** (D-51). M5 tested it against a greedy baseline, and C was better (§7e); the team approved the D-51 confirmation on 27 Nov, scoped to the base pattern at 5 and 6 vans (§8). M1 exposed one property of the documented objective: the original pending price could defer the longest waiters. Price A was adopted provisionally to address it (D-53, §7); it remains optimistic when the nearest van is busy.
3. **The 168 requests are a derived workload, not April demand.** The count follows from a load-per-van assumption and a fleet denominator that mixes services. The design is honest about this (an illustrative range of ~150–260), but results must be stated "at the scaled system's density".
4. **Money is out** (D-45). This is the right call: Hopkins' cost per Lyft trip is unknown, and a rider's app showing no charge only says Hopkins pays, not what it pays. Results are about rider outcomes against counts of Lyft bookings and van-km.

---

## 1a. From the September proposal to the current study
The September proposal planned to replay real service nights from trip-level records and to compare dispatch methods head to head (greedy rules, a rolling-horizon MILP and a hybrid), with Lyft as paid overflow inside the optimizer and the published targets as hard constraints. Each of these changed, for a stated reason:

| Proposal | Current study | Why |
|---|---|---|
| Trip-level records "coming" | Only aggregate dashboards (totals, shares, percentiles) | The records did not arrive; every scenario is synthetic and built from aggregates (§4, §5) |
| Compare dispatch algorithms | Compare Lyft-transfer rules with the van dispatcher held fixed | A scope choice: we specify one van dispatcher, modelled on TransLoc's published 2016 design (D-25, D-51), and hold it fixed to isolate the effect of the transfer rule. Synthetic nights do not rule out algorithm comparisons; whether Hopkins' current dispatcher works this way is not verified |
| Lyft as paid overflow inside the MILP | A separate, explicit transfer rule; no money modelled | The JHU page says a dispatcher sends the Lyft; Hopkins' cost per Lyft trip is unknown (D-45) |
| Targets as hard constraints | Reporting thresholds; a ride guardrail max(25 min, 2 × direct + 5 min) | Hard targets would be stricter than the observed service; the targets' wording changed over time (D-47, D-49) |
| Claims about real nights | Claims about synthetic evenings consistent with April's totals, under stated assumptions | §5 |

**Proposal numbers corrected.**
- "About 5,100 rides per hour at 6 pm" is the 30-day total for the 6 pm clock hour (tooltip 5,098; digitized 5,089), about 170 completed rides per evening.
- "About 28 vans" is the "All services" average (27.6, over 29 days), not a Homewood-only count.
- The 20 / 25-minute targets are from the live page read on 21 Oct 2026; pages captured around April 2026 stated 15 / 20 / 20 (D-49).
- "1 in 4 trips overflow to Lyft" is a share of *riders* (24.5% of 44,374 riders, van and Lyft together), not of trips or requests.

The proposal deck itself is kept unchanged as a record.

---

## 2. The system in one picture
```mermaid
flowchart LR
  classDef input fill:#e7f0fd,stroke:#3b6fb6,color:#0b2545
  classDef sim fill:#fff3bf,stroke:#b08900,color:#3d2c00
  classDef pol fill:#e9f5ec,stroke:#2d6a4f,color:#081c15
  classDef out fill:#f3e8fd,stroke:#7b3fb6,color:#2a0b45
  SCN["Scenario inputs (frozen)<br/>requests: time, origin, destination, party<br/>vans on duty<br/>hidden traits: patience, presence, consent, Lyft delay"]:::input
  TT["Travel table t₀<br/>(local OSRM, hashed)"]:::input
  SIM["Event simulator (referee)<br/>clock, event order, van movement,<br/>applies hidden traits when events happen"]:::sim
  DSP["Van dispatcher<br/>plans routes, gives ETAs<br/>(sees no hidden traits)"]:::pol
  LYR["Lyft transfer rule<br/>reads the board: wait so far, ETAs<br/>(separate from the dispatcher)"]:::pol
  LYS["Lightweight Lyft service<br/>booking after lag, arrival after delay,<br/>presence test, direct ride"]:::sim
  EVA["Evaluation<br/>event log → rider outcomes,<br/>Lyft counts, van-km, paired CIs"]:::out
  SCN --> SIM
  TT --> SIM
  SIM -- "revealed requests, van states" --> DSP
  DSP -- "routes and ETAs" --> SIM
  SIM -- "open requests + ETAs" --> LYR
  LYR -- "transfer decisions" --> SIM
  SIM -- "booking" --> LYS
  LYS -- "arrival, boarding, drop-off events" --> SIM
  SIM --> EVA
```

**In words:**
- The **simulator** is the referee. It owns the clock and decides what happens, applying each rider's hidden traits only when the relevant event occurs.
- The **van dispatcher** plans from what a real dispatcher could see.
- The **Lyft rule** is a separate module that reads the dispatcher's board. Keeping it separate is what lets us vary the rule while holding the dispatcher fixed.
- The **Lyft service** is deliberately thin: we need *when* a transferred rider is picked up, not how Lyft matches drivers.

---

## 3. What is put in, what is observed, what is hidden, what comes out
| Kind | Examples | Who can see it | Where it comes from |
|---|---|---|---|
| **Input (public)** | Request time, origin, destination, party size; vans on duty | The dispatcher sees a request only once it arrives | Scenario generator, from April aggregates |
| **Input (hidden)** | Patience deadline, presence draw U_r, consent draw, Lyft delay | Only the simulator, and only when the event happens | Scenario generator, separate seeded streams |
| **Policy** | Dispatcher, objective weights, cadence, Lyft rule, lag ℓ | Fixed per run | Policy file |
| **Observed (by the model's agents)** | Waiting so far, current plan, ETAs, pending requests | Dispatcher and Lyft rule | Produced by the simulation as it runs |
| **Produced (outcomes)** | Actual waits, pickups, cancellations, no-shows, transfers, Lyft completions, van-km | Evaluation | The simulation only; never pre-assigned |
| **April evidence (calibration targets)** | Completed / Canceled / No-show shares, wait and ride percentiles, rides per van-hour | The team | The restricted April PDF, via digitized aggregates |

**A scenario blueprint describes inputs and behavioural rules.** Cancellations, no-shows, transfers and completions are things the simulation produces. They are not typed in.

---

## 4. The design chain: evidence → derived quantity → design choice → limitation
| Block | April evidence | Derived quantity | Design choice | Limitation |
|---|---|---|---|---|
| **Arrival window** | Hourly chart of completed rides | Peak at 18:00–21:00 | Requests arrive **18:00–21:00**; the run continues until all accepted work is resolved | The full night (L7) is a later case |
| **Volume** | Requests 50,297; completed 24,095; average vehicles by hour ("All services") | R/C = 2.087; load per van ρ = 12.85 / 10.10 / 10.71 for the three hours | N_h = ρ_h × vans_h, largest-remainder rounding: **64 / 50 / 54 = 168** at 5 constant vans (D-35, D-36) | The vehicle count mixes services, and the chart averages 29 days. **Illustrative ~150–260**, not a confidence interval (D-49) |
| **Timing within the hour** | Hourly totals only | Fixed count per hour | Uniform random times within each hour | Within-hour bunching is not observed; the **burst** pattern stresses it |
| **Fleet** | ~27.6 "All services" vehicles at 6 pm, tapering | — | **5 vans × 14 seats**, constant 18:00–21:00, then on duty until the backlog is done (D-36). The sixth van is tested on the **same** requests (D-37) | A scaled-down system has fewer pooling chances per square mile |
| **Geography** | Density maps with printed bubble counts | 188 hotspot points, 16 zones | Door-to-door at snapped curb points; Homewood + Peabody, no East Baltimore (D-27); **no forced stops** | A bubble stands for many addresses. The dispersed variant spreads the 19 coarse clusters into 6 road satellites each (302 points) to test that (D-34) |
| **O–D pairing** | Origin totals and destination totals per zone, not pairs | Gravity × IPF table that reproduces both margins | Pairs drawn from that table (β_geo = 0.1 per min) | The true pairing is **not identified**: many tables share the same margins |
| **Party size** | 1.386 passengers per completed booking | — | Assumed P(1–5) = .73/.18/.055/.025/.01, mean 1.405 (D-38). Parties of 5 go by **Lyft XL** if transferred (D-33) | The shape is assumed; only the mean is near the data, and the two are different quantities |
| **Patience** | "Canceled" ≈ 47% of requests, which mixes rider cancellations and Lyft hand-offs | A rider share of "Canceled" of **50–75%** (sensitivity, not exhaustive) | A personal deadline (Weibull 1.5, median 18 min **placeholder**); a vehicle arrival ends the clock (D-39) | Patience is **not identified** by aggregates; calibration keeps a set of values, not one |
| **No-shows** | No-show ≈ 4.7% of **all** requests | ≈ 8.9% **per van arrival** under the status mapping | A rider is absent if U_r < p at the first vehicle arrival; **one p for every mode**; 180-s wait (D-40, D-48) | The 8.9% holds only if the mapping holds. Equal p across modes is assumed |
| **Lyft service** | JHU page: the dispatcher sends the Lyft; texts; ≤ 3-min wait | — | Decision → booking after lag 2 min → arrival after a lognormal delay (median 8, P90 15) → presence test → direct ride (D-43, D-46) | No Hopkins data on delays, failures or XL. **No prices** (D-45) |

---

## 5. Why the aggregates cannot pin down one scenario
The April dashboard gives **totals and shares**: requests by status, rides by hour, bubbles by place, a few percentiles. It never shows one rider's request, wait and outcome together. That has three consequences.

1. **Many different nights produce the same totals.** The same zone totals fit many O–D tables; the same hourly counts fit many within-hour patterns. We pick a principled member (maximum-entropy IPF; uniform times) and test stressed alternatives (far-trip, burst, dispersed geography). We do **not** claim it is *the* April night.
2. **Behaviour is confounded with operations.** A long wait followed by "Canceled" could be an impatient rider or a dispatcher hand-off to Lyft. The totals cannot separate them, which is why the rider share of "Canceled" is a 50–75% **range**, and why patience is calibrated to a **set** of values, not a single one.
3. **Shares do not say who.** "4.7% of requests were no-shows" says nothing about which riders, or whether presence depends on how long they waited. The model's per-arrival probability follows from the totals **only under a stated mapping** (Appendix C).

**So the claim the study can make is conditional:** "in scenarios consistent with April's aggregates, rule X does better than rule Y, and this holds across the identified set and the stress patterns." It cannot claim that rule X would have done better on 15 April.

---

## 6. The dispatcher's objective, one block at a time
The van dispatcher chooses one route per van. A route's score is a sum of four penalty terms, in **penalised passenger-minutes** ("points"). Lower is better. **These are priorities, not money.**

**Block 1: waiting, convex.** Each passenger's total wait W (from the original request, so sunk waiting counts) is charged φ(W):

| Wait (min) | 0–5 | 5–10 | 10–15 | 15–20 | > 20 |
|---|---|---|---|---|---|
| Points per extra minute | 1 | 2.5 | 5 | 10 | 20 |

So φ(5) = 5, φ(10) = 17.5, φ(15) = 42.5, φ(20) = 92.5. The longer someone has waited, the more each further minute costs.

**Block 2: riding.** β × ride minutes, with **β = 0.5** points per passenger-minute. With β = 0.5 and φ′ ≥ 1, a waiting minute always outweighs a riding minute.

**Block 3: driving.** γ × route km, with **γ = 0.1** points per km. It is a small tie-breaker that discourages pointless driving.

**Block 4: the ride guardrail.** G_r = max(25 min, 2 × direct time + 5 min). No route may create or increase a ride over G_r. A violation already locked into committed work is charged Ψ (very large) per passenger-minute over the guardrail and logged.

**Leaving a request pending** costs π_r = q_r · φ(W^next) + M, with M large. So the solver first serves as many requests as it can within its candidate routes, then minimises points. A request can still be left pending when routes compete for it or the candidate cap leaves it out. It then keeps a tentative ETA and a logged reason (D-47).

**Symbols:**

| Symbol | Meaning | Unit |
|---|---|---|
| q_r | Passengers in booking r | passengers |
| W_r | Pickup time − request time (either mode) | min |
| H_r | Drop-off − pickup | min |
| t₀(i,j) | Matrix travel time, unscaled | s |
| m_v, m_L | Van and Lyft travel multipliers, each applied once | — |
| φ | Convex wait penalty | points per passenger |
| β, γ | Ride weight; distance weight | points per passenger-min; points per km |
| G_r, Ψ, M | Guardrail; guardrail penalty; pending constant | min; points per passenger-min; points |

### Worked example (dwell omitted for clarity)
One empty van; two open requests:
- **r1:** 1 passenger, has already waited 8 min;
- **r2:** 2 passengers, has waited 1 min.

Both routes below are 10 km.

**Route A: r1 first.** Drive 4 min to r1, 3 min to r2, 5 min to r1's destination, 4 min to r2's.
- Waits: W1 = 8 + 4 = 12; W2 = 1 + 7 = 8.
- Rides: H1 = 3 + 5 = 8; H2 = 5 + 4 = 9.
- Waiting: 1 · φ(12) + 2 · φ(8) = 1 · 27.5 + 2 · 12.5 = 52.5.
- Riding: 0.5 · (1 · 8 + 2 · 9) = 13.0.
- Driving: 0.1 · 10 = 1.0.
- **Total 66.5.**

**Route B: r2 first.** Drive 5 min to r2, 3 min to r1, 5 min to r1's destination, 2 min to r2's.
- Waits: W2 = 1 + 5 = 6; W1 = 8 + 8 = 16.
- Rides: H1 = 5; H2 = 3 + 5 + 2 = 10.
- Waiting: 1 · φ(16) + 2 · φ(6) = 1 · 52.5 + 2 · 7.5 = 67.5.
- Riding: 0.5 · (5 + 2 · 10) = 12.5.
- Driving: 1.0.
- **Total 81.0.**

**The dispatcher picks A.** The rider who has already waited 8 min goes first, even though r2 carries two passengers and B gives slightly less riding. Passenger weighting counts heads; it does not put groups first. The convex φ is what protects the long waiter: in B, r1's wait crosses 15 min, where each minute costs 10 points. Both rides are far below the 25-min guardrail.

---

## 7. Implementation status and results, M0–M9 (22 Oct – 27 Nov 2026)
The M0–M2 material directly below and §7a–§7c are unchanged from v1.7, except the status table and the limitations at the end of §7b, which are brought up to date. §7d–§7h (added in v1.8) record M4–M8; §7i (added in v1.9) records M9. Every SIMULATED number in §7d–§7i is copied from the result note named in its heading.
**What was built** (`src/sim/`, Phase 4 milestone M0–M1; settings D-52 and its amendments):
- `inputs.py`: loads the frozen scenario files read-only and refuses to run if a content hash differs from `FROZEN_v2.json`.
- `engine.py`: the event engine (referee). It owns the clock, the same-second order of spec §17.3, every state, and the hidden rider traits, which it applies only when their event happens.
- `dispatch.py`: dispatcher C. Per van, every subset of ≤ 3 open requests with its best order of all stops (exact), then a set-partitioning MILP solved by HiGHS, with an explicit M bound, exact integer costs, status handling and a canonical tie rule.
- `lyft.py`: the transfer rules. They act at every epoch since M2 (`lyft_window="evening"`); the M0 harness (rules only before 18:15 in L4) stays selectable with `lyft_window="m0"`.
- `run.py`: writes `events.csv`, `epochs.jsonl`, `outcomes.csv`, `run_manifest.json` and a readable `narrative.md` to `outputs/sim/<level>_<rule>/`.

**What was verified** (commands in §8):

| Check | Result | How |
|---|---|---|
| L1–L3 answer keys | Every request's van, curb arrival, pickup, wait, drop-off, ride, no-show time and cancellation time reproduced **to the second**; L3's vans reach the empty curb at the key's time | Engine computes events itself; compared with `handcheck.csv` by two independent test files |
| L4 Lyft mechanics before 18:15 | For each of the five active rule cases, the transfer and decline sets, decision, booking (+120 s), Lyft pickup (+480 s), wait, drop-off and XL class match; **22 transfers (4 XL) and 4 declines in total across the five rule runs** (R1(10) 3+1, R1u(10) 3+1, R2(15) 8+1, R3(2) 8+1, R1(15) none), not counts for one night | Rules act only before 900 s in this harness |
| MILP route selection | All 46 L4 R0 epochs and all L1–L3 epochs solved to proven optimality over the candidate set (gap closed). Under the current default, the MILP's choice equals full enumeration of compatible candidate combinations on all 46 L4 R0 epochs (151,710 combinations), including the canonical choice in the tied epoch and the fewest pending requests. The math review found the same on its runs of L1–L4 and L5/r00 (414 epochs in its run table; its summary says 370), made under the earlier fixed drop order | Independent verification tests; independent math review |
| Best order per subset | For 40 van states of the L4 R0 run, every subset with \|S\| ≤ 2 and a sample of 80 subsets with \|S\| = 3 (1,130 subsets, 113,879 stop orders): each candidate's cost equals the brute-force minimum over all precedence-feasible orders. Not every subset of size 3 was brute-forced | Independent verification tests |
| Invariants | One terminal state per request; no request both in a van route and a Lyft state; capacity; committed pickups served by the committing van; no ride over the guardrail in these runs; event order (with the documented 0-s-leg exception) | Both test files |
| Hidden traits | The observation has no hidden-trait fields; perturbing patience values that never fire leaves plans unchanged | Independent verification tests |
| Reproducibility | Two runs give identical event logs and epoch records (wall times excluded) | Both test files |
| Frozen inputs | Content hashes unchanged; no data written | Tests and `run_manifest.json` |
| Test suite | 253 tests pass on 22 Oct (after M2): 46 pre-existing scenario tests; 39 engine and curb-wait tests (coordinator); 38 independent route tests, 29 independent pending-price tests and 101 independent M2 integration tests (verification agents) | `.venv/bin/python -m pytest -q` |
| Integrated review | Ready to hand to the team once its should-fix items were addressed (all addressed 22 Oct: status labels, plan audit, wording) | `research_notes/m0_m1_integrated_review_2026-10-22.md` |

**What M1 showed on L4 under R0** (a designed validation case; these are simulated outcomes, not evidence about the real service):
- At 18:15 nine requests wait and both vans come on duty. The MILP jointly assigns three to each van (the cap K = 3), sequences them, and leaves three pending with the cap recorded as the reason.
- The plan changes at most epochs while the queue lasts (reassignment of uncommitted requests); committed pickups never move.
- All 16 riders are delivered by 19:10; waits range from 1.2 to 44.4 minutes; the longest ride is 24.9 minutes, within the 25-minute guardrail.
- Run time: about 27 s for the evening (slowest epoch 7.8 s). On L5/r00 (28 requests, with a burst): 86 epochs, all optimal, 25 s. Wall times are diagnostics only; simulated solver latency is zero.

**A property of the documented objective found by M1, and the decision experiment (D-53).** The original pending price charges a waiting request as if it were picked up at the next tick, earlier than any physically possible pickup, so when the cap binds the cheapest requests to defer are often the longest waiters (at 18:15, R002, a party of five who had waited 15 minutes). On 22 Oct the team authorized a bounded experiment: three selectable formulations (original; **A**, priced at the earliest physically possible pickup; **B**, priced after a chosen van route), each run through the whole L4 evening from its own decisions, with everything else identical, plus an independent review with five controlled cases.

| L4 under R0 (16 requests) | Original | A | B |
|---|---|---|---|
| Wait median / P90 / max, min (requests picked up, n = 16) | 17.1 / 31.0 / 44.4 | 18.6 / 31.2 / 35.6 | 21.1 / 34.3 / 38.6 |
| Mean wait, min | 18.8 | 18.8 | 21.8 |
| R002 / R005 / R009 wait | 22:18 / 44:22 / 9:48 | 19:28 / 31:58 / 35:34 | 20:39 / 32:58 / 35:33 |
| Assignment changes | 29 | 27 | 35 |
| MILP time (s) / extra variables | 0.10 / 0 | 0.10 / 0 | 4.8 / up to 9,828 |

A is a lower bound on any future service (with small stated exceptions) and adds nothing to the model; B is an estimate that can err in both directions and grows with requests × candidate routes (135,100 extra variables and 19.6 s for a synthetic five-van, 20-request epoch). **Recommendation: A**, for its meaning and cost, not because of this one night. **Approved provisionally by the team on 22 Oct and now the default** (decision log D-53 approval; design trail §11). Full table and a worked epoch: `outputs/sim/d53_experiment/d53_comparison.md` (regenerate with `cd src && ../.venv/bin/python -m sim.compare`). On runtime: A added no variables and its MILP time was unchanged; total evening runtime differed only because candidate generation followed a different trajectory.

**M2: the Lyft rules with C over the whole L4 evening (22 Oct; D-55).** Each rule ran separately on the same frozen L4 inputs, with R0 as the reference and C using A and D-54. Every epoch was proven optimal over its candidate set. Every request ended in exactly one terminal state. Offers, accepted transfers, bookings and completions reconcile, standard and XL separately. A party of five is always one XL booking. These are simulated outcomes of one designed integration evening; they do not rank the rules.

| L4, 16 requests (29 passengers) | R0 | R1(10) | R1(15) | R1u(10) | R2(15) | R3(2) |
|---|---|---|---|---|---|---|
| Van / Lyft completed | 16 / 0 | 9 / 7 | 11 / 5 | 13 / 3 | 4 / 12 | 4 / 12 |
| Offers: accepted / declined | 0 / 0 | 7 / 1 | 5 / 1 | 3 / 1 | 12 / 1 | 12 / 1 |
| Transfers before / from 18:15 | 0 / 0 | 3 / 4 | 0 / 5 | 3 / 0 | 8 / 4 | 8 / 4 |
| Wait P90, requests picked up (n = 16), min | 31.2 | 20.3 | 25.4 | 22.9 | 13.2 | 11.8 |
| Requests reached within 15 min (of 16) | 5 | 7 | 6 | 7 | 15 | 15 |
| Van-km | 38.0 | 24.6 | 24.9 | 33.8 | 16.5 | 16.5 |

Findings from the logs (thresholds unchanged):
- **R1u(10) transfers nobody after 18:15.** C puts every waiting request into some van's plan within at most 4 minutes, so "continuously unassigned for 10 minutes" never holds while vans are on duty. The rule measures assignment, not waiting.
- **Elapsed-time rules can send a rider to Lyft whose van was predicted sooner.** Under R1(15), R001 is transferred at 18:15 with its van due at 18:17:44, while the Lyft arrives at 18:25.
- **R2(15) and R3(2) are similar but not identical:** they transfer R011 at 18:20 and 18:17 respectively.

Report: `outputs/sim/m2_L4_report.md`, containing the table, one epoch from van ETA through rule trigger and transfer to the re-solved plan, one rider's complete timeline, and the changes for riders who stayed on vans.

### 7a. The L5 pilot and the 30-night batch (D-56, D-57; 22 Oct 2026)
**Design.** L5 is a designed rehearsal level: 30 synthetic one-hour nights, each with 2 vans and 28 requests, 40% of them in a 10-minute burst, plus random patience, presence and Lyft delays.
- **Pairing.** Each night is replayed under all six rules, with identical riders and hidden traits: 180 runs, which are **30 synthetic nights replayed six times, not 180 independent nights**.
- **Settings** (approved for the pilot, provisional): dispatcher C with K = 3, pending price A, curb-wait convention D-54; dispatcher lag 2 min; consent 1.0 (automatic acceptance, a simplification); presence p = 0.089; frozen placeholder patience. The deprecated frozen `p_noshow` is not read.
- **Not the five-van evening.** The five-van evening (L6) is designed but not run.

**Verification.** Every run passed every check. Inputs and configuration were identical across the six arms on all 30 nights, and one code fingerprint covers all runs.
- **Solves.** All 13,663 main solves were proven optimal over their candidate sets.
- **Ties.** 41 epochs had an incomplete tie search (a solver error while looking for equally good plans). For all 41, full enumeration shows a unique optimum, which is the plan chosen.
- **Reproducibility.** 6 sampled reruns were byte-identical to the batch outputs, and the two r00 batch runs were byte-identical to the earlier pilot outputs.

**What happened to transferred riders** (totals over 30 nights). Each row reconciles: transfers = Lyft completed + Lyft no-show + cancelled in the lag + cancelled after booking.

| Rule | Transfers | Lyft completed | Lyft no-show | Cancelled in the lag | Cancelled after booking |
|---|---|---|---|---|---|
| R1(10) transfer after 10 min waited | 196 | 94 | 7 | 18 | 77 |
| R1(15) after 15 min waited | 104 | 55 | 4 | 11 | 34 |
| R1u(10) after 10 min with no van assigned | 8 | 4 | 0 | 1 | 3 |
| R2(15) predicted total wait > 15 min | 294 | 187 | 14 | 14 | 79 |
| R3(2) van predicted later than a Lyft + 2 min | 330 | 211 | 15 | 16 | 88 |

**Mechanisms (verified event behaviour; magnitudes depend on the assumptions).**
1. **A transfer does not stop the patience clock.** The lag and the Lyft delay come on top of the time already waited. Under R1(10), 95 of 196 transferred riders cancelled before their Lyft arrived; under R2(15) and R3(2), about a third did.
   - **Interpretation (corrected in v1.6).** A transfer does not end waiting; riders may still cancel before Lyft arrives. Riders moved by R2(15) and R3(2) had waited less when transferred (median 0 s, against 629 s under R1(10) and 932 s under R1(15)). Under the placeholder patience, where giving up becomes likelier with time waited, that is consistent with their lower share lost after transfer. A conditional calculation on those same riders and delays gives 44–47% against 29–30%, matching the observed shares. It is a possible contributing mechanism, not an isolated cause; the rules also differ in which riders they move.
   - Under constant-hazard patience, elapsed waiting alone does not change the probability of surviving an equal additional waiting period. That does not establish that the cancellation gap between entire policies disappears, because a different patience model would also change who is transferred, when, and who survives in the vans. Whether the policy gap survives other patience shapes is untested.
2. **Assignment is not pickup.** R1u(10) fires only when a request has had no van in the plan for 10 minutes.
   - On L4 it never fired after the vans came on duty (C assigned every waiting request within about 4 minutes).
   - In L5 it fired 8 times on 6 of 30 nights, all for requests made during the burst (18:21–18:28; transfers at 18:35–18:38).
3. **Guardrail excesses come between epochs.** There were 36 excess events across the 180 runs, from 16 distinct requests on 10 nights; the same request repeats under rules that made the same decisions. No plan ever created a violation. The attribution check finds that each coincided with a van no-show on the same van while the rider was aboard, with an excess of at most 150 s per no-show plus a 13-s matrix tolerance. This is consistent with the no-show wait causing the delay; it is not a proof. None was unexplained.
4. **Denominators.** Wait percentiles cover only requests picked up: on average 16.1 of 28 under R0 and 20.2 under R2(15). We therefore also report the share of *all* requests reached by a vehicle (curb arrival, not boarding) within 15 minutes.
5. **The 15-minute measure interacts with transfer timing (added in v1.6).** A request moved under R1(10) has already waited at least 10 min, then faces the 2-min lag and a Lyft delay with median 8 min, so it reaches the curb within 15 min only if the delay is under about 3 min (roughly 2%); under R1(15), never. The waiting-time rules can therefore gain on this measure only by freeing vans, while R2(15) uses the same 15-min threshold as the measure. Measures without a threshold give the same ordering (requests picked up: 20.2–20.4 under R2/R3 against 16.1–17.2; the 90th-percentile wait below). Reporting at 10 and 20 min (spec §4, targets row) has not yet been run.

**Descriptive measures** (averages of nightly values, with the SD across nights; the full table is `outputs/sim/batch_L5_v1/summary.md`):

| Per night | R0 | R1(10) | R1(15) | R1u(10) | R2(15) | R3(2) |
|---|---|---|---|---|---|---|
| Reached within 15 min, share of all 28 | 0.48 (0.09) | 0.51 (0.08) | 0.50 (0.09) | 0.48 (0.10) | 0.73 (0.07) | 0.75 (0.08) |
| Wait 90th percentile, requests picked up (min) | 20.2 (5.3) | 18.1 (2.4) | 19.6 (4.0) | 20.2 (4.6) | 13.3 (1.5) | 12.2 (1.7) |
| Lyft bookings | 0.0 | 5.9 | 3.1 | 0.2 | 9.3 | 10.5 |
| Van-km | 51.2 | 47.6 | 48.6 | 51.9 | 45.7 | 43.0 |

These are simulated outcomes of a designed rehearsal under provisional assumptions. They describe behaviour; they do not rank the rules.

### 7b. Reading the results: trade-offs and leader–follower framings
**Pareto analysis (descriptive, now).** Two objectives are stated explicitly:
- service S = the share of all requests reached within 15 min (larger is better);
- Lyft use B = bookings per night (smaller is better).

Rule P dominates Q if S_P ≥ S_Q and B_P ≤ B_Q, with one strict. The calculation, from saved outputs only (`src/sim/tradeoff.py` → `outputs/sim/batch_L5_v1/tradeoff.md`), gives:
- **On the 30-night means:** R0, R1(15), R1(10), R2(15) and R3(2) are nondominated among the six tested rules. R1u(10) is dominated by R0, narrowly (S 0.476 vs 0.477, about one request in 840, with more Lyft use); this descriptive comparison applies no noise margin (the D-50 margins are applied in §7c), so in practice it is a near tie that uses slightly more Lyft. R0 is nondominated through zero Lyft use alone. The same five remain nondominated with van-km as a third objective.
- **Night by night:** R2(15) and R3(2) reach more than R0 on all 30 nights; R1(10) on 19, but fewer on 6.

Three trade-offs are kept separate:
1. The fixed weights inside C's routing objective (§6).
2. The empirical trade-off between transfer rules (this analysis).
3. The decision criteria for choosing a rule (D-50, approved 10 Nov; applied in §7c).

Nondominated among six tested rules is neither a frontier of all policies nor a recommendation. Because the service measure favours early transfer (§7a, mechanism 5), another measure or decision criterion could change the assessment. Paired intervals under the approved criteria are in §7c. Still to come: threshold sweeps to trace curves, calibrated behaviour, and five vans.

**Leader–follower (a possible extension, not implemented).** One possible extension is to optimize transfer policy while anticipating how the routing dispatcher responds. A bilevel formulation is a modelling choice: a threshold could also be tuned by simulation-based search with the dispatcher as a black box. One reading has a leader, the policy designer choosing rule parameters θ, and a follower, the routing optimizer responding to the requests left after transfers. As a bilevel program:

  min over θ of E[L(θ, y) + λ·B(θ)]  subject to  y ∈ argmin over y′ ∈ Y(θ) of f(y′; θ)

What we implement is a sequential policy simulation: per epoch, plan → the rule reads the plan → transfers → one re-plan, with six fixed rules compared by replaying nights. A finite exhaustive search over a defined set of θ values, with the follower defined as our deterministic per-epoch restricted MILP and its tie rule, would identify the best option within that finite set for the stated objective averaged over the sampled nights; it would not establish optimality over continuous thresholds, over all policies, or for the true expectation. To make the bilevel formulation precise we would still need to define (corrected in v1.6):
- the leader's decision space (rule family; discrete or continuous θ; bounds);
- the follower: a sequence of per-epoch restricted MILPs whose state depends on earlier epochs and random outcomes, or one whole-evening problem, with its information and timing;
- how non-unique follower optima are treated (optimistic or pessimistic; ours uses a fixed canonical tie rule, D-52, which is neither);
- the expectation (a scenario distribution, or a sample average over N nights);
- the loss L and the weight λ (D-50 deliberately sets no single score and reports the frontier; a bilevel version would have to choose one);
- any upper-level constraints, such as a Lyft budget or a service floor.

Any single-level reduction would need specific assumptions and justification, and we claim none. Riders (fixed patience rules) and Lyft (a delay distribution) are not modelled as optimizing players. Terminology follows von Stackelberg (1934), Colson, Marcotte & Savard (2007) and Dempe (2002).

**Status by item:**

| Status | Item |
|---|---|
| **Implemented and verified** | Event engine for L1–L4 events (requests, movement, boarding, drop-offs, curb waits and no-shows, designed cancellations, commitment, periodic re-planning, backlog completion); dispatcher C with pending price A (approved provisionally); curb-wait convention D-54; the Lyft rules all evening on L4 with the full transfer lifecycle (M2); logs, narratives and reports |
| **Implemented, provisional** | All D-52 settings (K = 3, Ψ = 1000, solver budget, tie rule); p = 0.089 presence (L1–L4 do not depend on it); the engine conventions in spec §17.9 |
| **Implemented (M3 pilot, 22 Oct)** | L5 pilot settings in the run configuration (D-56); resumable 30-night batch with per-run checks (D-57); descriptive trade-off analysis of saved outputs |
| **Implemented (M3 intervals, 10 Nov)** | Approved decision criteria (D-50) applied to the saved L5 batch: paired bootstrap intervals and the dominance rule (`src/sim/intervals.py`, D-58) |
| **Implemented (M4–M8, 10–26 Nov; added in v1.8)** | L6 builder and 90 frozen nights, plus fresh nights r30–r59 (§7d); greedy baseline G and the M5 runner (§7e); the `fix_existing_drop_order` and `fix_drop_order_min_parties` settings of C (C-F, C-S6; tested, not adopted); full-evening runners for M6–M8 (§7f–§7h); the guardrail-check fix of D-62 (new fingerprint `1f318cef8ad4`) |
| **Implemented (M9, 26 Nov; added in v1.9)** | The M9 runner `sim.m9` (§7i): a runtime wrapper that pairs G with the predicted-wait rules (D-67; no fingerprinted file edited), the joint-worst setting and the four sweep thresholds, registered only while a run executes; `tests/test_m9.py` |
| **Frozen and applied** | Pre-registration v2 (FROZEN 24 Nov, applied in M7 for the base pattern only) |
| **Not started** | Heuristic T; hindsight H; L7 builder and shift ends; calibration; the burst, far-trip and high-load rule grids (H1, H2); C against T (H4) |

**Limitations to keep in view:**
- C is optimal **over its candidate set at each epoch, subject to solver status**; it is not optimal over all routes or over the evening, and it is myopic.
- K = 3 is a tractability choice for pure Python; it shapes ETAs and pending status, so it is part of the held-fixed dispatcher.
- Guardrail excesses can still arise between epochs (after a no-show wait, or where the travel matrix breaks the triangle inequality by up to 12.7 s). None occurred in the L1–L4 runs. In the L5 batch, 36 excess events occurred (16 distinct requests on 10 nights), each attributed by the check to a van no-show on the same van during the ride (§7a); none was unexplained. On L6 the check itself proved too narrow: it failed on M5b high_5 C r26 (D-62), on M6 C r02, on 5 M7 runs, on 26 M8 runs and on 5 M9 runs. Each was diagnosed as an unavoidable excess after a van no-show, shifted between riders aboard by the Ψ penalty or by an equal-cost re-order (§7e–§7i), except one M9 run (part S, R2(20), r18), which is not explained: 289 s over against an unavoidable minimum of 258 s. Its night was dropped from part S under the frozen rule and was not investigated further (§7i). In the two cases read epoch by epoch (M5b r26, M6 r02) every plan audit passed. The M6–M9 failures came under the D-62 fix (fingerprint `1f318cef8ad4`), which does not allow for this pattern; they were handled by a rule frozen in the M7 plan (§3c: keep the night, report a strict version without it).
- During an absent rider's curb wait the planner now keeps the pickup committed and plans for possible boarding at expiry (D-54, adopted 22 Oct; planning only, not Hopkins policy).
- Shift ends (tapering, L7) are not implemented; the rule's wording is open (spec §17.6).
- **Off-duty trigger: spec and code differ (open, recorded in v1.6).** Spec §17.4 and D-46(3) list a van going off duty as an epoch trigger. The simulator (`src/sim/engine.py`, the off-duty handler) only logs the off-duty time (as deferred while any request is unresolved) and opens no epoch; it never takes a van off duty, so in effect vans stay on duty until the run ends, consistent with the closing rule (D-36, §17.6). The simulator is unchanged; whether the difference affected any L1–L5 decision has not been checked. To be settled with the shift-end rule before L7.

### 7c. Decision criteria and the paired-interval rehearsal (D-50, D-58; 10 Nov 2026)
**The criteria (approved 10 Nov; decision log D-50 approval and amendments 1–2; `preregistration_v2.md` §3–§4).**

| Item | Approved setting |
|---|---|
| Primary measure | Share of **all** requests not reached by a vehicle (van or Lyft, curb arrival) within **20 min**; riders who cancel count as not reached. 20 min is the target on the live JHU page. The 15-min share (the April-era target, used in §7a, §7b and at the midterm) is a **sensitivity** check |
| Secondary | Passenger P90 wait among riders picked up (read beside the primary, because it leaves out cancellations) |
| Resource | Lyft bookings **per 100 requests**; van-km reported beside |
| Margins | 2 percentage points (shares); 1 min (P90 wait); **2 bookings per 100 requests** |
| Comparison | Paired differences over the same nights; percentile bootstrap, 10,000 resamples of nights |
| Non-inferior / better | Upper bound of (A − B) below +δ / below 0; a CI containing 0 means "cannot tell" |
| Dominance | A dominates B if A is non-inferior on all three measures and better on at least one |
| Power | 10-night L6 pilot outside the main 30 (R0 vs R3(2)); 30 nights if the expected half-width ≤ 0.7 δ, otherwise 60; if 60 still misses, the pair is reported as underpowered |
| Multiplicity | Only H1–H3 are confirmatory, at 98.3% intervals (Bonferroni over three); everything else is exploratory at 95% |
| Single score | None: no loss L or weight λ; the frontier and the dominance rule are reported |

The primary measure moved from 15 to 20 min, and the dominance rule was rewritten as one sentence, before any 20-minute outcome or dominance result under the new wording had been computed (D-50 approval and amendment 1).

**The rehearsal (D-58).** `src/sim/intervals.py` applies these criteria to the 180 saved L5 runs, with no new simulation (`outputs/sim/batch_L5_v1/intervals/intervals.md`). The 15-min reach recounted from each run's outcomes matches the saved metrics on all 180 runs, and t-intervals computed independently agree with the bootstrap to 0.1 pp. SIMULATED, two vans, placeholder patience:

| Rule vs R0 (A − R0; negative = better) | Not reached in 20 min, pp | P90 wait, min | Lyft bookings per night |
|---|---|---|---|
| R1(10) | −5.6 [−8.5, −2.6] | −2.8 [−4.8, −1.0] | +5.9 [+5.4, +6.5] |
| R1(15) | −1.3 [−3.1, +0.4] | −0.9 [−2.3, +0.5] | +3.1 [+2.6, +3.6] |
| R1u(10) | −0.5 [−1.4, +0.2] | −0.6 [−1.5, +0.0] | +0.2 [+0.1, +0.4] |
| R2(15) | −22.3 [−25.6, −18.9] | −6.9 [−9.0, −4.8] | +9.3 [+8.5, +10.2] |
| R3(2) | −23.1 [−26.5, −19.6] | −7.4 [−9.8, −5.2] | +10.5 [+9.8, +11.1] |

- **No rule dominates another** under the approved rule, at 20 or at 15 min. Every transfer rule serves riders at least as well as R0 and books more Lyft rides; the six rules form a trade-off, not a ranking.
- **Noise:** at 30 nights the half-width meets the 0.7 δ target for 1 of 15 pairs on each outcome. On L5 one request is 3.6 pp of a night, so this does not set the L6 night count; the L6 pilot does.
- **Sensitivity of the bookings margin:** at 1 per 100 instead of 2, no dominance result changes; only R1u(10)'s status as "no worse than R0 on all three" is lost.

**What this does not show.** It is a check that the machinery works and a description of L5 noise. It ranks no rule for the study and says nothing about the real service.

### 7d. M4: the L6 nights (D-59; 10 Nov 2026)
Source: `research_notes/m4_l6_build_2026-11-10.md`.

**Fixed before building.** The recipe approved with D-59 (team, 10 Nov): 5 constant vans (D-36), the volume rule of D-35, the sixth van on the same requests (D-37), 30 replicates per cell, frozen with content hashes. Seeds are `SeedSequence(20261020, spawn_key=(6, pattern, replicate, component))`; the fleet size is not in the key.

| Cell | Nights | Requests per night (18:00 / 19:00 / 20:00) | Vans |
|---|---|---|---|
| base_5 | r00–r29 | 64 / 50 / 54 = 168 | 5 |
| base_6 | r00–r29 | the **same** requests and hidden traits as base_5 | 6 |
| high_5 (ρ × 1.3) | r00–r29 | 83 / 66 / 70 = 219 | 5 |

- **Checks: all five pass** (hour counts, draws against the recipe, byte-for-byte rebuild, pairing, map). Hashes are in `data/scenarios/v2/FROZEN_v2_L6.json`; the digest of the sorted map is `b5088e58…`. `FROZEN_v2.json` (L1–L5) is unchanged.
- **One recorded deviation in the draws:** base origin zone Z03 is 3.0 standard errors below its expected share (5.6% vs 6.7%); the overall χ² (p ≈ 0.15) does not flag it. It is recorded, not corrected.
- **Later additions by the same builder:** fresh nights r30–r59 (base_5 and high_5) for M5d and the M7 power pilot (`m5d_preregistration_2026-11.md`).
- **What this does not show:** 168 is a DERIVED, provisional workload, not April demand (D-36); hidden traits are ASSUMED placeholders; the checks compare the nights with the recipe, not with April. Base and high nights with the same number are different nights (D-49): no comparison is paired across patterns.

### 7e. M5: C against a greedy baseline, and two faster versions of C (D-60 to D-64; 10–21 Nov 2026)
**Why M5 was widened.** v1.7 planned M5 as a compute benchmark only. The instructor's open question (proposal feedback, point 2) was whether the MILP beats something simpler. D-60 (team, 10 Nov) added a greedy baseline **G**: cheapest insertion on arrival, never reassigning, using C's own route evaluator (model_design §6.1). G has no K cap and refuses R2/R3, since it gives pending requests no ETA. An independent review found one defect that handicapped G (same-epoch re-solve, 22 of 177 cases) and it was fixed before any comparison (`m5_greedy_build_2026-11-10.md`).

All M5 runs use the **first hour** of L6 nights (requests before 19:00, vans on duty until the backlog is done). Primary measure throughout: share of all requests not reached within 20 min (D-50).

| Step | Fixed before running | What ran | Headline | Reading under the frozen rule |
|---|---|---|---|---|
| **M5a** compute (`m5a_compute_2026-11-10.md`) | Gate approved with D-60; blind rule (no rider outcome read) | C, R0, base_5 r00–r02, each twice | Median night **3.6 min**; 0 of 388 epochs at the node limit; repeats byte-identical | Gate passed: M5b with 30 nights |
| M5a addendum (11 Nov) | Compute only, blind | C, high_5 r00–r02 | 2.2 / 4.4 / 2.1 h per night, up to 5.0 GB | Run order and stopping rule set from compute alone (D-61, approved 11 Nov) |
| **M5b** C vs G (`m5b_preview_2026-11-16.md`) | `m5_preregistration_2026-11.md`, FROZEN 11 Nov (sha `ed2e7d71c937…`) | 300 runs, five cells, 30 nights each (cell 3: 26, D-62) | Cell 1 (base, 5 vans, R0): C − G **−6.35 pp [−8.65, −4.17]** (95%) | **C better** |
| **M5c** C-F vs C (`m5c_results_2026-11-17.md`) | `m5c_preregistration_2026-11.md`, FROZEN 17 Nov (sha `3c8dee4b42f8…`) | C-F (drop order of riders aboard fixed), 60 runs, against saved C runs | High load: C-F − C **+2.08 pp [+0.50, +3.78]** (95%), 29 nights; median 15.2 min per night against a 15-min gate | Gate failed; inconclusive. **Keep C as tested** |
| Diagnostic (`m5c_diagnostic_results_2026-11-18.md`) | Plan written before the run; exploratory, no decision rests on it | Re-plans of C's saved M5b runs | Re-plans with a van carrying 6+ parties: 11% of re-plans, 65% of C's time, 15% of the objective gap | Suggested C-S6, tested on fresh nights |
| **M5d** C-S6 vs C (`m5d_results_2026-11-21.md`) | `m5d_preregistration_2026-11.md`, FROZEN 18 Nov (sha `cda1b43885d2…`); fresh nights r30–r59 because the threshold was chosen on r00–r29 | C, C-S6 (fixed order only in vans with 6+ parties) and G, 180 runs | High load: C-S6 − C **+0.12 pp [−0.68, +0.92]** (95%), 30 nights; median 38.2 min per night (C 58.0) | Gate failed; non-inferior. **Validated safety valve; D-51 scope unchanged** |

**M5b by cell** (C − G, pp not reached within 20 min, 95%; only cell 1 is the test, the rest are descriptive):

| Cell | Nights | C | G | C − G |
|---|---|---|---|---|
| 1 base, 5 vans (primary) | 30 | 22.3% | 28.7% | −6.35 [−8.65, −4.17] |
| 2 base, 6 vans | 30 | 13.3% | 17.4% | −4.17 [−5.68, −2.71] |
| 5 base, 5 vans, R1(10) | 30 | 22.6% | 28.3% | −5.68 [−7.45, −3.96] |
| 4a C re-plan 60 s vs cell 1's G | 30 | 22.4% | 28.7% | −6.30 [−8.59, −4.11] |
| 4b C re-plan 300 s vs cell 1's G | 30 | 22.2% | 28.7% | −6.46 [−8.75, −4.22] |
| 3 high load, 5 vans | 26 (r00–r25, D-62) | 33.8% | 46.2% | −12.47 [−14.78, −10.10] |

**What M5 adds, in plain words.**
- On the first-hour peak of derived five-van nights, re-planning all open work together (C) reaches about 6 pp more requests within 20 min than insertion that never revisits a decision (G). The gap looks larger when each van is busier: about 4 pp at 6 vans, 6 pp at 5, 12 pp at high load. The cells are not compared formally (D-49). An exploratory paired check on the same 30 evenings (26 Nov) gives gap(5 vans) − gap(6 vans) = −2.19 pp [−4.53, +0.21], so the step from 6 to 5 vans is not shown; the high-load row uses other evenings, and its interval does not overlap the base row's. On fresh nights (M5d, descriptive) C − G is −7.60 pp [−8.85, −6.30] at base and −10.72 pp [−12.73, −8.80] at high load.
- Exact reordering of aboard riders' drop-offs buys about 1–2 pp of riders (M5c). Most of C's gain comes from re-planning all open work together: C-F still beats G by −9.51 pp [−11.97, −7.10] at high load and −5.31 pp [−7.29, −3.39] at base (descriptive).
- C's run time grows steeply with riders aboard, not with the MILP: candidate generation is 97–99.7% of solve time (M5a). One high-load first hour took 23.3 h (`m5b_run_record_2026-11.md`). Neither faster variant met the 15-min gate at high load, and neither gate was reinterpreted.
- The re-plan interval (cell 4) barely matters because C also re-plans at every event; the timer only adds re-plans with no new information.
- **Check failure handled before analysis (D-62, approved 15 Nov).** M5b high_5 C r26 failed the guardrail-attribution check. It was diagnosed as a defect in the check, not the simulator; the frozen rule was kept, and cell 3 uses r00–r25.

**What M5 does not show.** Whole-evening results; anything about the real TransLoc dispatcher (which also re-optimizes, so G is not the status quo); that C is optimal over a night; that C is affordable at high load over a full evening; whether 6 is the best C-S6 threshold. Levels (22% vs 29%) rest on ASSUMED patience, presence and Lyft delay; the paired difference is the claim.

### 7f. M6: one full base evening, timed (runs 21 Nov; note 24 Nov 2026)
Source: `research_notes/m6_results_2026-11-24.md`. Serves D-51 confirmation item 3 (approved 27 Nov).

**Fixed before running.** `m6_plan_2026-11.md`, FROZEN 19 Nov (sha `0da910b3a7e3…`), with a sizing rule: if C's median full evening is ≤ 30 min, a full-evening M7 grid is affordable before 1 Dec.

**What ran.** 10 runs: C and G × base_5 r00–r04, full evening (168 requests), R0, fingerprint `1f318cef8ad4`.

| | Median per full evening | Max | Peak memory | Re-plans per evening |
|---|---|---|---|---|
| C | **8.5 min** | 17.9 min | 1.10 GB | 307–325 |
| G | < 1 s | < 1 s | 0.11 GB | 320–339 |

- Every C re-plan was proven optimal over its candidate set (1,591 of 1,591). The median is under 30 min, so the frozen rule reads "a full-evening M7 grid is affordable".
- **Outcomes, descriptive only (5 nights, no interval, not a test):** C reached more riders within 20 min than G on all five evenings, by 4–14 points (r00: 19.6% not reached under C, 33.9% under G). This is consistent with M5b but is not evidence; M5b is the evidence.
- **One failed check (C, r02).** Rider R046 was 196 s over the guardrail against a 193-s allowance. After a van no-show, no drop order kept both riders aboard within the guardrail (196 against 321 passenger-seconds over); the Ψ penalty chose the smaller total, as designed. This is a limit of the check's attribution, not a dispatch defect.
- **What this does not show:** high-load full evenings (not run, compute); anything about the Lyft rules (R0 only).

### 7g. M7: the Lyft-rule grid on full base evenings (D-65, approved 27 Nov; 24 Nov 2026)
Source: `research_notes/m7_results_2026-11-24.md` and `m7_run_record_2026-11.md`.

**Fixed before running.** `preregistration_v2.md` and `m7_plan_2026-11.md`, both FROZEN 24 Nov (sha `34cf70eaab70…` and `52237b996987…`), before the power pilot. The plan implements the D-50 criteria unchanged and states its deviations in advance: **base pattern only**; H1 (burst), H2 (far-trip) and H4 (C against T) not tested, because those patterns and T were never built; no calibration, so levels stay on placeholders. H3 is operationalised as the mean over the five transfer rules of |A − R0| at 5 vans minus |A − R0| at 6 vans, on the primary share, at 98.3%.

**Power pilot.** R0 against R3(2), base_5 r30–r39: SD of the nightly difference 3.25 pp, expected 95% half-width at 30 nights **1.16 pp**, target 0.7 δ = 1.4 pp. So the grid uses 30 nights (r00–r29), mechanically.

**What ran.** 360 runs: 6 rules × 5 and 6 vans × r00–r29, full evenings, C as tested in M5b, 8 h 06 min of wall time. No crash; 5 runs failed the guardrail-attribution check, all matching the pattern frozen in plan §3c, so their nights are kept; a strict version drops nights r00, r02 and r04 (27 nights).

**H3, the one confirmatory test (98.3%).**

| | Contrast (pp) | Interval | Reading |
|---|---|---|---|
| All 30 nights | **+2.74** | [+2.12, +3.42] | **H3 supported**: with a sixth van, the Lyft rules matter less |
| Strict (27 nights) | +2.86 | [+2.20, +3.58] | supported |

**Five vans, each rule against R0** (rule minus R0, 95%; negative = fewer riders missed):

| Rule | Not reached within 20 min, % | Primary share − R0, pp | Lyft bookings per 100 |
|---|---|---|---|
| R0 | 23.8 | (reference) | 0.0 |
| R1(15) | 22.4 | −1.4 [−2.2, −0.7] | 1.9 |
| R1(10) | 22.4 | −1.4 [−2.6, −0.2] | 7.6 |
| R1u(10) | 23.8 | identical to R0 (never fires) | 0.0 |
| R2(15) | 17.5 | −6.3 [−7.6, −5.1] | 8.8 |
| R3(2) | 15.6 | −8.2 [−9.6, −6.8] | 12.1 |

- **Dominance (frozen rule, δ_B = 2; δ_B = 1 as sensitivity): no rule dominates another at 5 vans.** All six lie on the frontier. Each step R0 → R1(15) → R2(15) → R3(2) buys service with Lyft bookings. R2(15) misses 4.8 pp [3.8, 5.9] fewer riders than R1(10) at almost the same bookings, but its extra +1.2 [+0.3, +2.2] bookings per 100 reach just past the 2-per-100 margin, so it does not formally dominate.
- **R1u(10) made 0 transfers on all 30 nights at both fleet sizes.** C puts every waiting request into some van's plan within a few minutes, so "no van assigned for 10 min" never holds. This is a finding about the rule (as on L4 in M2), not a fault in the run.
- **Six vans (descriptive against R0):** R3(2) misses 1.8 pp [1.0, 2.6] fewer riders for 3.4 more bookings per 100; R2(15) 0.9 pp [0.2, 1.7] for 2.2; the R1 rules are within the 2-pp margin. The sixth van alone (R0) lowers the share not reached from 23.8% to 14.2%, more than any rule does at five vans.
- **The dominance rule has no tie clause.** At 6 vans, practically tied rules can each be non-inferior to the other on all three measures and better on one, so each "dominates" the other (R0 and R1(15); R1(15) and R1u(10); at δ_B = 2 also R2(15) and R3(2)). The frozen nondominated list is therefore empty. The code applies the rule exactly as written; the gap is in the wording. Reading a mutual pair as a tie is **exploratory and would be a post-hoc amendment**; the 5-van results do not depend on it (§9).
- **Transferred riders often still go unreached.** Across the grid 28–47% of transferred riders cancel before the Lyft arrives, highest for R1(10) at five vans; this rests on ASSUMED patience, lag and Lyft delay (exploratory, descriptive).
- **Exploratory reading, not a test:** transferring by predicted wait (R2, R3) gets more for each booking than transferring by elapsed wait (R1), matching the M2 mechanism that an elapsed-time rule can send a rider to Lyft whose van was about to arrive.

**What M7 does not show.** Burst, far-trip or high-load results (H1, H2) or H4; calibrated levels; the real TransLoc dispatcher; money (D-45); a recommended rule (the frontier is reported, with no single score).

### 7h. M8: sensitivity of the five-van results (D-66, approved 27 Nov; 26 Nov 2026)
Source: `research_notes/m8_results_2026-11-26.md` and `m8_run_record_2026-11.md`.

**What kind of result.** A **sensitivity analysis, not a test.** The plan (`m8_plan_2026-11.md`, FROZEN 25 Nov, sha `d9f3a4bb5ad4…`) was frozen before any run but written after the M7 results were seen, in answer to Prof. Kearsley's review of 25 Nov. The settings are plausible ranges, not estimates. Two readings were fixed in advance: **(a)** every transfer rule that fires reaches more riders than R0 (95% upper bound below 0); **(b)** the point estimate of gain per booking of both R2(15) and R3(2) exceeds R1(10)'s.

**What ran.** Six one-at-a-time settings around the M7 base, each scaled from every rider's frozen draw (common random numbers): patience × 2/3 and × 3/2 (median 12 / 27 min); Lyft delay × 2/3 and × 3/2 (median 5.3 / 12 min); acceptance p_c = 0.8 and 0.6. R0 and four transfer rules (R1u(10) dropped: it never fires), 5 vans, r00–r29, C as in M7; the base and the R0 runs of the Lyft and acceptance settings are reused from M7. 780 runs, no crash; 26 failed the guardrail-attribution check, all matching the M7 §3c pattern; the strict version uses 19 nights.

**Each rule against R0** (not reached within 20 min, pp, 95%; negative is better):

| Setting | R1(10) | R1(15) | R2(15) | R3(2) | Reading (a) |
|---|---|---|---|---|---|
| base (M7) | −1.4 [−2.6, −0.2] | −1.4 [−2.2, −0.7] | −6.3 [−7.6, −5.1] | −8.2 [−9.6, −6.8] | holds |
| patience × 2/3 | +0.2 [−0.6, +1.1] | +0.1 [−0.4, +0.7] | −3.2 [−4.4, −2.1] | −4.6 [−5.6, −3.5] | no (R1 rules) |
| patience × 3/2 | −3.4 [−4.7, −2.1] | −1.6 [−2.4, −0.8] | −8.9 [−10.1, −7.7] | −11.0 [−12.4, −9.6] | holds |
| Lyft delay × 2/3 | −3.3 [−4.4, −2.2] | −1.5 [−2.4, −0.8] | −7.4 [−8.8, −6.1] | −9.4 [−10.9, −8.0] | holds |
| Lyft delay × 3/2 | −0.0 [−1.1, +1.2] | −1.4 [−2.2, −0.6] | −4.5 [−5.7, −3.3] | −5.8 [−7.0, −4.6] | no (R1(10)) |
| acceptance 80% | −0.8 [−2.0, +0.5] | −1.0 [−1.6, −0.4] | −5.0 [−6.3, −3.7] | −6.5 [−7.9, −5.1] | no (R1(10)) |
| acceptance 60% | −0.7 [−1.7, +0.5] | −0.6 [−1.3, +0.0] | −4.3 [−5.7, −2.9] | −6.0 [−7.2, −4.8] | no (both R1) |

- **R2(15) and R3(2) reach more riders than R0 in every setting** (all 95% upper bounds below 0, in the main and the strict version). Reading (a) as frozen holds in 3 of 7 settings, and every failure is an R1 rule.
- **Patience moves the effect most** (shift from base for R3(2): +3.6 [+2.1, +5.1] pp with impatient riders, −2.8 [−4.1, −1.4] with patient ones), then Lyft delay (−1.2 / +2.4), then acceptance (+1.7 / +2.2). Every shift is in the expected direction.
- **Reading (b) holds in all 7 settings.** It compares against R1(10) only, as frozen. R1(15) books rarely, so its gain per booking is often as high as R2(15)'s, on few bookings and with wide intervals; the report should not claim that R2/R3 beat R1(15) per booking.
- **Mechanism (descriptive).** An elapsed-wait rule transfers riders who have already waited 10 or 15 min, so a slower Lyft or a less patient rider means most of its transfers arrive too late: the mean share of R1(10) transfers who cancel before the Lyft arrives is 49% at base, 66% with impatient riders and 60% with slow Lyft, against 30%, 40% and 41% for R3(2).

**What M8 does not show.** Calibrated values; joint changes; busy, far-trip or high-load nights; six vans; real Lyft behaviour; any recommendation. The level of the gain (5–11 points for R3(2)) depends on the assumptions; the ranking R3(2) ≥ R2(15) > R1 rules held in every setting tried.

### 7i. M9: three exploratory follow-ups of the Lyft-rule findings (D-67, approved 27 Nov; 26–27 Nov 2026)
Source: `research_notes/m9_results_2026-11-27.md` and `m9_run_record_2026-11.md`; compute from `docs/presentations/final/tests_and_compute.md` §3a.

**What kind of result.** **Exploratory, not a test.** The user asked for three follow-ups on 26 Nov, after the first drafts of the final report and deck. The plan (`m9_plan_2026-11.md`, FROZEN 26 Nov, sha `0ca50c1a6a65…`) was frozen before any M9 run but written after the M7 and M8 results were seen. There is no confirmatory test and no multiplicity adjustment. Every reading below is exploratory, and none is a recommendation.

**What ran.** 540 new runs on the L6 base nights r00–r29, full evenings (168 requests), fingerprint `1f318cef8ad4`, from 26 Nov 23:46 to 27 Nov 03:25 ET at 8 workers, well before the 29 Nov 12:00 cutoff (about 28 CPU-hours; G under 1 min in all). The C runs they are compared with are the M7 and M8 runs, reused, not re-run. Intervals: paired percentile bootstrap over nights, 95%, 10,000 resamples, seed 20261110, as in M7 and M8. No crash.

| Part | Question | What ran | Nights used / strict |
|---|---|---|---|
| **G** | Does "act on the predicted wait" depend on C? What is re-planning worth in Lyft bookings? | G with R0, R1(10), R1(15), R2(15), R3(2), at 5 and 6 vans: 300 runs. C counterparts: the M7 runs | 30 / 27 |
| **J** | All three behaviour assumptions worse at once | C, 5 vans, the four transfer rules under patience × 2/3 (median 12 min), Lyft delay × 3/2 (median 12 min) and acceptance 60% together, scaled from each rider's frozen draws: 120 runs. R0 is the M8 patience × 2/3 run, since Lyft delay and acceptance cannot change R0 | 30 / 28 |
| **S** | How much does the threshold matter? | C, 5 vans, base setting, R2(10), R2(20), R3(0), R3(5), defined exactly as R2(15) and R3(2): 120 runs. R0, R2(15) and R3(2) are the M7 runs | 29 / 26 (r18 dropped) |

**How G is paired with the predicted-wait rules (D-67).** The frozen engine refuses G with R2 or R3 (D-60), because G gives a pending request no tentative ETA. Under G a request is pending only when no van has a feasible insertion for it. Under C such a request also has no tentative ETA, so the rule reads it as infinitely late under both dispatchers. Requests G has placed carry their plan ETA, as under C. So the rules read the same kind of board under both. The runner `sim.m9` builds the engine with C's constructor and then installs G's solver at run time (a runtime wrapper); no fingerprinted file is edited. One test shows that G with R0 and with R1(10) gives byte-identical event logs with and without the wrapper; another shows that the frozen engine still refuses G with R2. **D-67 overrides D-60's restriction for M9 only.** Before the runs, `tests/test_m9.py` had 11 tests and the full suite passed (322 tests).

**Part G: the rules under greedy** (not reached within 20 min, pp, 95%; negative is better). G3 is the rule's effect under G minus its effect under C; G4 is G with the rule against C with no Lyft rule.

| Fleet | Rule | Effect under G vs G with R0 | Bookings per 100 | Gain per booking | G3: G minus C | G4: G + rule minus C with R0 |
|---|---|---|---|---|---|---|
| 5 | R1(10) | −3.7 [−5.1, −2.2] | 10.7 | 0.35 [0.22, 0.47] | −2.3 [−4.0, −0.6] | +2.9 [+1.5, +4.4] |
| 5 | R1(15) | −1.3 [−2.8, +0.1] | 4.6 | 0.28 [−0.03, 0.62] | +0.1 [−1.5, +1.7] | +5.4 [+4.0, +6.8] |
| 5 | R2(15) | **−11.5 [−13.0, −9.8]** | 11.4 | 1.01 [0.90, 1.12] | −5.2 [−7.2, −3.3] | **−4.8 [−6.2, −3.5]** |
| 5 | R3(2) | **−13.7 [−15.5, −11.9]** | 14.1 | 0.97 [0.86, 1.08] | −5.5 [−7.7, −3.3] | **−7.0 [−8.3, −5.9]** |
| 5 | R0 | | 0 | | | +6.7 [+4.8, +8.6] |
| 6 | R1(10) | −0.5 [−1.4, +0.2] | 3.4 | 0.16 [−0.07, 0.40] | −0.9 [−2.0, +0.3] | +2.8 [+1.9, +3.8] |
| 6 | R1(15) | +0.1 [−0.7, +0.8] | 0.8 | −0.12 [−1.04, 0.89] | −0.0 [−0.8, +0.8] | +3.5 [+2.4, +4.6] |
| 6 | R2(15) | −2.6 [−3.7, −1.5] | 3.7 | 0.69 [0.41, 0.97] | −1.6 [−3.1, −0.3] | +0.8 [+0.1, +1.6] |
| 6 | R3(2) | −4.2 [−5.4, −2.9] | 6.2 | 0.67 [0.48, 0.88] | −2.4 [−3.9, −1.1] | −0.8 [−1.7, +0.1] |
| 6 | R0 | | 0 | | | +3.4 [+2.3, +4.6] |

- **G1 holds.** At 5 vans under G, R2(15) and R3(2) each reach more riders than G with R0 (upper bounds −9.8 and −11.9). The strict version (27 nights) agrees.
- **G2 holds.** At 5 vans under G, the gain per booking is 1.01 for R2(15) and 0.97 for R3(2), against 0.35 for R1(10). The strict version agrees.
- **G3 (dispatcher × rule).** The predicted-wait rules gain about 5 pp more under G than under C at 5 vans (intervals exclude 0), and about 2 pp more at 6 vans. R1(10) also gains more under G (−2.3). The note's reading: greedy leaves more riders stranded, so a rule that spots them early has more to fix.
- **G4 (re-planning in Lyft bookings).** At 5 vans, G with no Lyft is 6.7 pp worse than C with no Lyft. G with R2(15) (11.4 bookings per 100) and G with R3(2) (14.1) both match C alone, with upper bounds below 0; the cheapest matching rule is R2(15), at 11.4 bookings per 100 requests. Neither R1 rule matches C alone, although R1(10) books nearly as much (10.7). At 6 vans no rule under G matches C alone in the main version; G with R3(2) comes closest (−0.8, upper bound +0.08), and its strict upper bound is −0.00, a borderline match.
- **Means at 5 vans (descriptive):** not reached 23.8% for C with no Lyft, 30.5% for G with no Lyft, 19.0% for G with R2(15), 16.8% for G with R3(2) at 14.1 bookings per 100, and 15.6% for C with R3(2) at 12.1. C with the same rule stays ahead, with fewer bookings (not tested).
- **What G4 does not say.** It prices re-planning in Lyft bookings on this one measure. It is not a cost comparison (D-45), and G is a baseline, not TransLoc.

**Part J: everything worse at once** (C, 5 vans; R0 mean 28.9% not reached, against 23.8% at base):

| Rule | Effect vs R0 | Shift from base | Bookings per 100 | Gain per booking | Cancel after transfer (%) |
|---|---|---|---|---|---|
| R1(10) | +0.7 [−0.1, +1.5] | +2.1 [+0.8, +3.5] | 2.3 | −0.30 [−0.68, 0.03] | 79.0 |
| R1(15) | +0.2 [−0.5, +0.8] | +1.6 [+0.5, +2.7] | 0.4 | −0.40 [−2.21, 1.17] | 85.7 |
| R2(15) | −0.8 [−1.7, +0.1] | +5.5 [+4.1, +6.9] | 3.7 | 0.21 [−0.04, 0.46] | 69.2 |
| R3(2) | **−1.0 [−2.0, −0.06]** | +7.1 [+5.6, +8.6] | 6.1 | 0.17 [0.01, 0.33] | 64.4 |

- **J1 holds for R3(2) only, and only just** (upper bound −0.06). In the strict version (28 nights) its upper bound is +0.02, so J1 does not hold there. **J1 does not hold for R2(15)** (upper bound +0.14). The elapsed-wait rules' point estimates are slightly worse than no Lyft (+0.7 and +0.2; both intervals contain 0).
- **Against one assumption at a time (M8).** M8's worst single setting left R3(2) at −4.6 (impatient riders); the three together leave −1.0. The joint shift for R3(2), +7.1, is close to and slightly below the sum of M8's three single shifts (+3.6 + 2.4 + 2.2 = +8.2), so the three assumptions act roughly additively, and together they remove most of a −8.2 effect.
- **Why.** Impatient riders give the rules less time, a slow Lyft arrives after more of them have left, and fewer riders accept the offer. 64 to 86% of transferred riders cancel before the Lyft arrives (mean over nights, as in M8), against about 30% at base.
- **Reading.** The predicted-wait rules still tie or slightly beat no Lyft, while the elapsed-wait rules do not, so the ranking of the two families survives. The size of the Lyft benefit depends on these three behaviours together, and none of them is calibrated.

**Part S: the threshold sweep** (C, 5 vans, base setting, 29 nights; R2(15) and R3(2) differ slightly from M7 because r18 is out):

| Rule | Not reached (%) | Bookings per 100 | Effect vs R0 | Gain per booking |
|---|---|---|---|---|
| R0 | 23.7 | 0 | | |
| R2(20) | 19.9 | 3.8 | −3.8 [−5.0, −2.7] | 1.01 [0.78, 1.25] |
| R2(15) | 17.6 | 8.8 | −6.2 [−7.4, −4.9] | 0.70 [0.58, 0.82] |
| R2(10) | 14.7 | 17.7 | −9.1 [−10.5, −7.7] | 0.52 [0.45, 0.58] |
| R3(5) | 18.2 | 6.3 | −5.5 [−6.8, −4.2] | 0.88 [0.71, 1.04] |
| R3(2) | 15.7 | 12.0 | −8.0 [−9.5, −6.6] | 0.67 [0.57, 0.77] |
| R3(0) | 14.5 | 15.8 | −9.2 [−10.8, −7.7] | 0.58 [0.49, 0.68] |

| Step between adjacent thresholds | Change in not reached | Change in bookings per 100 | Extra riders reached per extra booking |
|---|---|---|---|
| R2(20) → R2(15) | −2.3 [−3.1, −1.6] | +5.0 [+4.2, +5.9] | 0.47 |
| R2(15) → R2(10) | −2.9 [−3.6, −2.3] | +8.8 [+8.0, +9.7] | 0.33 |
| R3(5) → R3(2) | −2.5 [−3.2, −1.9] | +5.7 [+5.0, +6.4] | 0.44 |
| R3(2) → R3(0) | −1.2 [−2.2, −0.3] | +3.8 [+2.6, +5.0] | 0.32 |

- **Monotone, with diminishing returns.** Every step down reaches more riders and books more Lyft rides; the extra riders reached per extra booking fall from about 0.45 to about 0.33 per step. In the strict version (26 nights) the step R3(2) → R3(0) is −0.9 [−1.8, +0.05], so it is not clearly better.
- **The two families trace about the same curve.** At similar booking levels R3 reaches slightly more riders than R2 (R3(5) 18.2% at 6.3 bookings; R2(15) 17.6% at 8.8), but the difference is small and was not tested.
- **The frozen thresholds were not special.** R2(15) and R3(2) sit in the middle of their curves; nothing in M9 marks them as optimal. No threshold is best on both counts, so choosing one is a cost decision for the office, which the study does not model (D-45).

**Failed checks.** 535 runs passed every check. Five failed one check, all the guardrail-attribution check: J R1(15) r29 and R2(15) r22; S R2(20) r02, R2(20) r18 and R3(5) r00. `sim.m7_explain` explains four of them as the known pattern (an unavoidable excess after a van no-show). **One is not explained** (S, R2(20), r18): 289 s over against an unavoidable minimum of 258 s, with 2 riders aboard, so 31 s beyond what any drop order had to give. It is the first unexplained case since the M7 §3c rule was written, and it was not investigated further. Under plan §5 night r18 is dropped from part S (29 nights); parts G and J keep all 30. The strict versions drop every night with any failed check, including those in the reused M7 and M8 runs (G 27, J 28, S 26 nights); the two strict differences are stated above (J1 for R3(2); the last R3 step).
- **Analysis-code fix after the freeze.** The first comparison, run when part G had finished, stopped with an error in part S because the set of runs a night needs was built from the rows present; it now comes from the plan, as plan §5 says, with a new test (12 tests in `tests/test_m9.py`). Part G's needed set was already complete, so its numbers do not depend on the fix.

**What M9 does not show.** A test of anything (it is exploratory, after M7 and M8 were seen); TransLoc's dispatcher (G is a baseline); busy, far-trip or high-load nights; six vans for parts J and S; calibrated rider behaviour; costs (D-45); any recommendation or best threshold.

---

## 8. Where the study stands, and what remains
**All planned compute is done.** M4–M9 ran between 10 and 27 Nov under plans frozen before each run; M9 was an exploratory follow-up requested on 26 Nov. No further simulation is planned before the final presentation on 1 Dec. The team approved the D-51 confirmation and D-63 to D-67 on 27 Nov; what remains is reporting and the few items still open (§9).

### The result in five sentences (for reports; levels rest on ASSUMED inputs)
1. **Dispatcher:** on first-hour five-van base nights, C reaches 6.35 pp [4.17, 8.65] more requests within 20 min than a greedy baseline that never revisits a decision (M5b, frozen test); C is not a model of the TransLoc dispatcher.
2. **Lyft rules, five vans:** no rule dominates another; the rules form a trade-off between riders reached and Lyft bookings, from R0 to R3(2) (−8.2 pp [−9.6, −6.8] for 12.1 bookings per 100) (M7, frozen criteria).
3. **Sixth van:** with six vans the Lyft rules matter less (H3, +2.74 pp [+2.12, +3.42], 98.3%), and the sixth van alone does more than any rule at five vans (descriptive).
4. **Sensitivity:** the predicted-wait rules R2(15) and R3(2) beat R0 in every setting tried; the elapsed-wait rules R1(10) and R1(15) do not; rider patience moves the size of the gain most (M8, not a test).
5. **Follow-ups (M9, exploratory):** the predicted-wait finding holds under the greedy dispatcher G too, where those rules help more (R3(2) −13.7 pp [−15.5, −11.9] at 5 vans) and greedy plus R2(15) matches C with no Lyft at 11.4 bookings per 100 requests; with impatient riders, a slow Lyft and 60% acceptance together the Lyft gain nearly vanishes (R3(2) −1.0 pp [−2.0, −0.06], R2(15) a tie); and lower thresholds reach more riders at a falling rate per booking, so the threshold is a cost dial the office sets, not one the model settles (D-45).

### What remains before 1 Dec
| Item | Note |
|---|---|
| Team decisions | D-51 confirmation and D-63 to D-67 approved 27 Nov; the tie clause and the D-52 review stay open (§9) |
| Final report and presentation | Fold M9 in (under way); use the five sentences above with their intervals; label every M9 reading exploratory; say "levels rest on ASSUMED patience, presence and Lyft delay" beside every level; say that 168 is a derived workload |
| Wording carried from the result notes (proposed in M7 §8) | R1u(10) "never fires under an optimising dispatcher" (report it, do not drop it); Lyft cancellations after transfer rest on assumed patience and Lyft delay, said in the same sentence as any Lyft-rule statement (M7 §8) |
| M5b final analysis at the 28 Nov cutoff | Uses the same nights as the 16 Nov preview (every M5b run had finished by 15 Nov) |
| Wording carried from the M9 note (§6) | The optimizer is worth about 11 Lyft bookings per 100 requests at 5 vans on this measure (not a cost); one assumption at a time the predicted-wait rules hold, all three bad together the Lyft benefit nearly vanishes; thresholds are a cost dial. Name the one unexplained failed check (M9 S r18) among the limitations |

### Not done, and stated as limits (future work)
Calibration of patience, presence and Lyft delay; the burst and far-trip patterns (H1, H2); high-load full evenings (compute); heuristic T (H4) and hindsight H; a time budget per re-plan as the next design for C's compute tail (M5c diagnostic); a full joint (factorial) sensitivity beyond M9's single joint-worst setting, and joint or threshold sensitivity at 6 vans; the Lyft rules under G on busy nights; the cause of the unexplained M9 check failure; the L7 taper and shift ends.

### The dispatcher decision (D-51)
C, the restricted route-selection MILP, is the dispatcher held fixed in M6–M8 and in M9 parts J and S, exactly as tested in M5b (K = 3, exact reordering, `fix_existing_drop_order` off, pending price A, node budget 100,000). Its confirmation, scoped to the base pattern at 5 and 6 vans, was proposed on 16 Nov and **approved by the team on 27 Nov** (conveyed by the user). For M9 only, D-67 paired G with the predicted-wait rules through a runtime wrapper (§7i); that is a comparison baseline, not a change to the held-fixed dispatcher. T stays a contingency, **never a runtime fallback**. Solve-status handling is unchanged (D-52 amendments 2–3): a solve with no incumbent (`failed`) executes committed work only; one that reaches the node budget executes its best incumbent, labelled `feasible_unproven`; a HiGHS error, an infeasible model or the wall-clock safety stop ends the run with an error.

### How to inspect the results
From `src`, with the project Python (`../.venv/bin/python`). Outputs are git-ignored; the result notes hold copies of every figure quoted here.

| Milestone | Command | Output |
|---|---|---|
| M1, M2 (L4) | `python -m sim.run --level L4 --rule R0`; `python -m sim.m2_report` after running the six rules | `outputs/sim/L4_<rule>/`, `outputs/sim/m2_L4_report.md` |
| M3 (L5) | `python -m sim.batch summary && python -m sim.tradeoff && python -m sim.intervals` | `outputs/sim/batch_L5_v1/` |
| M5b, M5c, M5d | `python -m sim.m5 m5b compare --analysis preview`; `python -m sim.m5 m5c compare`; `python -m sim.m5 m5d compare` | `outputs/sim/m5/` |
| M6 | `python -m sim.m6 report` | `outputs/sim/m6/report.md` |
| M7 | `python -m sim.m7 compare --explained '<list in m7_run_record_2026-11.md>'` | `outputs/sim/m7/` |
| M8 | `python -m sim.m8 compare --explained "$(cat ../outputs/sim/m8/explained.json)"` | `outputs/sim/m8/` |
| M9 | `python -m sim.m9 compare --explained "$(cat ../outputs/sim/m9/explained.json)"` | `outputs/sim/m9/comparison_m9.md` and CSVs |

Tests: `.venv/bin/python -m pytest -q` from the repository root.

### Milestones
| Milestone | Adds | State |
|---|---|---|
| M0–M1 | Referee; C on L4 under R0 | Done 22 Oct (§7) |
| M2 | The Lyft rules all evening with C on L4 | Done 22 Oct (§7, D-55) |
| M3 | L5, 30 nights × 6 rules; paired intervals | Done 22 Oct and 10 Nov (§7a–§7c, D-58) |
| M4 | L6 nights: base, base with a sixth van, high load | Done 10 Nov (§7d, D-59) |
| M5 | Compute of C; C vs G; C-F and C-S6 against C | Done 10–21 Nov (§7e, D-60 to D-64) |
| M6 | One full base evening, timed | Done 21 Nov (§7f) |
| M7 | Lyft-rule grid, base pattern, 5 and 6 vans | Done 24 Nov (§7g, D-65 approved 27 Nov) |
| M8 | Sensitivity to patience, Lyft delay and acceptance | Done 26 Nov (§7h, D-66 approved 27 Nov) |
| M9 | Exploratory follow-ups: rules under G, everything worse at once, threshold sweep | Done 27 Nov (§7i, D-67 approved 27 Nov) |

---

## 9. Open decisions for the team
A D-number records a decision only when the decision log says "Approved". Running a plan or recording its outcome is not approval.

**Approved by the team on 27 Nov 2026** (team sign-off, conveyed by the user; recorded in v1.9):

| Decision | What was approved |
|---|---|
| **D-51 confirmation** | C, exactly as tested in M5b, is the held-fixed dispatcher, scoped to the base pattern at 5 and 6 vans; high-load full evenings are reported as a compute limitation; wording: C beats a simple never-reassigning insertion baseline on first-hour derived nights, and is not a model of the TransLoc dispatcher. D-51 (update) is no longer only provisional |
| **D-63** (M5c) | The outcome as recorded: C-F failed the compute gate and was inconclusive on riders, so C is kept as tested |
| **D-64** (M5d) | The outcome as recorded: C-S6 is a validated safety valve (non-inferior, still too slow at high load); the D-51 scope is unchanged |
| **D-65** (M7) | M7 as run, with the deviations stated before any run (base pattern only; H1, H2, H4 and calibration not done) |
| **D-66** (M8) | The M8 record; reading (a) reported as frozen ("every rule"), with the per-rule table |
| **D-67** (M9) | The three exploratory follow-ups as run, including the runtime wrapper that pairs G with R2/R3 for M9 only (overriding D-60's restriction there) |

**Still open:**

| # | Decision | What is proposed | Status in the decision log |
|---|---|---|---|
| 1 | **Tie clause in the dominance rule** (M7 results §4, §8) | Add, for example: "if A dominates B and B dominates A, they are equivalent within the margins". Adopting it now is a post-hoc amendment and must be labelled as one; the 5-van results do not depend on it | **Open**; raised in D-65's recorded outcome, no separate row; not part of the 27 Nov approvals |
| 2 | Review of the provisional D-52 settings (K = 3, Ψ, solver budget, tie rule) and of the proposed conventions D-46, D-47(2), D-48 | Unchanged since v1.7 | Provisional / proposed |
| 3 | Later, not before 1 Dec: the dashboard status mapping that pins p ≈ 8.9% (Appendix C), and calibration targets | Unchanged since v1.7 | Open |

**Settled in v1.8 and earlier:** the bookings margin δ_B = 2 per 100 requests (D-50 amendment 2, approved 10 Nov); the L6 builder (D-59, approved 10 Nov); M5 widened to C vs G (D-60, approved 10 Nov); the M5b run order and stopping rule (D-61, approved by the user 11 Nov); keeping the frozen check rule after the r26 failure (D-62, approved by the user 15 Nov); D-53 (A, provisionally), the L5 pilot settings (D-56), D-50 with amendment 1, the midterm timing and the curb-wait convention (D-54).

---

# Appendices

## A. Reconciliation register (21 Oct 2026)
**Classes:** **R** = resolved in the documents; **B** = transparent base assumption; **S** = deferred sensitivity; **X** = genuine implementation blocker.

| Issue | Class | Resolution | Where |
|---|---|---|---|
| Financial modelling | R | Removed; operational counts only; standard vs XL; no offer stage at p_c = 1 | D-45 |
| Travel multiplier applied twice | R | One base t₀; m_v and m_L each once; generator rounding | D-47; spec §17.1 |
| False pending claim | R | Corrected; cap relative to the previous plan; single-insertion coverage; tentative ETA; pending reason logged | D-47 |
| Guardrail hard vs penalised | R | No new or increased violation; Ψ only for unavoidable ones | D-47 |
| M, Ψ, gap values | X (small) | Gap 0 relative, small absolute; M and Ψ set and recorded at first MILP build, before comparisons | D-47 |
| Latency | R | Zero simulated latency; deterministic budgets | D-46 |
| Same-second event order | R | Class order 10–90; one epoch per second | D-46; spec §17.3 |
| Transfer commitment and the lag | R | Leave van planning at the decision; `xfer_hold`; cancel in the lag gives no booking | D-46; spec §17.5 |
| Commitment timing | R | At departure | D-46 |
| Backlog completion vs L5 shift end | R | Closing rule; L5 `avail_end_s` read as the window end; g = 0 | D-46 |
| `lyft_failed` missing | R | Added (sensitivity only, f = 0) | spec §5 |
| No-show denominators | R | 4.7% of all requests vs ≈ 8.9% per arrival under the mapping | D-48; App. C |
| Frozen 0.047 fields | R | Errata; the simulator must not read them | D-48; spec §17.7 |
| Shared presence draw | B | One U_r, one p for every mode, time-independent | D-48 |
| Separate van / Lyft / XL presence | S | Deferred | D-48 |
| Presence depending on wait (silent abandonment) | S | Deferred | D-42 |
| Service targets | R | April-era wording 15/20/20 kept distinct from the live 20/25/25 reading; no inferred policy | D-49 |
| Statistical language | R | Non-inferiority margins; "CI contains 0" is not "not worse"; dominance = non-inferior on all three and better on one; bookings margin 2 per 100 requests | D-50, amendments 1–2 |
| Survivor-biased primary metric | R | Share not reached within 20 min (15 min as sensitivity), counting every request | D-50 approval |
| Cross-pattern pairing | R | Not paired; H2 marked unpaired | D-49 |
| Illustrative range | R | ~150–260; 29 days, not 30 | D-49 |
| 50–75% rider share of "Canceled" | B | Sensitivity range, not exhaustive | D-39, D-49 |
| Hourly chart read by request hour | B | Transparent assumption | D-49 |
| Unused frozen columns | R | `lyft_noshow_u`, `eta_noise` kept for compatibility; no regeneration | D-41; spec §17.7 |
| Notation collision (L_r) | R | Guardrail renamed G_r; Lyft delay λ_r | model_design v0.2 |
| Dispatcher algorithm | R | C provisionally selected, conditional on M5 (21 Oct) | D-51 update |
| Pending price defers long waiters | R (provisional) | A approved provisionally and made the default (22 Oct) | D-53 approval; trail §11 |
| Lyft rules interacting with C all evening | R | Implemented and verified on L4 (M2) | D-55 |
| Curb-wait planning view | R | Possible boarding at expiry, planning only | D-54 |
| Candidate rule, K, M, Ψ, solver budget, ties | R (provisional) | Fixed before any comparison | D-52 and amendments |
| L4 counts in the phase log ("28" / "32") | R | Correct figure: 22 transfer decisions (4 XL) and 4 declines | phase3 log, 21 Oct |

## B. Volume arithmetic
- R/C = 50,297 ÷ 24,095 = 2.087. Requests here are Completed + Canceled + No-show, with Denied read as 0.
- For each clock hour h: ρ_h = (C_h / 30) × R/C ÷ V_h, which gives 12.85 / 10.10 / 10.71.
- With 5 vans each hour: 64.25 / 50.50 / 53.55, which sums to 168.3. Largest-remainder rounding:
  - round the total to 168;
  - floor each hour to 64 / 50 / 53;
  - give the last unit to the hour with the largest fraction (0.55), so **64 / 50 / 54**.
- **Sensitivity (illustrative):**
  - if Homewood had 20–35% fewer vehicles than "All services", ρ rises by 1/0.8 to 1/0.65, giving ≈ 210–260;
  - ~10% rebookings would lower the count to ≈ 150;
  - the 29-day chart moves ρ by about ±3%.

## C. No-show identification
**The mapping assumed:**
- Completed = van-completed;
- "No Show" is recorded only after a real van arrival;
- Lyft hand-offs are recorded as "Canceled".

**Arithmetic:**
- Van arrivals ≈ completed + no-shows = 24,095 + 2,359 = 26,454.
- So p ≈ 2,359 / 26,454 ≈ **8.9%** per van arrival.
- Under the same mapping, 2,359 / 50,297 ≈ **4.7%** of all requests.

The arithmetic is exact; the uncertainty is entirely in the mapping. If some Lyft no-shows were recorded as "No Show", or some completed rides were Lyft trips, p moves. Patience is not identified by these numbers.

## D. Feasibility: what is known and what a benchmark must measure
**Known:**
- matrix sizes: 188 points (v2) and 302 points (dispersed);
- 168 requests and 5 vans in the demonstration;
- the 120-s tick, i.e. 90 ticks over three hours plus event epochs, before the backlog;
- HiGHS available, MIT licence, deterministic with `threads=1` and a fixed seed.

**Estimates only:** per-epoch solve times and night totals in `compute_feasibility.md`.

**The M5 benchmark must measure** (measured in M5a on 10 Nov, with a high-load probe on 11 Nov; results in §7e and `research_notes/m5a_compute_2026-11-10.md`):
- epochs per night;
- open requests and candidates per van per epoch;
- MILP rows, columns and non-zeros;
- solve time (median, P99, max);
- the share of epochs that hit the node limit or end with a non-zero gap;
- total wall time and peak memory per night;
- determinism (identical event logs on repeat runs);
- whether raising the candidate cap changes any plan (a coverage check).

## E. Document map and cross-references
| Document | Version | Status after this review |
|---|---|---|
| `decision_log.md` | through D-67 | D-45–D-51 added (21 Oct); D-59–D-62 approved (10–15 Nov); D-51 confirmation and D-63–D-67 proposed (16–26 Nov) and approved 27 Nov; D-44 financial part and trail §10 superseded; D-41 simplified |
| `scenario_spec.md` | v0.9 | Targets row and pre-registration pointer updated for D-50 (v0.8 archived) |
| `model_design.md` | v0.6 draft | Pending price A approved; Lyft module as implemented (v0.5 archived) |
| `preregistration_v2.md` | FROZEN 24 Nov | D-50 approval and amendments 1–2; frozen before the M7 power pilot; applied in M7 for the base pattern only |
| `research_review.md` | v1.0 | Annotated in place |
| `src/sim/` | M0–M9 | Event engine, dispatcher C, Lyft rules all evening, runner, reports, batch (`batch.py`), trade-off (`tradeoff.py`), paired intervals (`intervals.py`); greedy G (`greedy.py`); runners `m5.py`, `m6.py`, `m7.py`, `m8.py`, `m9.py` (M9's runtime wrapper and sweep rules live there; no fingerprinted file edited); fingerprint `1f318cef8ad4` from M5d on |
| `research_notes/m4_*` to `m9_*` | 10–27 Nov | M4–M9 plans, preregistrations, run records and results (§7d–§7i) |
| `docs/presentations/midterm/` | draft v0.1 | Midterm deck, speaking script, slide explanations, figure and number scripts |
| `research_notes/m1_math_review_2026-10-21.md` | — | Independent math review of C |
| `methodology_pdf/` | for v1.9 | Explanatory companion PDF (not authoritative) |
| `team_config.v2.json` | v2.1 | `simultaneous_event_order` superseded by spec §17.3 (not edited) |
| `compute_feasibility.md` | v0.1 | Environment section stale; estimates unverified (not edited) |
| `research_notes/design_review_*_2026-10-21.md` | — | The three review notes behind this document |

## F. Alignment with the project compass
No compass file exists. The draft discussed earlier states the question as "…at what resource **cost**…". Under D-45 that should read "**resource use** (Lyft bookings, van-km)". Otherwise the draft matches this document: the question, the scope (Homewood + Peabody, no East Baltimore, no stop experiment), and the scenario-blueprint-first sequencing. No compass was created.
