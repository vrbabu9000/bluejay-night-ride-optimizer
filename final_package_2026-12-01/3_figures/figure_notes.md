# Result figures: speaker notes and sources

Built by `make_result_figures.py` (run from the repository root). Wording approved by the user on 19 Nov 2026. Figure B's count was corrected from the data, from the sketch's "28 of 30" to 27 of 30.
Source for A and B: the M5b preview analysis (`docs/technical/research_notes/m5b_preview_2026-11-16.md`), frozen preregistration `m5_preregistration_2026-11.md`. The script recomputes every interval with the preregistered bootstrap and stops if it doesn't match the note.

## Figure A: `figures/fig_a_gap_by_condition` — "The busier each van, the more re-planning pays"
**Updated 28 Nov:** sign flipped so that right of zero (positive) means the optimizer reaches more requests within 20 min; "MILP" is called "the optimizer" on the figure. The table below keeps the original sign (MILP minus greedy in the share not reached, negative = better).

**Say:** each row compares our optimizer with a simple greedy dispatcher on the same nights. Right of zero means the optimizer reaches more people within 20 minutes. The grey band is the ±2-point margin we fixed in advance for "no worse". Every row is clearly outside it. The gap is largest on busy nights; that contrast is descriptive, and the step from six to five vans is not shown on its own (exploratory paired check: −2.19 [−4.53, +0.21]). The title is approved wording; read it as "busy nights", not "one van fewer".

**Numbers (notes only, not on the slide):**
| Row | Nights | MILP − greedy, pp (95% CI) |
|---|---|---|
| 6 vans, normal night | 30 | −4.17 [−5.68, −2.71] |
| 5 vans, normal night (primary test) | 30 | −6.35 [−8.65, −4.17] |
| 5 vans, busy night | 26 (r00–r25; D-62) | −12.47 [−14.78, −10.10] |

- **Intervals:** 95% paired percentile bootstrap over nights, 10,000 resamples.
- **Primary row:** the only preregistered test. The others are descriptive, and rows are not compared with each other (D-49).
- **Busy row:** uses 26 nights because of the D-62 stopping rule. Including r26 gives −11.89 [−14.22, −9.48].
- **Scope:** first hour of service, synthetic nights built from the April aggregates.

## Figure B: `figures/fig_b_every_night` — "MILP did better on 27 of 30 nights"
**Say:** each dot is one night (5 vans, normal load). Dots below the dashed line are nights where the MILP left fewer people waiting. The result isn't carried by a few nights: 27 better, 1 tie, 2 worse.

**Notes:**
- **Overlapping dots:** nights with the same values are nudged apart slightly along the diagonal so every night shows. Each night has 64 requests, so the values come in steps of 1.56%.
- **Dot colours:** dark blue = MILP better; grey = greedy better; light grey on the line = tie.
- **Placeholder levels:** the axes show raw percentages, which rest on ASSUMED placeholders (patience, presence, Lyft delay). Say "the difference is the claim", not "22% go unreached".

## Figure C: `figures/fig_c_speed_vs_riders` — "On busy nights, no shortcut was both fast enough and as good" (retitled 28 Nov)

**Updated 28 Nov:** sign flipped (the y axis is now "requests reached within 20 min vs the optimizer", so the shortcuts and greedy sit at or below 0 and higher is better); larger text; the dashed line is labelled "speed pass mark: 15 min" and the fixed-drop-order point reads 15.2 min. The old title said "the shortcuts cost riders", which was not true of the 6+ parties shortcut (−0.1 points, within the margin). The table below keeps the original sign.
Drawn 24 Nov 2026 with the wording approved on 19 Nov, after the frozen M5d analysis.

**Say:** on a busy night the exact MILP needs about an hour of computing per hour of service, four times the 15-minute budget. The two shortcuts we tested sit between it and greedy. Fixing every van's drop order is fast enough but costs about 2 points of riders. Fixing it only in full vans costs nothing measurable but is still too slow. Greedy is instant and costs 12 points. No tested option is both fast enough and free.

**Numbers (notes only):**
| Point | Busy-night compute, median per first hour | Extra not reached within 20 min vs MILP, pp (95% CI) | Nights | Source |
|---|---|---|---|---|
| MILP (exact) | 60.6 min (M5d fresh nights: 58.0) | 0 (reference) | 30 | M5b |
| Fixed drop order (C-F) | 15.2 min | +2.08 [+0.50, +3.78] | 29 (r26 excluded, D-62) | M5c, r00–r29 |
| Fixed when a van carries 6+ parties (C-S6; figure label "when van is full") | 38.2 min | +0.12 [−0.68, +0.92] | 30 | M5d, r30–r59 |
| Greedy (G) | 0.24 s | +12.47 [+10.10, +14.78] | 26 (D-62 stopping rule) | M5b, r00–r25 |

- **Pairing:** each shortcut is compared with the MILP on its own nights, so the vertical gaps come from three separate paired analyses. The x positions are medians over 30 nights.
- **Grey band:** the ±2 pp non-inferiority margin.
- **Scope:** first hour of a busy (high-load) night, 5 vans. Normal nights are about ten times cheaper: the MILP's base median is 4.5–8 min per first hour, and 8.5 min per full evening (M6).
- **Check:** the script recomputes every interval and stops if it doesn't match the frozen results notes.

## Figure D: "Lyft rules matter with 5 vans, barely with 6" (`fig_d_lyft_rules`)
**Source:** M7, 30 full base evenings per fleet size, dispatcher C (`research_notes/m7_results_2026-11-24.md`; data `outputs/sim/m7/per_night.csv` and `pair_intervals.csv`). The layout was approved by the user on 25 Nov. Every plotted mean is asserted against the results note.

**Speaker notes:**
- Each dot is one Lyft rule, averaged over the same 30 evenings. Left is the five vans we have; right is the same evenings with a sixth van.
- With five vans, every step along the line reaches more riders and books more Lyfts. The best rule cuts riders not reached within 20 min from 24% to 16%, at about 12 bookings per 100 requests.
- "After 10 min" is off the line: it reaches no more riders than "After 15 min" but books four times as many Lyfts. Rules that look at the *predicted* wait spend bookings better than rules that look at time already waited.
- With six vans, every rule sits within about two points of "Never". The sixth van does more than any Lyft rule does at five vans.

**How the line is drawn (be ready for the question):**
- A rule is on the line if it reaches more riders than every rule with fewer bookings. "More" means the paired 95% bootstrap interval of the difference lies below 0.
- This is descriptive. The preregistered dominance rule (non-inferior on share, P90 wait and bookings, better on one) finds no rule dominating another at five vans. At six vans, practically tied rules dominate each other in both directions: the rule's wording needs a tie clause, which is a team decision (M7 results §4, §8).
- "After 10 min with no van assigned" (R1u(10)) never fired, so it is identical to "Never" (M7 results §3).

| Rule | 5 vans: not reached ≤ 20 min, % | bookings / 100 | 6 vans: % | bookings / 100 |
|---|---|---|---|---|
| Never (R0) | 23.8 | 0.0 | 14.2 | 0.0 |
| After 15 min (R1(15)) | 22.4 | 1.9 | 14.3 | 0.3 |
| After 10 min (R1(10)) | 22.4 | 7.6 | 14.5 | 2.1 |
| Predicted wait > 15 min (R2(15)) | 17.5 | 8.8 | 13.3 | 2.2 |
| Lyft sooner by 2 min (R3(2)) | 15.6 | 12.1 | 12.4 | 3.4 |

**Caveat to say aloud:** the levels rest on assumed patience and Lyft delay, and 28–47% of transferred riders cancel before the Lyft arrives under those assumptions. M8 (running) tests how the picture moves when the assumptions change.


## Figure E: "One assumption at a time, the predicted-wait rules hold up" (`fig_e_sensitivity`; retitled 28 Nov)

**Updated 28 Nov:** the approved title said the rules "hold up when the assumptions move", which M9 J (all three at once) contradicts; the new title says "one assumption at a time". The y label is now "More riders reached within 20 min than vans only" (no double negative). Data unchanged.
**Source:** M8, five vans, the same 30 base evenings as M7, one assumption moved at a time (`research_notes/m8_results_2026-11-26.md`; data `outputs/sim/m8/effects.csv`). Layout and wording approved by the user on 26 Nov. The R3(2) value and interval in every setting are asserted against the results note, and the script asserts that the R2(15) and R3(2) bands stay above zero.

**Speaker notes:**
- This answers Prof. Kearsley's question: what if our guesses about rider patience, Lyft arrival time and acceptance are wrong?
- Each line is one Lyft rule; height is how many more riders it reaches within 20 min than vans alone. The bold tick is our base guess; the outer ticks move that one guess down and up.
- The two blue rules, which act on the *predicted* wait, stay well above the dashed line everywhere: even with impatient riders, slow Lyfts or only 60% accepting, they reach 3–6 points more riders.
- The two grey rules, which wait for 10 or 15 minutes to pass, fall onto the line when riders are impatient, Lyft is slow or fewer accept. By the time they act, the rider is often gone: with impatient riders or a slow Lyft, 56–74% (mean over evenings, M8 §5) of their transfers cancel before the Lyft arrives.
- Patience matters most: the best rule's gain runs from about 5 points (impatient riders) to 11 (patient riders). The size of the gain is uncertain; which rule is better is not.

**Be ready for:**
- *Why does a faster Lyft not change bookings?* The rules decide before the delay is known, and "Lyft sooner by 2 min" uses its built-in 8-min guess. Only what happens after booking changes.
- *Is this a test?* No. M8 was planned after the M7 results were seen, so it is a sensitivity analysis. The plan, settings and readings were frozen before any M8 run (D-66, proposed).
- *Bands:* paired percentile bootstrap over the 30 evenings, 10,000 resamples, as in M7.

| Setting | Lyft sooner by 2 min | Predicted wait > 15 min | After 10 min | After 15 min |
|---|---|---|---|---|
| Base | 8.2 [6.8, 9.6] | 6.3 [5.1, 7.6] | 1.4 [0.2, 2.6] | 1.4 [0.7, 2.2] |
| Patience 12 min | 4.6 [3.5, 5.6] | 3.2 [2.1, 4.4] | −0.2 [−1.1, 0.6] | −0.1 [−0.7, 0.4] |
| Patience 27 min | 11.0 [9.6, 12.4] | 8.9 [7.7, 10.1] | 3.4 [2.1, 4.7] | 1.6 [0.8, 2.4] |
| Lyft delay 5.3 min | 9.4 [8.0, 10.9] | 7.4 [6.1, 8.8] | 3.3 [2.2, 4.4] | 1.5 [0.8, 2.4] |
| Lyft delay 12 min | 5.8 [4.6, 7.0] | 4.5 [3.3, 5.7] | 0.0 [−1.2, 1.1] | 1.4 [0.6, 2.2] |
| 80% accept | 6.5 [5.1, 7.9] | 5.0 [3.7, 6.3] | 0.8 [−0.5, 2.0] | 1.0 [0.4, 1.6] |
| 60% accept | 6.0 [4.8, 7.2] | 4.3 [2.9, 5.7] | 0.7 [−0.5, 1.7] | 0.6 [−0.0, 1.3] |

Points fewer riders not reached within 20 min than vans only (95%). Sign flipped from the results note, where negative is better.

## Figure F: `figures/fig_f_greedy_vs_optimizer` — "With the right Lyft rule, greedy overtakes the optimizer alone" (drawn 28 Nov; revised the same day)

**Revised 28 Nov:** the lines joining the rules were removed because they implied greedy crosses the optimizer at about 6.6 bookings, which was never tested. The title no longer says "about 11": 11.4 bookings per 100 is the cost of the cheapest *tested* rule that does it, not a break-even. Greedy + "after 10 min" (26.7%, 10.7 bookings; 26.8 in the note, rounding) is added: almost as many bookings, and it does not beat the optimizer alone.
**Say:** each dot is a dispatcher with a Lyft rule, averaged over the same 30 evenings with five vans. Lower means fewer requests left waiting over 20 minutes; further right means more Lyft bookings. Greedy with no Lyft is worst. With the "predicted wait over 15 minutes" rule, greedy drops below the dashed line, the optimizer with no Lyft, at 11.4 bookings per 100 requests. "After 10 minutes" spends almost as much and stays above it. The optimizer with the same rule is still lowest.

| Point | Not reached (%) | Bookings per 100 |
|---|---|---|
| Optimizer: no Lyft / predicted wait > 15 / Lyft sooner by 2 | 23.8 / 17.5 / 15.6 | 0 / 8.8 / 12.1 |
| Greedy: no Lyft / predicted wait > 15 / Lyft sooner by 2 | 30.5 / 19.0 / 16.8 | 0 / 11.4 / 14.1 |

Source: `m9_results_2026-11-27.md` §2 (G4: greedy + R2(15) minus optimizer alone −4.8 [−6.2, −3.5]). Exploratory. Not a cost comparison (D-45).

## Figure G: `figures/fig_g_all_at_once` — "Every rule's gain shrinks toward zero when all three go wrong" (drawn 28 Nov; retitled so it does not repeat slide 17's header; legend says "assumptions" and "worse")
**Say:** each row is a Lyft rule. Right of the dashed line means it reaches more riders than vans alone. Blue: our base guesses. Grey: impatient riders only, the worst single change. Red: impatient riders, a slow Lyft and 60% acceptance, together, with its 95% interval. The red diamonds all sit near zero.

| Rule | Base (M7) | Impatient only (M8) | All three (M9 J, 95%) |
|---|---|---|---|
| Lyft sooner by 2 min | 8.2 | 4.6 | 1.0 [0.06, 2.0] |
| Predicted wait > 15 min | 6.3 | 3.2 | 0.8 [−0.1, 1.7] |
| After 10 min | 1.4 | −0.2 | −0.7 [−1.5, 0.1] |
| After 15 min | 1.4 | −0.1 | −0.2 [−0.8, 0.5] |

Signs flipped from the notes (positive = better). Sources: `m7_results_2026-11-24.md` §2 via `m8_results` base row, `m8_results_2026-11-26.md` §2, `m9_results_2026-11-27.md` §3. Exploratory.

## Figure H: `figures/fig_h_thresholds` — "Lower thresholds buy riders at a falling rate per booking" (drawn 28 Nov)
**Say:** both lines start at vans only, top left. Each dot is a lower threshold: more riders reached (down) for more bookings (right). The steps get flatter: each extra booking buys fewer riders. No point is best on both axes.

| Rule | Not reached (%) | Bookings per 100 |
|---|---|---|
| Vans only | 23.7 | 0 |
| Predicted wait over 20 / 15 / 10 min | 19.9 / 17.6 / 14.7 | 3.8 / 8.8 / 17.7 |
| Lyft sooner by 5 / 2 / 0 min | 18.2 / 15.7 / 14.5 | 6.3 / 12.0 / 15.8 |

29 evenings (r18 out, plan §5); vans only is 23.7% over these 29 (23.8% over 30). Source: `m9_results_2026-11-27.md` §4. Exploratory.
