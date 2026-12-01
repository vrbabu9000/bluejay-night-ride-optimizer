# Revalidation of deck v0.6, scripts and reports (30 Nov 2026)

**Scope.** Every slide of `BlueJay_Final_draft_v0.6.pptx` (44 slides: on-slide text and speaker notes, read from the PPTX itself), the speaking script, the handbook (`slide_explanations.md`), the final report (draft 5), the midterm report, and the new work: M10 (Lyft cap on full evenings) and MP-1 (Miles's pilot follow-ups).

**In one paragraph.** The numbers tally. All 241 numbers on the slides and in the notes trace to their source notes, and the final report agrees with the deck on every headline number checked. The midterm report agrees with the final report on the April facts, the assumptions and the pilot. Slide 20's re-run reproduced Miles's means exactly, but its paired intervals show that the shaped cap is better only on the slowest waits, not on the main measure (see §3). Five wording errors were found on the slides; none changes a number. They are listed in §4 and are **not yet applied to the PPTX**: the deck is being re-edited by a teammate, and the PPTX was open in PowerPoint during the check. The report had one stale count, now fixed. The handbook now answers likely questions for every core slide that had none.

## 1. How it was checked
- **Slide text.** Extracted every `<a:t>` string and every notes page from the PPTX (not from the builder), slide by slide, and read it against its cited sources.
- **Numbers.** `check_numbers.py` updated for v0.6:
  - it reads `build_deck_v0.6.js`;
  - rows that cited the takeaways as slide 20 (v0.4 numbering) now say 22;
  - new rows cover slide 19 (M10: results note and `outputs/sim/m10/comparison_m10.md`) and slide 20 (MP-1: `miles_lyft_budget_results.md` and insight T07).
  - Result: **241 numbers, 0 not found in their source** (`numbers_check.md`).
- **Final report against the deck.** About 50 headline numbers from slides 2 to 22, checked one by one in `BlueJayNightRide_Final.tex`. All are present and agree. The greedy-alone level (30.5%) appears only in Figure F, and it equals 23.8 + 6.7.
- **Midterm against the final report.** Checked:
  - the April facts (50,297 requests; 23,843 canceled; 44,374 riders; 24.5% Lyft; 2,359 no-shows; 26,454 van arrivals; 8.9% per arrival; 4.7% of all requests; 24,095 completed);
  - the assumptions (Weibull patience, shape 1.5, median 18 min; Lyft lag 2 min, median 8 min, P90 15 min; party mean 1.405 against April's 1.386);
  - the pilot results in the final report's Appendix B (reach within 15 min 0.48 / 0.51 / 0.50 / 0.48 / 0.73 / 0.75; Lyft orders 0.0 / 5.9 / 3.1 / 0.2 / 9.3 / 10.5; R1u(10) identical to vans only on 24 of 30 nights, so it fired on 6).

  All agree.
- **New work against its sources.**
  - Slide 19 against the M10 outputs.
  - Slide 20's weekday caps recomputed by hand: 90 × rate / 10,821, where 10,821 = 4 × (393 + 309 + 496 + 412 + 229) + 5 × (378 + 315). The caps are Sun 2, Fri 4, others 3, and the 30 caps sum to 90.
  - M10's pilot ratio: 5 / 5.93 = 0.84 on the pilot; 11 / 12.77 = 0.86 on full evenings.
  - The Month90 vs flat-cap comparison re-run on the pilot (§3).

## 2. What tallies, by document
| Check | Result |
|---|---|
| Deck numbers vs results notes (241) | All found |
| Final report vs deck headlines | Agree |
| Midterm vs final (data, assumptions, pilot) | Agree |
| Slide 19 vs M10 outputs | Agree. One rounding fixed in the M10 note: uncapped R2(15) is 8.8 bookings per 100 (8.849), as in M7 and B10, not 8.9 |
| Slide 20 vs Miles's note | Agree; re-run in §3 |
| Script and handbook slide numbers (Q&A jump table) | Agree with v0.6 (B_k = 24 + k) |
| Report run totals vs deck | Agree ("about 2,250 runs, 38 failed" in both; M10 added as a separate clause in the report and now as a Q&A answer in the handbook) |

## 3. Slide 20 re-run (MP-1 Phase 5)
Re-ran Miles's Phase 5 on the pilot (L5, r00 to r29), using his own code (`src/sim/miles_lyft_budget.py`, unchanged): `R1(10)+B3` (a flat cap of 3 every night) and `R1(10)+Month90`. The caps were recomputed by the code and sum to 90. It took 60 runs and 27 min, and the outputs are in `outputs/sim/miles_lyft_budget_v1/` (gitignored). Paired bootstrap B 10,000, seed 20261110, as in his `compare`.

**Means reproduce his note exactly:** 42.4% against 42.3% not reached; 2.7 bookings each.

**Paired differences, Month90 minus flat:**
| Measure | Difference (95%) | Reading |
|---|---|---|
| Not reached in 20 min | −0.12 points [−0.60, +0.36] | Interval includes 0: **not better** |
| Not reached in 15 min | −0.12 [−0.48, +0.24] | Not better |
| P90 wait | −0.27 min [−0.56, −0.03] | Better (only just) |
| Bookings per 100 | 0.00 [−0.71, +0.71] | Same |

On the primary measure, only 5 of the 30 nights differ at all: 3 better and 2 worse.

**Dominance under D-50 amendment 1:** yes, at both primary definitions and both bookings margins. Month90 is non-inferior on all three measures, but it is **better only on the P90 wait**.

So Miles's "dominates" is correct by the rule. The slide's sentence "Dominates the flat cap on the primary measure and the worst-case tail" is **wrong on the primary measure**, and "statistically dominates" overstates it. A fair line: "Same bookings, same share reached; the slowest waits about 15 seconds shorter (interval 2 to 34 s). Pilot only."

## 4. Wording errors found on the slides (not applied to the PPTX)
| Slide | On the slide now | Problem | Suggested fix |
|---|---|---|---|
| 1 | "Final presentation · 1 December 2026 · draft v0.4" | Stale version label | Drop "· draft v0.4" (or say v0.6) |
| 19 | Subtitle "If the number of Lyft bookings is capped…"; table header "Rule, capped at 11 Lyft bookings an evening" | The cap counts **handovers**, not bookings. The table shows 9.3 and 10.1 bookings an evening under a cap of 11, which invites the question | "Rule, capped at 11 Lyft handovers an evening"; subtitle "If the number of Lyft handovers is capped instead of priced…" |
| 19 | Scope line "Same rider assumptions as slides 13 to 18." | Slides 16 and 17 move the assumptions; slide 19 uses the base ones | "Same base rider assumptions as slide 13." |
| 43 (B19) | Source line "D-50 …, D-51 (confirmation), D-60 to D-67" | The table now has a D-68 row | "… D-60 to D-68; miles_lyft_budget_results.md (MP-1)" |

| 20 | "Dominates the flat cap on the primary measure and the worst-case tail, same spend"; takeaway "statistically dominates the flat cap" | The re-run (§3) shows that the primary-measure difference is −0.12 points [−0.60, +0.36], so it is not better on the primary measure. Dominance comes from the P90 wait alone | "Same bookings and the same share reached; the slowest waits slightly shorter (P90 −0.27 min [−0.56, −0.03]). Pilot only." Already on the team's fix list (`fix_list_miles_v0.5.md` §B); this is the evidence |

Until the PPTX is changed, the script and the handbook cover all five. The script reads "same setting as slide 13" for slide 19, and the handbook answers the "11 cap but 9 bookings" question.

## 5. Not errors, but not on the slides
- **M10 is not in B15 (compute), B17 (failed checks) or B20 (timeline).** These backups describe the tests up to M9. The handbook's compute Q&A now gives the totals with M10: about 2,320 runs; 42 failed a check, 41 explained. M10 added 69 runs, 13 CPU-h, 2 h 02 min, and 4 failed checks, all explained. Adding M10 rows to those backups is optional and is left to the team, since a teammate is re-editing the deck.
- **B4, M8 row, "the 'after X min' rules lose their effect in 4".** True for After 10 min (4 of 7 settings). After 15 min loses it in 2. Slide 16's notes state both correctly.

## 6. Questions and answers
The handbook had no likely questions for slides 21 and 22. It now has them:
- **Slide 21:** why not calibrate; how to validate; unlimited Lyft supply; why normal evenings only; what the cap adds.
- **Slide 22:** what Hopkins should do; the most solid result; which results are confirmatory; sixth van against Lyft.

Slide 19 gained seven:
- the cap of 11 against 9 to 10 bookings;
- the units of the 0.85 ratio;
- why 3 points capped against 4.8 uncapped;
- how often the cap ran out;
- whether the cap code changed earlier results;
- approval status;
- whether it is a recommendation.

The compute Q&A gained the totals with M10. Every core slide from 2 to 22 now has at least two prepared questions. B1 to B20 are answered from their own notes and the Q&A section on compute and failed checks.

## 7. Files changed by this check
- `docs/presentations/final/deck/check_numbers.py` and `numbers_check.md` (v0.6 numbering, slides 19 and 20 rows).
- `docs/presentations/final/deck/slide_explanations.md` (questions for slides 19, 21, 22 and compute; slide 19 setting line).
- `docs/presentations/final/deck/speaking_script.md` (slide 19 context line).
- `docs/technical/research_notes/m10_results_2026-11-30.md` (8.9 → 8.8).
- `docs/presentations/final/deck/reviews/changes_v0.5_to_v0.6.md` (the five suggested slide fixes).
- `docs/report/final/BlueJayNightRide_Final.tex`, `.pdf` and `README.md` (eleven tests; M5a to M10). Rebuilt: 22 pages, no warnings.
- This note.
