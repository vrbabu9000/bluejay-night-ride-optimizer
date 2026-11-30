# Sources for every number in the final report (draft 5, 30 Nov 2026)

Each row maps the numbers in one part of `BlueJayNightRide_Final.tex` to the note (and section) they were copied from. Paths are relative to the repository root. `notes/` means `docs/technical/research_notes/`. Nothing in the report was computed for the report except what `make_report_figures.py` recomputes and asserts (Figures 6 to 13) and one exploratory number added in draft 2 (the 5-vs-6-van gap difference, Section 6.1 below).

## Abstract and Section 1 (Introduction)
| Number | Source |
|---|---|
| 47% Canceled, 50,297 requests, 24.5% Lyft share, P90 ride 23.9 min, longest direct drive 13.6 min (24.5% and 23.9 are DERIVED: `docs/evidence/briefs/p10_vanlyft.md` "Summary numbers"; `docs/evidence/briefs/p12_ride.md` line 28, 23.9 = mean of the daily P90s) | midterm report Table 4 and §3 (`docs/report/midterm/BlueJayNightRide_Midterm.tex`), from `docs/presentations/midterm/v0.4/derived/numbers.json` |
| Daily P90 wait 16.9–21.2 min, mean 18.2 | `docs/evidence/briefs/p11_wait.md` (summary, line "daily P90 averages ≈ 18.2 min (16.9–21.2)") |
| Research question wording | `docs/technical/decision_log.md` D-26 |
| Instructor's question | `docs/proposal/feedback_proposal_kearsley.md` (verbatim comment) |
| −6.35 pp [−8.65, −4.17]; ~4 pp six vans; ~12 pp busy | `notes/m5b_preview_2026-11-16.md` (primary result; all cells) |
| 23.8% → 15.6%, −8.2 [−9.6, −6.8], 12.1 bookings per 100 | `notes/m7_results_2026-11-24.md` §2 |
| "within about two points" at six vans | `notes/m7_results_2026-11-24.md` §4; `docs/presentations/final/figure_notes.md` Figure D |
| 168 / 219 requests, 90 evenings | `notes/m4_l6_build_2026-11-10.md` |
| Takeaway: 14.2% (6 vans, R0) vs 15.6% (5 vans, R3(2)), means, no interval | `notes/m7_results_2026-11-24.md` §2, §4 |

## Section 2 (Table 1, feedback)
| Number | Source |
|---|---|
| −6.35 pp; 3.5 fewer Lyft per 100 under R1(10) | `notes/m5b_preview_2026-11-16.md` (cell 5 secondary) |
| 4 / 6 / 12 pp; 60/120/300 s | `notes/m5b_preview_2026-11-16.md` (all cells; "how to read it") |
| 1–2 pp for exact reordering; most of gain from re-planning | `notes/m5c_results_2026-11-17.md` ("how to read it") |
| 4.8 pp more riders, R2(15) vs R1(10) | `notes/m7_results_2026-11-24.md` §2 |
| Midterm review points (intervals, equal budget); attributed in draft 2 to an AI agent in the instructor's role | `docs/report/midterm/reviews/professor_review.md` header; `docs/ai_use_log.md` row 2026-11-02 ("simulated Prof. Kearsley / OR referee") |
| Row 2: "every tested condition", 5–6 vans, load ×1.0–1.3; −2.19 [−4.53, +0.21] | as Section 6.1 below |
| 25 Nov asks | `output/email/2026-11-25_kearsley_review/reply_draft.md`; `notes/m8_plan_2026-11.md` ("Why") |

## Section 3 (Data and synthetic evenings)
| Number | Source |
|---|---|
| Table 2 (April aggregates), 214 of 215, 188 places, 16 zones, OSRM × 1.2 | midterm report §3, Table 4 |
| 12.85 / 10.10 / 10.71; 64.25 / 50.50 / 53.55 → 64/50/54 = 168; 150–260 range | midterm report §4.1; `notes/m4_l6_build_2026-11-10.md` check 1 |
| Busy ×1.3 → 83/66/70 = 219; sixth van same requests | `notes/m4_l6_build_2026-11-10.md` (table; check 4); decision log D-37 |
| Distance prior rate 0.1/min, IPF | midterm report §4.3 |
| Party shares 73/18/5.5/2.5/1, mean 1.405; Weibull 1.5 median 18; 8.9% (2,359 / 26,454); lognormal median 8, P90 15; lag 2 min; acceptance 1.0 | midterm report §4.4–4.6 and Table 6; `data/scenarios/v2/L6/base_5/r00/scenario.json` (params); `notes/m5_preregistration_2026-11.md` §1 (lag 120 s, consent 1.0, presence 0.089) |
| r00–r29, r30–r59; seeds; hashes | `notes/m4_l6_build_2026-11-10.md`; `notes/m5d_results_2026-11-21.md` |
| Patience median 1,077 / 1,084 s vs 1,080 | `notes/m4_l6_build_2026-11-10.md` check 2 |
| 14 seats, vans on duty until backlog done | `scenario.json` (capacity 14; closing rule D-36) |

## Section 4 (Simulator, dispatchers, rules)
| Number | Source |
|---|---|
| Formulation (1), cost (2), φ slopes 1/2.5/5/10/20, β 0.5, γ 0.1, Ψ 1000, guardrail max(25, 2T+5), pending price A, M | `docs/technical/model_design.md` §3.3, §3.5, §4.1–4.3; midterm report §5.1 and Appendix B |
| Re-plan every 120 s and at events | `model_design.md` §3.1; `notes/m5_preregistration_2026-11.md` §1 |
| K = 3; K = 4 changed 1 of 8 plans, 2.1 points, 15–25× slower | `notes/m5a_compute_2026-11-10.md` (K = 4 coverage) |
| Greedy G definition, no K cap, refuses R2/R3 | `notes/m5_greedy_build_2026-11-10.md`; `model_design.md` §6.1 |
| C-F, C-S6 definitions | decision log D-63, D-64; `notes/m5c_results_2026-11-17.md`; `notes/m5d_results_2026-11-21.md` |
| Rule definitions (Table 4) | midterm report Table 9; `docs/technical/preregistration_v2.md` §2 |
| Predicted wait of a pending request = tentative ETA (cheapest feasible single insertion, outside the solver) | `docs/technical/model_design.md` lines 141, 201 |
| Solve time not simulated (plan takes effect when computed) | decision log D-46; `docs/technical/scenario_spec.md` §17 |
| C-S6 new code fingerprint `1f318cef8ad4`; C-F fingerprint unchanged | decision log D-63, D-64 |

## Section 5 (How the results were judged)
| Number | Source |
|---|---|
| 20-min primary, chosen 10 Nov before 20-min outcomes; 15 min sensitivity | decision log D-50 (approval) |
| 10,000 resamples, seed 20261110, percentile, paired | `notes/m5_preregistration_2026-11.md` §4; `notes/m7_plan_2026-11.md` §4 |
| δ = 2 pp, 1 min; δ_B = 2 per 100; dominance rule | `preregistration_v2.md` §4; decision log D-50 amendments 1–2 |
| Runner refuses unless FROZEN; SHA-256 in manifests | `notes/m5_preregistration_2026-11.md` (status line); `notes/m7_plan_2026-11.md` (status line) |
| M5b order (draft 2): runs began 11 Nov 02:41 ET; frozen prereg committed in `e84f73b` at 10:00 ET; SHA-256 `ed2e7d71c937…` in all 300 M5b manifests, identical to the committed file | `notes/m5b_run_record_2026-11.md` ("Runs"); `outputs/sim/m5/m5b/run_log.jsonl`; run manifests (`prereg_sha256`); read-only `git log`; `reviews/fact_check.md` row 1; `reviews/fix_list.md` (facts). Draft 1's claim "committed to git before its first run" was false and is removed |
| Disclosure of outcomes already seen: M8 plan yes; M7 plan and prereg v2 no | `notes/m8_plan_2026-11.md` ("Written"); `notes/m7_plan_2026-11.md`; `preregistration_v2.md`; `reviews/fact_check.md` row 10 |
| Decision status (draft 3): D-50, D-60–D-62 approved as made; D-51 (confirmation) and D-63–D-67 approved by the team 27 Nov, after their studies ran | `docs/technical/decision_log.md` (status columns, "Approved 27 Nov 2026 (team sign-off, conveyed by the user)"); `docs/presentations/final/tests_and_compute.md` (status line) |
| M7 per-rule effects are pre-specified estimates; H3 the only confirmatory test | `reviews/fix_list.md` item 9; `notes/m7_plan_2026-11.md` §2 |
| M5a gates | decision log D-60; `notes/m5a_compute_2026-11-10.md` (gate table) |
| r26 failure, frozen rule, deviation | decision log D-62; `notes/m5b_preview_2026-11-16.md` |
| Guardrail-attribution failures, strict version | `notes/m7_results_2026-11-24.md` §7; `notes/m8_results_2026-11-26.md`; `notes/m6_results_2026-11-24.md` §2 |
| Power pilot: half-width 1.16 ≤ 1.4, 30 nights | `notes/m7_run_record_2026-11.md` (power pilot) |
| 98.3% kept for H3 | `notes/m7_plan_2026-11.md` §2 |
| 292,181 combinations; hand-computed to the second | midterm report §7 |
| 290 tests (18 Nov) | `docs/ai_use_log.md`, 2026-11-18 row |
| Table 5 run counts | the M5a–M8 notes (180 M5d runs; 360 M7; 780 M8) |

## Section 6 (Results)
| Subsection | Numbers | Source |
|---|---|---|
| 6.1 | 22.3% vs 28.7%; −6.35 [−8.65, −4.17]; worse on 2 of 30 | `notes/m5b_preview_2026-11-16.md` primary |
| 6.1 | 27 / 1 / 2 nights | `docs/presentations/final/figure_notes.md` Figure B; asserted in `make_report_figures.py` |
| 6.1 | −4.17, −12.47, −11.89 [−14.22, −9.48], −5.68 [−7.45, −3.96], −3.5 [−5.05, −1.93], −6.30, −6.46, 235–237, 276, 54 | `notes/m5b_preview_2026-11-16.md` (cells; deviation; secondary; how to read it) |
| 6.1 | −2.86 [−3.87, −1.96]; +0.07 [−0.24, +0.41]; −0.18 [−0.28, −0.08]; −2.73 [−3.73, −1.77] | `notes/m5b_preview_2026-11-16.md` secondary, cell 1 |
| 6.1 | −7.60 [−8.85, −6.30]; −10.72 [−12.73, −8.80] | `notes/m5d_results_2026-11-21.md` ("C still beats greedy") |
| 6.1 | 5 full evenings, 4–14 points | `notes/m6_results_2026-11-24.md` §3 |
| 6.1 | 5 vs 6 vans, gap at 5 minus gap at 6 = −2.19 pp [−4.53, +0.21] (exploratory, same 30 evenings) | computed 26 Nov 2026 by the main session from `outputs/sim/m5/m5b/comparison_preview_per_night.csv` with `sim.m5.paired_bootstrap`; recorded in `reviews/fix_list.md` |
| 6.1 | Busy row's interval does not overlap the base row's (descriptive) | `notes/m5b_preview_2026-11-16.md` cells (−12.47 [−14.78, −10.10] vs −6.35 [−8.65, −4.17]) |
| 6.2 | 3.6 min; MILP 0.01 s; 97%; 0.2 s vs 385 s; 23.3 h | `notes/m5a_compute_2026-11-10.md` (measures; addendum); `notes/m5d_run_record_2026-11.md` (r03 23.3 h) |
| 6.2 | 8.5 min (max 17.9) | `notes/m6_results_2026-11-24.md` §1 |
| 6.2 | busy first-hour median 60.6 min | `figure_notes.md` Figure C; asserted in `make_report_figures.py` |
| 6.2 | C-F on riders: frozen reading "inconclusive at this scale" | `notes/m5c_results_2026-11-17.md` ("Result against the frozen criteria") |
| 6.2 | 15.2 min; +2.08 [+0.50, +3.78] (29); −9.51 [−11.97, −7.10] | `notes/m5c_results_2026-11-17.md` |
| 6.2 | 11% / 65% / 15% | `notes/m5c_diagnostic_results_2026-11-18.md` finding 2 |
| 6.2 | +0.12 [−0.68, +0.92]; 6.4 h → 2.1 h; 38.2 min | `notes/m5d_results_2026-11-21.md` |
| 6.3 | Table 6, −8.2 [−9.6, −6.8], −6.3 [−7.6, −5.1], −1.4 [−2.2, −0.7], −1.4 [−2.6, −0.2], −11.9 [−13.8, −10.0], 4.8 [3.8, 5.9], +1.2 [+0.3, +2.2] | `notes/m7_results_2026-11-24.md` §2, §4 |
| 6.3 | 28–47%, 47%; traced night 19 / 8 / 1 / 10 | `notes/m7_results_2026-11-24.md` §6 |
| 6.3 | H3 +2.74 [+2.12, +3.42]; strict +2.86 [+2.20, +3.58]; +5.93, +4.48 | `notes/m7_results_2026-11-24.md` §1 |
| 6.3 | 23.8 → 14.2; 1.8 [1.0, 2.6]; 0.9 [0.2, 1.7] | `notes/m7_results_2026-11-24.md` §4–5 |
| 6.3 | R1u(10) made no transfers on the M7 evenings; mutual dominance | `notes/m7_results_2026-11-24.md` §3, §4 |
| 6.3 | R1u(10) fired 8 times on 6 of 30 nights in the midterm pilot (burst) | `docs/presentations/midterm/slide_explanations.md` line 377 |
| 6.3 | R1(10) "four times the bookings" (7.6 / 1.9) | `notes/m7_results_2026-11-24.md` §2 (arithmetic) |
| 6.3 | 6 vans R0 14.2% vs 5 vans R3(2) 15.6% (means, descriptive) | `notes/m7_results_2026-11-24.md` §2, §4 |
| 6.4 | settings ×2/3, ×3/2, 12/27, 5.3/12, 80/60%; 780 runs | `notes/m8_plan_2026-11.md` §2; `notes/m8_results_2026-11-26.md` header |
| 6.4 | 4.6, 11.0, 5.8, 6.0; 3 of 7; 7 of 7; ±3, −1.2/+2.4, +1.7/+2.2; 56–74% (mean over evenings of each evening's share) | `notes/m8_results_2026-11-26.md` §1–5 |
| 6.4 | R1(15) upper bound below 0 in 5 of 7 settings; R1(10) in 3 of 7; 28 effect intervals; predicted-wait upper bounds ≤ −2.1 | `notes/m8_results_2026-11-26.md` §2 table (Table 9 here) |

## Sections 7–9, Appendix
| Part | Source |
|---|---|
| 7: C-F lost by 0.2 min (15.2 vs 15) | `notes/m5c_results_2026-11-17.md` |
| 7: H1, H2, H4 not tested; burst/far-trip not built; calibration not done | `notes/m7_plan_2026-11.md` §2 |
| 7: guardrail-attribution diagnosis | `notes/m6_results_2026-11-24.md` §2 |
| 8: limitations | `notes/m7_results_2026-11-24.md` §9; `notes/m8_results_2026-11-26.md` §7 |
| 8 (draft 2): solve time not simulated; 8.5 min, 385 s with 7 aboard, 60.6 min, 23.3 h | D-46; `scenario_spec.md` §17; `notes/m6_results_2026-11-24.md` §1; `docs/presentations/final/design_decisions.md` §4; `notes/m5a_compute_2026-11-10.md`; `figure_notes.md` Figure C |
| 8 (draft 2): Lyft supply unlimited, delay independent of load; p_c = 1; K = 3 checked on 8 epochs; M8 no multiplicity control | `docs/technical/scenario_spec.md` §4 table ("Dispatcher capacity: Unlimited") and line 90 (Lyft randomness is a policy-independent scenario input); `notes/m5_preregistration_2026-11.md` §1; `notes/m5a_compute_2026-11-10.md` ("K = 4 coverage"); `notes/m8_plan_2026-11.md` |
| 8 (draft 2): R4(14, 6) not modelled | decision log P-13; `docs/evidence/context/shuttle_manager_rules_2026-09.md` §4–5 |
| App. A | midterm report Appendix B; `notes/m5a_compute_2026-11-10.md` (candidate count formula, 988) |
| App. B | midterm report Appendix C |
| App. C (midterm pilot) | midterm report Table 11 and §8; `docs/report/midterm/reviews/professor_review.md` |
| App. D (compute table) | `notes/m5a_compute_2026-11-10.md`; `figure_notes.md` Figure C (60.6 min); `notes/m5c_results_2026-11-17.md`; `notes/m5d_results_2026-11-21.md`; `notes/m6_results_2026-11-24.md` §1; `notes/m7_results_2026-11-24.md` §7; `notes/m8_results_2026-11-26.md` §6 |
| App. E (Tables 9–11) | `notes/m8_results_2026-11-26.md` §2, §4, §5 |
| AI disclosure | `docs/ai_use_log.md`; midterm report AI-use section (tools). Draft 2: the log has no Codex entry (`[team to confirm Codex use]`); AI drafted the M5c/M5d criteria, made the M7 design and scope cuts and chose the M8 ranges (log rows 2026-11-17, -18, -24, -25); the report is an AI first draft (row 2026-11-26) |

## Figures
| Figure | Made by | Data and checks |
|---|---|---|
| 1 `d_system`, 5 `d_transfer` | `fig_diagrams.py` (copied unchanged from the midterm) | diagrams |
| 2 `c_volume`, 3 `c_assumed`, 4 `c_phi` | `fig_charts.py` (copied unchanged from the midterm) | `docs/technical/methodology_pdf/make_figures.py` data |
| 6–10 (A–E) | `make_report_figures.py` | same data files and assertions as `docs/presentations/final/make_result_figures.py`; additionally asserts the four Figure C compute medians (60.6, 15.2, 38.2 min; 0.24 s) |

Note (26 Nov, late): `m8_results_2026-11-26.md` §5 was clarified by another session: its table is the mean over nights of each night's share, while M7 §6 pools riders across nights (47% vs 49% for R1(10) at base). Section 6.3 and Table 11 now say which definition each uses.

## Draft 3 additions (27 Nov 2026)
`m9/` below means `notes/m9_results_2026-11-27.md`; `tc` means `docs/presentations/final/tests_and_compute.md`.

| Where | Numbers | Source |
|---|---|---|
| Abstract, §1, Table 1, §6.5, §9 | G + R2(15) vs C-R0 −4.8 [−6.2, −3.5] at 11.4 bookings per 100; "about 11 bookings per 100"; no rule matches at 6 vans | m9/ §2a (G4 column), §2b, §6 item 1 |
| Abstract, §1, §6.4, §8, §9 | joint worst: R3(2) −1.0 [−2.0, −0.06]; not in strict | m9/ §3 table and J1 bullet (strict +0.02) |
| Abstract | R1(10) loses its effect in 4 of 7 M8 settings, R1(15) in 2 | `notes/m8_results_2026-11-26.md` §2 (Table 12 here: upper bounds ≥ 0 for R1(10) under patience ×2/3, delay ×3/2, 80%, 60%; R1(15) under patience ×2/3, 60%) |
| Abstract, §6.4 | best rule from about 11 points to about 1 | Table 12 (R3(2) −11.0 patient); m9/ §3 (−1.0) |
| §4.2 | G with R2/R3 refused by frozen engine (D-60); wrapper (D-67); R0 and R1(10) runs identical with and without wrapper; infinitely late reading | `notes/m9_plan_2026-11.md` §2; `notes/m9_run_record_2026-11.md` ("Before the runs") |
| §5 | 322 tests on 26 Nov with the M9 runner; fingerprint unchanged | `notes/m9_run_record_2026-11.md` ("Before the runs") |
| §5 | M8 and M9 plans disclose outcomes already seen | `notes/m9_plan_2026-11.md` ("Written") |
| §5 | one unexplained failed check drops its evening (M9) | `notes/m9_plan_2026-11.md` §5; m9 run record |
| Table 5 | every row | tc §1; M5a busy probe 2.2 h, about 35×: `notes/m5a_compute_2026-11-10.md` addendum; other numbers as in draft 2 rows above and m9/ |
| §5 after Table 5 | patience 12–27 min, Lyft delay 5.3–12 min, acceptance 80/60% | tc §2; `notes/m8_plan_2026-11.md` §2 |
| §6.4 (M9-J) | 28.9% R0; R1(10) +0.7 [−0.1, +1.5]; R1(15) +0.2 [−0.5, +0.8]; R2(15) −0.8 [−1.7, +0.1]; 28 strict evenings; 64–86% cancel (mean over nights); about 30% at base; shift +7.1 [+5.6, +8.6]; +3.6 + 2.4 + 2.2 = +8.2 | m9/ §3 |
| §6.5, Table 7 | all G effects, bookings, G4 column; 1.01 / 0.97 / 0.35 gain per booking; G3 −5.2 [−7.2, −3.3], −5.5 [−7.7, −3.3]; about 2 pp at 6 vans; +6.7; 6-van G + R3(2) −0.8 [−1.7, +0.1], strict −0.00; means 15.6 / 12.1 and 16.8 / 14.1 | m9/ §2a, §2b, §2c |
| §6.5, Table 8 | sweep levels, bookings, effects, gains; 29 evenings (r18 out); steps 0.47, 0.33, 0.44, 0.32; strict 26 evenings, R3(2) → R3(0) −0.9 [−1.8, +0.05] | m9/ §4a, §4b |
| §6.5 | 540 runs | m9/ header |
| §6.2 (integrity) | about 2,250 runs: 9 + 300 + 60 + 180 + 10 + 380 + 780 + 540 = 2,259 (Table 10 rows); more than 340 CPU-h: 6 + 58 + 9 + 1 + 67 + 177 + 28 = 346 without M5d; 38 failed, 37 explained, 1 not | Table 10 and Table 11 (sources below) |
| App. D, Table 10 | M5a 9 runs, 3.6 min, 0 of 388, probe 2.2 h | `notes/m5a_compute_2026-11-10.md`; draft-2 Table 5 |
| App. D, Table 10 | M5b base 240 runs, about 6 CPU-h, 4 h, 1.6–8.0 min, max 45; busy 60 runs, about 58 CPU-h, 4 days, 60.6 min, 23.3 h, 6 GB, 2 at once | `notes/m5b_run_record_2026-11.md`; `notes/compute_constraints_2026-11-18.md` table (58.1 h); tc §3a; `figure_notes.md` Figure C (60.6) |
| App. D, Table 10 | M5c 60, about 9 CPU-h (8.0 + 1.0), 1.5 h, 15.2 (max 47.9) | `notes/compute_constraints_2026-11-18.md`; `notes/m5c_results_2026-11-17.md`; tc §3a |
| App. D, Table 10 | M5d 180, about 26 h, 58.0 / 38.2, 385.4 / 127.3 min, 4.0–5.9 GB | `notes/m5d_results_2026-11-21.md`; `notes/m5d_run_record_2026-11.md`; tc §3a |
| App. D, Table 10 | M6 10 runs, 18 min with 3 workers (09:13–09:31), 8.5 (max 17.9), 1,591 of 1,591 | `notes/m6_results_2026-11-24.md` header, §1 |
| App. D, Table 10 | M7 380 (20 pilot), 67 CPU-h, 8 h 06 min, R0 18.3 (max 61.1), R3(2) 3.8; 8-way about 3× slower | `notes/m7_results_2026-11-24.md` §7; `notes/m7_run_record_2026-11.md`; tc §3a (CPU-h) |
| App. D, Table 10 | M8 780, 177 CPU-h, 32 h incl. about 7 h sleep; R0 means 8.8 / 23.8 / 58.7 | `notes/m8_run_record_2026-11.md`; `notes/m8_results_2026-11-26.md` §6; tc §3a |
| App. D, Table 10 | M9 540, 28 CPU-h, 3 h 40 min; J medians 3.0–5.6 min; S medians 1.1–13.3, max 43 | `notes/m9_run_record_2026-11.md` (23:46 → 03:25); per-rule medians recomputed 27 Nov from `outputs/sim/m9/run_log.jsonl` (`wall_s`, sum 28.2 h), matching tc §3a |
| App. D text | 11% / 65%; 2.5× over the gate (38.2 / 15); lid sleep about 5.5 h, hibernation about 1.5 h; 3-day pause (D-61, D-62); 6 GB; one thread | `notes/m5c_diagnostic_results_2026-11-18.md`; `notes/m8_run_record_2026-11.md`; `notes/compute_constraints_2026-11-18.md`; tc §3b |
| App. D, Table 11 and text | failed-check counts 1 / 0 / 1 / 5 / 26 / 5, explained 1 / 1 / 5 / 26 / 4; strict 27 (M7), 19 (M8, 11 nights out), 27 / 28 / 26 (M9); 150 s + 13 s; 13 of 26 patient; r18 289 s vs 258 s, 31 s; two hypotheses untested | tc §3c; `notes/m5b_run_record_2026-11.md`; `notes/m6_results_2026-11-24.md` §2; `notes/m7_results_2026-11-24.md` §7; `notes/m8_run_record_2026-11.md`; `notes/m9_run_record_2026-11.md` |
| App. D | laptop: Apple M4, 16 GB | `notes/compute_constraints_2026-11-18.md` ("measured on one laptop") |
| AI disclosure | team used OpenAI Codex; log does not itemise Codex tasks | `docs/ai_use_log.md` row 2026-11-27 |
| AI disclosure | M9 design drafted by AI at a team member's request; D-63–D-67 approved 27 Nov | decision log D-67 ("designed by AI at the user's request") |

## Draft 4 changes (28 Nov 2026)
Draft 4 adds no new result. Every number below was already in draft 3 or comes from the notes named. `m9/` means `notes/m9_results_2026-11-27.md`.

| Where | Numbers | Source |
|---|---|---|
| Abstract | 6.35 pp fewer, interval 4.17 to 8.65 (the draft-3 interval −8.65 to −4.17 with the sign stated in words) | `notes/m5b_preview_2026-11-16.md` primary |
| Table 5, new row "M5d, C vs G" | base −7.60 [−8.85, −6.30]; busy −10.72 [−12.73, −8.80]; descriptive replication | `notes/m5d_results_2026-11-21.md` ("C still beats greedy on fresh nights") |
| §1 "ten tests" | the ten rows M5a, M5b, M5c, M5d, M6, M7, M8, M9-G, M9-J, M9-S of Table 5 | Table 5 |
| §5 hypotheses | four planned, H1 to H3 confirmatory at Bonferroni over three (98.3%), H4 robustness; H1 burst, H2 far-trip, H4 second dispatcher | `docs/technical/preregistration_v2.md` lines 51 to 57, 77; `notes/m7_plan_2026-11.md` §2 table |
| §6.3 H3 in words | 2.74 points | `notes/m7_results_2026-11-24.md` §1 |
| Figure 6 (A) caption, flipped | +4.17 [+2.71, +5.68], +6.35 [+4.17, +8.65], +12.47 [+10.10, +14.78] | `notes/m5b_preview_2026-11-16.md`; asserted in `make_report_figures.py` (sign flipped in the plot) |
| Figure 8 (C) caption, flipped | C-F −2.08 [−3.78, −0.50]; C-S6 −0.12 [−0.92, +0.68]; greedy −12.47 [−14.78, −10.10]; in-figure 15.2 min, 38.2 min, 61 min, −2.1, −0.1, −12.5 | `notes/m5c_results_2026-11-17.md`, `notes/m5d_results_2026-11-21.md`, `notes/m5b_preview_2026-11-16.md`; asserted |
| Figure 11 (G, new) | base 8.2 / 6.3 / 1.4 / 1.4; impatient 4.6 / 3.2 / −0.2 / −0.1; joint 1.0 [0.06, 2.0] / 0.8 / −0.7 / −0.2 (positive = better); strict lower bound −0.02 (= strict upper bound +0.02 of the effect); median patience 12 min, Lyft 12 min, 60% | `notes/m8_results_2026-11-26.md` §2; m9/ §3 (table and J1); `docs/presentations/final/figure_notes.md` Figure G; asserted in `make_report_figures.py` |
| Figure 12 (F, new) and caption | C 23.8 / 17.5 / 15.6 at 0 / 8.8 / 12.1; G 30.5 / 19.0 / 16.8 at 0 / 11.4 / 14.1; G + R1(10) 26.8 at 10.7 (the plot asserts 26.7, the mean 26.75 rounded down; the caption uses the note's 26.8) | m9/ §2c; `figure_notes.md` Figure F; asserted |
| §6.5 text | "cheapest tested rule ... 11.4 bookings ... not a break-even" (replaces "about 11 bookings"); R1(15) under G 4.6 bookings | m9/ §2a, §2b G4; `figure_notes.md` Figure F ("Revised 28 Nov") |
| Figure 13 (H, new) and caption | 23.7; 19.9 / 17.6 / 14.7 at 3.8 / 8.8 / 17.7; 18.2 / 15.7 / 14.5 at 6.3 / 12.0 / 15.8; 29 evenings; 17.5 and 15.6 (Table 6, 30 evenings) | m9/ §4a; `figure_notes.md` Figure H; asserted (within 0.05) |
| §6.5 two gain measures | average 1.01 (R2(20)) to 0.52 (R2(10)); step 0.47, 0.33, 0.44, 0.32 | m9/ §4a, §4b |
| Table 11 (was Table 8, moved to Appendix E) | as draft 3, plus the step column 0.47 / 0.33 / 0.44 / 0.32 | m9/ §4a, §4b |
| Figure 10 (E) | unchanged values; y-label now "More requests reached within 20 min than vans only (pp)" | as before |
| Appendix D, "Plans, code and approvals" | moved from §4.2 and §5 unchanged: 02:41 ET, `e84f73b`, 10:00 ET, `ed2e7d71c937…`, 300 manifests, `1f318cef8ad4` (M7, M8, M9 run under it), decision status | as draft 2/3 rows above; `notes/m7_results_2026-11-24.md`, `notes/m8_results_2026-11-26.md`, m9/ headers (fingerprint) |
| Table 8 (AI use) | "approved by the team (10 Nov)" for the primary measure and margins | decision log D-50 (approved 10 Nov); `preregistration_v2.md` line 74 |

## Draft 5 additions (30 Nov 2026): M10, the equal Lyft cap
| Number | Source |
|---|---|
| Pilot: cap 5 a night; R2(15) about 9 pp fewer than R1(10) (32.1% vs 41.1%) | `notes/miles_lyft_budget_results.md` (headline comparison) |
| Cap 11 per evening = 0.85 × 12.8 (R1(10) uncapped mean 12.77) | `notes/m10_plan_2026-11.md` §3 |
| 19.0% vs 22.0% not reached; −3.0 pp [−4.0, −2.0]; +0.5 [+0.1, +0.9] bookings per 100; dominates; strict 27 evenings −3.1 [−4.2, −2.0] | `notes/m10_results_2026-11-30.md` "Results"; `outputs/sim/m10/comparison_m10.md` |
| 49% vs 32% of transferred riders cancel before the Lyft arrives | `notes/m10_results_2026-11-30.md` "D1" |
| 9 of 9 event logs identical to M7; capping cost R2(15) 1.5 pp [0.7, 2.4] for 2.8 fewer bookings per 100; R1(10) −0.4 [−0.9, +0.1] | `notes/m10_results_2026-11-30.md` "Run record", "D1" |
| Table 5 row M10; Table 10 row (69 runs, 13 CPU-h = sum of run wall times in `outputs/sim/m10/run_log.jsonl`, 2 h 02 min elapsed: 08:11 to 08:55 and 11:24 to 12:42 ET; means 12.9 / 10.2 min); Table 11 row (4 failed, 4 explained) | `notes/m10_results_2026-11-30.md` "Run record"; `outputs/sim/m10/comparison_m10.md`; `outputs/sim/m10/explain_failures.json` |
| Fingerprint `d86a748df9bd`; D-68 proposed | `notes/m10_plan_2026-11.md` §4; `docs/technical/decision_log.md` D-68 |
