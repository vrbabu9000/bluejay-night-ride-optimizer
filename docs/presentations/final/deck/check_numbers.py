"""Self fact-check for the final deck (draft v0.6, 30 Nov 2026; slide numbers follow v0.6).

v0.6 numbering: 23 core slides (19 and 20 are the Lyft-cap addendum, 21 limits, 22 takeaways,
23 questions), divider 24, backups B1 to B20 on slides 25 to 44. Rows written for v0.4 had the
takeaways on slide 20; they now say 22.

For every number used on a slide or in the speaker notes, list where it appears, the exact
string expected in its source note, and the source file. The script checks that the string
really occurs in the source (after normalising minus signs and spaces) and that it occurs in
build_deck_v0.6.js, speaking_script.md or slide_explanations.md, then writes numbers_check.md.

Run from the repository root:  python3 docs/presentations/final/deck/check_numbers.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = pathlib.Path(__file__).resolve().parent
RN = "docs/technical/research_notes/"
FN = "docs/presentations/final/figure_notes.md"
DD = "docs/presentations/final/design_decisions.md"
DL = "docs/technical/decision_log.md"
EV = "docs/evidence/briefs/"
NUM = "docs/presentations/midterm/v0.4/derived/numbers.json"
M4 = RN + "m4_l6_build_2026-11-10.md"
M5B = RN + "m5b_preview_2026-11-16.md"
M5C = RN + "m5c_results_2026-11-17.md"
DIAG = RN + "m5c_diagnostic_results_2026-11-18.md"
M5D = RN + "m5d_results_2026-11-21.md"
M6 = RN + "m6_results_2026-11-24.md"
M7 = RN + "m7_results_2026-11-24.md"
M8 = RN + "m8_results_2026-11-26.md"
M9 = RN + "m9_results_2026-11-27.md"
M9R = RN + "m9_run_record_2026-11.md"
TC = "docs/presentations/final/tests_and_compute.md"
M5BR = RN + "m5b_run_record_2026-11.md"
M5DR = RN + "m5d_run_record_2026-11.md"
M7R = RN + "m7_run_record_2026-11.md"
CC = RN + "compute_constraints_2026-11-18.md"
M5A = RN + "m5a_compute_2026-11-10.md"
MD = "docs/technical/model_design.md"
FIX = "docs/report/final/reviews/fix_list.md"
M10 = RN + "m10_results_2026-11-30.md"
M10O = "outputs/sim/m10/comparison_m10.md"
MP1 = RN + "miles_lyft_budget_results.md"
T07 = "docs/evidence/insights/t07.md"

# (slides where used, what it is, value as shown, string to find in source, source file)
ROWS = [
    ("2", "Daily 90th-percentile wait, April mean", "18+ min (18.2)", "mean daily P90 18.19 min", EV + "p11_wait.md"),
    ("2", "Daily P90 range", "16.9 to 21.2", "16.9-21.2", EV + "p11_wait.md"),
    ("2", "Requests in April", "50,297", "50297", NUM),
    ("2", "Requests ended Canceled", "23,843", "23843", NUM),
    ("2", "Canceled share", "47%", "0.474", NUM),
    ("2", "Riders in April", "44,374", "44,374", EV + "p10_vanlyft.md"),
    ("2", "Lyft share of riders", "24.5% (1 in 4)", "Lyft is 24.5% of riders", EV + "p10_vanlyft.md"),
    ("4", "Requests per hour, normal evening", "64 / 50 / 54 = 168", "64 / 50 / 54 = 168", M4),
    ("4", "Exact volume before rounding", "64.25, 50.50, 53.55", "64.25, 50.50, 53.55", M4),
    ("4", "Busy evening", "83 / 66 / 70 = 219", "83 / 66 / 70 = 219", M4),
    ("4", "Evenings per pattern", "30", "| 30 |", M4),
    ("5", "Patience median (recipe)", "18 min (1,080 s)", "recipe 1,080", M4),
    ("5", "Lyft delay median (recipe)", "8 min (480 s)", "recipe 480", M4),
    ("5", "Lyft delay P90 (recipe)", "about 15 min (900 s)", "recipe 900", M4),
    ("7, B2", "New pickups per van per re-plan", "up to 3 (K = 3)", "K = 3", DL),
    ("6, B2", "Re-plans proven optimal, M6", "1,591 of 1,591", "1,591 of 1,591", M6),
    ("B2", "Riding and driving weights", "0.5 × riding, 0.1 per km", "β = 0.5, γ = 0.1 per km", DL),
    ("B2", "K = 4 timing", "47 to 286 s", "47–286 s", DL),
    ("10", "Bootstrap resamples", "10,000", "10,000 resamples", M7),
    ("10 notes", "Bootstrap seed (M7, M8)", "20261110", "seed 20261110", M8),
    ("10", "Margin for no worse (and equivalence)", "±2 points", "±2 pp", M5B),
    ("B20", "M5b preregistration frozen", "11 Nov", "FROZEN 2026-11-11", M5B),
    ("B20", "M7 plan frozen", "24 Nov", "FROZEN 2026-11-24", M7),
    ("B20", "M8 plan frozen", "25 Nov", "FROZEN 2026-11-25", M8),
    ("11, 22, B5", "Primary C − G (5 vans, normal)", "−6.35 [−8.65, −4.17]", "−6.35 pp [−8.65, −4.17]", M5B),
    ("11, B5", "Primary levels", "22.3% vs 28.7%", "| Not reached within 20 min | 22.3% | 28.7% |", M5B),
    ("11, B5", "6 vans C − G", "−4.17 [−5.68, −2.71]", "−4.17 [−5.68, −2.71]", M5B),
    ("11, 22, B5, B18", "Busy C − G, 26 nights", "−12.47 [−14.78, −10.10]", "−12.47 [−14.78, −10.10]", M5B),
    ("11, B18", "Busy C − G, all 30 nights", "−11.89 [−14.22, −9.48]", "−11.89 pp [−14.22, −9.48]", M5B),
    ("11, B5", "Fresh nights, normal", "−7.60 [−8.85, −6.30]", "base −7.60 pp [−8.85, −6.30]", M5D),
    ("11, B5", "Fresh nights, busy", "−10.72 [−12.73, −8.80]", "high load −10.72 pp [−12.73, −8.80]", M5D),
    ("B5", "6 vans levels", "13.3% vs 17.4%", "| 30 | 13.3% | 17.4% |", M5B),
    ("B5", "Busy levels", "33.8% vs 46.2%", "33.8% | 46.2%", M5B),
    ("B5", "Lyft after 10 min cell", "22.6% / 28.3% / −5.68 [−7.45, −3.96]", "22.6% | 28.3% | −5.68 [−7.45, −3.96]", M5B),
    ("B5", "Re-plan 60 s cell", "22.4% / −6.30 [−8.59, −4.11]", "22.4% | 28.7% | −6.30 [−8.59, −4.11]", M5B),
    ("B5", "Re-plan 300 s cell", "22.2% / −6.46 [−8.75, −4.22]", "22.2% | 28.7% | −6.46 [−8.75, −4.22]", M5B),
    ("B5 notes", "Event-triggered re-plans per base night", "235–237", "235–237", M5B),
    ("B5 notes", "Timer-only re-plans", "276 (60 s) to 54 (300 s)", "from 276 (60 s) to 54 (300 s)", M5B),
    ("11, B6", "Nights better / tie / worse", "27 / 1 / 2", "27 better, 1 tie, 2 worse", FN),
    ("11, B6 notes", "Requests per first hour; value step", "64; 1.56%", "steps of 1.56%", FN),
    ("11, B6, B7", "Full evenings C better by", "4 to 14 points, all five", "by 4–14 points", M6),
    ("B7", "Full evening r00", "19.6% vs 33.9%", "| C | 19.6 |", M6),
    ("B7", "Full evening r01", "31.0% vs 37.5%", "| C | 31.0 |", M6),
    ("B7", "Full evening r02", "19.0% vs 31.0%", "| C | 19.0 |", M6),
    ("B7", "Full evening r03", "23.8% vs 28.0%", "| C | 23.8 |", M6),
    ("B7", "Full evening r04", "22.0% vs 26.8%", "| C | 22.0 |", M6),
    ("B7", "Secondary: P90 wait", "−2.86 min [−3.87, −1.96]", "−2.86 min [−3.87, −1.96]", M5B),
    ("B7", "Secondary: P90 ride", "+0.07 min [−0.24, +0.41]", "+0.07 min [−0.24, +0.41]", M5B),
    ("B7", "Secondary: van-km per ride", "−0.18 [−0.28, −0.08]", "−0.18 [−0.28, −0.08]", M5B),
    ("B7", "Secondary: cancellations", "−2.73 [−3.73, −1.77]", "−2.73 [−3.73, −1.77]", M5B),
    ("12, 22", "Optimizer, busy first hour, median compute", "60.6 min (slide: 61 min per hour of service)", "60.6 min", FN),
    ("12", "Exact MILP on fresh nights", "58.0 min", "C: 58.0 / 385.4", M5D),
    ("12, B8, B9", "C-F compute median / max", "15.2 / 47.9 min", "15.2 / 47.9", M5C),
    ("12, B8, 22, B9", "C-F − C riders", "+2.08 [+0.50, +3.78]", "+2.08 [+0.50, +3.78]", M5C),
    ("12, 22, B9", "C-S6 compute median / max", "38.2 / 127.3 min", "38.2 / 127.3", M5D),
    ("12, 22, B9", "C-S6 − C riders", "+0.12 [−0.68, +0.92]", "+0.12 [−0.68, +0.92]", M5D),
    ("12", "Greedy compute", "0.24 s", "0.24 s", FN),
    ("12 notes", "Greedy vs optimizer, busy", "+12.47 [+10.10, +14.78]", "+12.47 [+10.10, +14.78]", FN),
    ("12", "Normal nights, first hour compute", "4.5 to 8 min", "4.5–8 min per first hour", FN),
    ("12, B7", "Full normal evening compute", "8.5 min median (max 17.9)", "**8.5 min** | 17.9 min", M6),
    ("12 notes", "Worst busy first hour (slide: 23 hours)", "23.3 h", "23.3 h", M5B),
    ("B8", "C-F night counts", "29 nights; worse 17, better 7, tied 5", "worse on 17 of 29 nights, better on 7, tied on 5", M5C),
    ("B8", "C-F vs greedy", "busy −9.51 [−11.97, −7.10]; normal −5.31 [−7.29, −3.39]", "high load −9.51 pp [−11.97, −7.10]; base −5.31 pp [−7.29, −3.39]", M5C),
    ("B8", "Value of exact reordering", "1 to 2 points", "about 1–2 pp", M5C),
    ("B9", "C-F normal load", "+1.04 [−0.16, +2.24]; 1.8 min", "+1.04 [−0.16, +2.24]", M5C),
    ("B9", "C-S6 normal load", "+0.26 [+0.00, +0.62]; 2.8 min", "+0.26 [+0.00, +0.62]", M5D),
    ("B8, B9", "6+ parties: share of re-plans and time", "11% of re-plans, 65% of time", "11% of re-plans. They take 65% of C's time", DIAG),
    ("13, B10", "5 vans, Never", "23.8%, 0.0 per 100", "| R0 (never) | 23.8 |", M7),
    ("13, B10", "5 vans, After 15 min", "22.4%, 1.9", "| R1(15) | 22.4 | 26.6 | 13.1 | 1.9 |", M7),
    ("13, B10", "5 vans, After 10 min", "22.4%, 7.6", "| R1(10) | 22.4 | 25.6 | 12.2 | 7.6 |", M7),
    ("13, B10", "5 vans, Predicted wait", "17.5%, 8.8", "| R2(15) | 17.5 | 18.6 | 11.3 | 8.8 |", M7),
    ("13, B10, 22", "5 vans, Lyft sooner", "15.6%, 12.1", "| R3(2) | 15.6 | 17.4 | 10.8 | 12.1 |", M7),
    ("B10", "Cancellations per evening (Never / Lyft sooner)", "37.8 / 26.0", "| 0.0 | 37.8 |", M7),
    ("13, 16, 22, B10, B12", "Lyft sooner vs Never", "−8.2 [−9.6, −6.8]", "−8.2 [−9.6, −6.8]", M7),
    ("13, B10", "Predicted wait vs Never", "−6.3 [−7.6, −5.1]", "−6.3 [−7.6, −5.1]", M7),
    ("13, B10", "After 10 min vs Never", "−1.4 [−2.6, −0.2]", "−1.4 [−2.6, −0.2]", M7),
    ("13, B10", "After 15 min vs Never", "−1.4 [−2.2, −0.7]", "−1.4 [−2.2, −0.7]", M7),
    ("B10", "Predicted wait vs After 10 min", "4.8 [3.8, 5.9]", "4.8 pp [3.8, 5.9]", M7),
    ("B10 notes", "15-min sensitivity, Lyft sooner", "−11.9 [−13.8, −10.0]", "−11.9 pp [−13.8, −10.0]", M7),
    ("13, B10", "Cancel before Lyft arrives (M7)", "28–47%", "28–47%", M7),
    ("13, B11", "6 vans: Never / After 15 / After 10", "14.2% / 14.3% / 14.5%", "| R1(10) | 14.5 |", M7),
    ("13, B11", "6 vans: Predicted / Lyft sooner", "13.3% (2.2) / 12.4% (3.4)", "| R3(2) | 12.4 |", M7),
    ("13, 22", "Sixth van, Never", "23.8% → 14.2%", "falls from 23.8% to 14.2%", M7),
    ("13, B11", "6 vans best gain", "1.8 [1.0, 2.6], 3.4 per 100", "1.8 pp [1.0, 2.6]", M7),
    ("B11", "6 vans predicted wait gain", "0.9 [0.2, 1.7]", "0.9 pp [0.2, 1.7]", M7),
    ("13, B11", "H3 contrast (98.3%)", "+2.74 [+2.12, +3.42]", "**+2.74** | [+2.12, +3.42]", M7),
    ("B11", "H3 strict (27 nights)", "+2.86", "+2.86 | [+2.20, +3.58]", M7),
    ("B11 notes", "H3 per-rule shrinkage", "+1.57, +1.73, +4.48, +5.93", "+5.93 [+4.74, +7.16]", M7),
    ("16, B12", "M8 Lyft sooner: patience 12 min", "4.6 [3.5, 5.6]", "4.6 [3.5, 5.6]", FN),
    ("16, B12", "M8 Lyft sooner: patience 27 min", "11.0 [9.6, 12.4]", "11.0 [9.6, 12.4]", FN),
    ("16, B12", "M8 Lyft sooner: Lyft 5.3 min", "9.4 [8.0, 10.9]", "9.4 [8.0, 10.9]", FN),
    ("16, B12", "M8 Lyft sooner: Lyft 12 min", "5.8 [4.6, 7.0]", "5.8 [4.6, 7.0]", FN),
    ("16, B12", "M8 Lyft sooner: 80% accept", "6.5 [5.1, 7.9]", "6.5 [5.1, 7.9]", FN),
    ("16, B12", "M8 Lyft sooner: 60% accept", "6.0 [4.8, 7.2]", "6.0 [4.8, 7.2]", FN),
    ("B12", "M8 Predicted wait column", "6.3 … 4.3", "| 60% accept | 6.0 [4.8, 7.2] | 4.3 [2.9, 5.7] | 0.7 [−0.5, 1.7] | 0.6 [−0.0, 1.3] |", FN),
    ("B12", "M8 patience 12 row", "3.2 / −0.2 / −0.1", "| Patience 12 min | 4.6 [3.5, 5.6] | 3.2 [2.1, 4.4] | −0.2 [−1.1, 0.6] | −0.1 [−0.7, 0.4] |", FN),
    ("B12", "M8 patience 27 row", "8.9 / 3.4 / 1.6", "| Patience 27 min | 11.0 [9.6, 12.4] | 8.9 [7.7, 10.1] | 3.4 [2.1, 4.7] | 1.6 [0.8, 2.4] |", FN),
    ("B12", "M8 Lyft 5.3 row", "7.4 / 3.3 / 1.5", "| Lyft delay 5.3 min | 9.4 [8.0, 10.9] | 7.4 [6.1, 8.8] | 3.3 [2.2, 4.4] | 1.5 [0.8, 2.4] |", FN),
    ("B12", "M8 Lyft 12 row", "4.5 / 0.0 / 1.4", "| Lyft delay 12 min | 5.8 [4.6, 7.0] | 4.5 [3.3, 5.7] | 0.0 [−1.2, 1.1] | 1.4 [0.6, 2.2] |", FN),
    ("B12", "M8 80% row", "5.0 / 0.8 / 1.0", "| 80% accept | 6.5 [5.1, 7.9] | 5.0 [3.7, 6.3] | 0.8 [−0.5, 2.0] | 1.0 [0.4, 1.6] |", FN),
    ("B12", "M8 base row", "8.2 / 6.3 / 1.4 / 1.4", "| Base | 8.2 [6.8, 9.6] | 6.3 [5.1, 7.6] | 1.4 [0.2, 2.6] | 1.4 [0.7, 2.2] |", FN),
    ("16", "Settings: patience medians", "12 / 18 / 27 min", "median 12 / 27 min", DL),
    ("16", "Settings: Lyft delay medians", "5.3 / 8 / 12 min", "median 5.3 / 12 min", DL),
    ("16", "Settings: acceptance", "100% / 80% / 60%", "p_c = 0.8 and 0.6", DL),
    ("16, 22", "Gain range for best rule", "about 5 to 11 points", "5–11 points for R3(2)", M8),
    ("16", "Grey-rule transfers cancelling, impatient riders (R1(10) / R1(15))", "56–74% (66 / 74)", "| patience × 2/3 | 66 | 74 |", M8),
    ("16", "Grey-rule transfers cancelling, slow Lyft (R1(10) / R1(15))", "56–74% (60 / 56)", "| Lyft delay × 3/2 | 60 | 56 |", M8),
    ("B12", "Cancel before Lyft, base: 49 / 41 / 32 / 30", "49%, 41%, 32%, 30%", "| base | 49 | 41 | 32 | 30 |", M8),
    ("B12 notes", "M8 strict nights", "19", "the strict version uses 19", M8),
    ("12 (handbook)", "Re-plan time vs riders aboard", "0.2 s with 3 aboard, 385 s with 7", "0.2 s with 3 aboard and 385 s with 7", DD),
    ("6 notes, B2", "Re-plan cadence", "every 2 min and at every event", "Rolling horizon: Δ = 120 s", DL),
    ("6 notes", "Event re-plans: C also re-plans at every request, cancellation, no-show", "at every event", "C also re-plans at every event (request, cancellation, no-show)", M5B),
    ("B18", "Fixed-order stopping rule; preview / final cut-offs", "D-61", "fixed-order stopping rule", DL),
    ("11 notes", "5 vs 6 vans, gap difference (exploratory, computed 26 Nov)", "−2.19 [−4.53, +0.21]", "−2.19 pp [−4.53, +0.21]", FIX),
    ("7 notes", "K = 4 planned differently", "1 of 8", "planned differently in **1 of 8**", M5A),
    ("7 notes", "K = 4 cost per plan", "2.1 points cheaper", "cost 2.1 points less", M5A),
    ("7 notes", "K = 4 slower", "15 to 25 times", "about 15–25× slower", M5A),
    ("7 notes", "Waiting-penalty slopes", "1, 2.5, 5, 10, 20", "| Slope | 1 | 2.5 | 5 | 10 | 20 |", MD),
    ("7 notes", "Ride guardrail", "max(25 min, 2 × direct + 5 min)", "G_abs = 25 min, α = 2 and δ = 5 min", MD),
    ("7, B2", "HiGHS node limit", "100,000", "node limit 100,000", "docs/report/final/BlueJayNightRide_Final.tex"),
    ("B8 notes", "C-S6 code fingerprint", "1f318cef8ad4", "1f318cef8ad4", M5D),
    ("B20 notes", "M5b preregistration SHA-256", "ed2e7d71c937…", "ed2e7d71c937", RN + "m5b_run_record_2026-11.md"),
    ("13 notes, 22 notes", "Sixth van vs best rule (descriptive means)", "14.2% vs 15.6%", "falls from 23.8% to 14.2%", M7),
    # ---- v0.3 additions: chain of tests, timeline, compute, M9 ----
    ("9 notes, B3", "M5a base minutes per night", "3.6 min", "Base: 3.6 min a night", TC),
    ("9 notes, B3", "M5a busy slowdown", "about 35× (2.2 h median)", "about 35× slower (2.2 h median)", TC),
    ("B3", "M5d worst busy night cut", "6.4 h to 2.1 h", "6.4 h → 2.1 h", TC),
    ("B20", "M5c frozen", "17 Nov", "FROZEN 2026-11-17", M5C),
    ("B20", "M5d frozen", "18 Nov", "FROZEN 2026-11-18", M5D),
    ("B20", "M9 plan frozen", "26 Nov", "FROZEN 2026-11-26", M9),
    ("B20", "M5b runs start / end", "11 Nov 02:41 to 15 Nov 13:28", "11 Nov 02:41 ET, 6 workers", M5BR),
    ("B20", "M5b pause", "12 Nov 13:22 to 15 Nov 12:00", "paused on 12 Nov 13:22 ET", M5BR),
    ("B20", "M5d runs", "18 Nov 17:35 to 19 Nov 20:11", "about 17:35 ET on 18 Nov", M5DR),
    ("B20", "M5d analysis", "21 Nov 09:13", "run 21 Nov 09:13 ET", M5D),
    ("B20", "M7 runs", "24 Nov 12:10 (pilot) to 21:16", "Started 24 Nov about 12:10 ET", M7R),
    ("B20", "M8 runs", "25 Nov 09:59 to 26 Nov 18:18", "25 Nov 09:59 – 26 Nov 18:18 ET", M8),
    ("B20", "M9 runs", "26 Nov 23:46 to 27 Nov 03:25", "26 Nov 23:46 to 27 Nov 03:25 ET", M9),
    ("12, B15, B16", "Worst busy first hour (r03)", "23.3 h", "worst 23.3 h", TC),
    ("12, B16", "Open requests at minute 40 of r03", "15–17", "15–17 requests were open", TC),
    ("12, B16", "Re-plan time in the heavy stretch", "9–12 min", "each re-plan took 9–12 min", TC),
    ("12, B16", "Candidate sets per van", "576", "576 sets per van", TC),
    ("12, B15, B16", "Memory per busy run", "up to 6 GB", "up to 6 GB", TC),
    ("12, B17", "Total runs", "about 2,250", "about 2,250 runs", TC),
    ("12, B17", "Runs failing the self-check", "38 (37 explained)", "38 failed a self-check", TC),
    ("B15", "Laptop", "Apple M4, 10 cores (4 performance), 16 GB", "10 cores (4 performance), 16 GB", TC),
    ("B15", "M5b base cells", "240 runs, about 6 CPU-h, 4 h", "| M5b base cells | 240 | about 6 | 4 h (6 workers)", TC),
    ("B15", "M5b busy cell", "60 runs, about 58–60 CPU-h, 4 days", "| M5b busy cell | 60 | about 58–60 |", TC),
    ("B15", "M5b base per-run", "median 1.6–8.0 min, max 45 min", "median 1.6–8.0 min, max 45 min", TC),
    ("B15", "M5c", "60 runs, about 9 CPU-h, 1.5 h", "| M5c | 60 | about 9 | 1.5 h |", TC),
    ("B15", "M5d", "180 runs, about 26 h; busy median 58 min, max 6.4 h", "| M5d | 180 | (not summed) | about 26 h |", TC),
    ("B15", "M7", "380 runs, 67 CPU-h, 8 h 06 min", "| M7 | 380 (incl. 20 pilot) | 67 | 8 h 06 min (8 workers)", TC),
    ("B15", "M8", "780 runs, 177 CPU-h, 32 h", "| M8 | 780 | 177 | 32 h (incl. about 7 h of laptop sleep)", TC),
    ("B15", "M9", "540 runs, 28 CPU-h, 3 h 40 min", "| M9 | 540 | 28 (G: under 1 min in all) | 3 h 40 min", TC),
    ("12, B15, B16", "8 workers slow each run", "about 3×", "about 3× slower", TC),
    ("B16", "Lid-closed sleep", "about 5.5 h", "about 5.5 h", TC),
    ("B16", "Hibernation", "about 1.5 h", "about 1.5 h", TC),
    ("B16", "C-S6 over its bar", "2.5×", "still 2.5× over the bar", TC),
    ("B16", "C-F missed its bar by", "0.2 min", "missed its speed bar by 0.2 min", TC),
    ("B17", "Check allowance", "150 s per no-show plus 13 s", "150 s per no-show plus 13 s", TC),
    ("B17", "M8 failures with patient riders", "13 of the 26", "13 of the 26", TC),
    ("B17", "Unexplained case excess / unavoidable / beyond", "289 s / 258 s / 31 s", "289 s over, against an unavoidable minimum of 258 s, so 31 s", TC),
    ("B17", "M8 strict drops", "11 nights", "strict version drops 11 nights", TC),
    ("12, B17", "Strict versions: no headline changes", "no headline changes", "None changes a headline", TC),
    ("14, B13", "Greedy, no Lyft (5 vans)", "30.5%", "| G, no Lyft | 30.5 | 0 |", M9),
    ("14, B13", "Greedy + predicted wait > 15", "19.0%, 11.4", "| G + R2(15) | 19.0 | 11.4 | 30.8 |", M9),
    ("14", "Greedy + Lyft sooner by 2", "16.8%, 14.1", "| G + R3(2) | 16.8 | 14.1 | 26.7 |", M9),
    ("14", "Optimizer + Lyft sooner by 2 (M9 table)", "15.6%, 12.1", "| C + R3(2) | 15.6 | 12.1 | 29.6 |", M9),
    ("14, B13", "G1 predicted wait > 15 under G", "−11.5 [−13.0, −9.8]", "**−11.5 [−13.0, −9.8]**", M9),
    ("14, B13", "G1 Lyft sooner under G", "−13.7 [−15.5, −11.9]", "**−13.7 [−15.5, −11.9]**", M9),
    ("14, B13", "G2 gain per booking", "1.01, 0.97 vs 0.35", "gain per booking is 1.01 for R2(15) and 0.97 for R3(2), against 0.35 for R1(10)", M9),
    ("14, B13", "G3 rule effect, G minus C", "−5.2 [−7.2, −3.3]; −5.5 [−7.7, −3.3]", "| −5.2 [−7.2, −3.3] |", M9),
    ("14, B13", "G3 for Lyft sooner", "−5.5 [−7.7, −3.3]", "| −5.5 [−7.7, −3.3] |", M9),
    ("14, B13, 22", "G4 greedy + predicted wait minus C alone", "−4.8 [−6.2, −3.5]", "**−4.8 [−6.2, −3.5]**", M9),
    ("B13", "G4 greedy + Lyft sooner minus C alone", "−7.0 [−8.3, −5.9]", "**−7.0 [−8.3, −5.9]**", M9),
    ("14, B13", "G alone minus C alone, 5 vans", "+6.7 [+4.8, +8.6]", "+6.7 [+4.8, +8.6]", M9),
    ("14, B13", "6 vans closest: G + Lyft sooner", "−0.8 [−1.7, +0.1]", "| −0.8 [−1.7, +0.1] |", M9),
    ("14 notes, B13", "Greedy + After 10 min bookings", "10.7", "R1(10) spends nearly as much (10.7)", M9),
    ("B13", "5 vans After 10 / 15 under G", "−3.7 [−5.1, −2.2]; −1.3 [−2.8, +0.1]", "| 5 | R1(10) | −3.7 [−5.1, −2.2] | 10.7 | 0.35 [0.22, 0.47] | −2.3 [−4.0, −0.6] | +2.9 [+1.5, +4.4] |", M9),
    ("B13", "5 vans After 15 under G", "−1.3 [−2.8, +0.1]", "| 5 | R1(15) | −1.3 [−2.8, +0.1] | 4.6 | 0.28 [−0.03, 0.62] | +0.1 [−1.5, +1.7] | +5.4 [+4.0, +6.8] |", M9),
    ("B13", "6 vans rows", "−2.6 / −4.2; 3.7 / 6.2; 0.69 / 0.67", "| 6 | R2(15) | −2.6 [−3.7, −1.5] | 3.7 | 0.69 [0.41, 0.97] | −1.6 [−3.1, −0.3] | +0.8 [+0.1, +1.6] |", M9),
    ("B13", "6 vans Lyft sooner row", "−4.2 [−5.4, −2.9]", "| 6 | R3(2) | −4.2 [−5.4, −2.9] | 6.2 | 0.67 [0.48, 0.88] | −2.4 [−3.9, −1.1] | −0.8 [−1.7, +0.1] |", M9),
    ("B13", "6 vans G alone minus C alone", "+3.4 [+2.3, +4.6]", "+3.4 [+2.3, +4.6]", M9),
    ("B13 notes", "6 vans elapsed rules under G", "−0.5 [−1.4, +0.2]; +0.1 [−0.7, +0.8]", "| 6 | R1(10) | −0.5 [−1.4, +0.2] | 3.4 |", M9),
    ("14 notes, B13", "Strict 6-van borderline", "upper bound −0.00", "strict upper bound is −0.00", M9),
    ("17, B14, 22", "J: Lyft sooner vs no Lyft", "−1.0 [−2.0, −0.06] (slide: 1.0 [0.06, 2.0])", "**−1.0 [−2.0, −0.06]**", M9),
    ("17, B14", "J: predicted wait", "−0.8 [−1.7, +0.1] (slide: 0.8 [−0.1, 1.7])", "| R2(15) | −0.8 [−1.7, +0.1] | +5.5 [+4.1, +6.9] | 3.7 |", M9),
    ("17, B14", "J: After 10 min", "+0.7 [−0.1, +1.5] (slide: −0.7 [−1.5, 0.1])", "| R1(10) | +0.7 [−0.1, +1.5] | +2.1 [+0.8, +3.5] | 2.3 |", M9),
    ("17, B14", "J: After 15 min", "+0.2 [−0.5, +0.8] (slide: −0.2 [−0.8, 0.5])", "| R1(15) | +0.2 [−0.5, +0.8] | +1.6 [+0.5, +2.7] | 0.4 |", M9),
    ("17, B14", "J: shifts and cancel shares", "+7.1; 64.4 / 69.2 / 79.0 / 85.7", "| R3(2) | **−1.0 [−2.0, −0.06]** | +7.1 [+5.6, +8.6] | 6.1 | 0.17 [0.01, 0.33] | 64.4 |", M9),
    ("17, B14", "J: additivity", "+3.6 + 2.4 + 2.2 = +8.2", "+3.6 + 2.4 + 2.2 = +8.2", M9),
    ("17", "J: cancel before Lyft", "64 to 86%", "64 to 86%", M9),
    ("17, B14", "J: strict upper bound", "+0.02", "it is +0.02", M9),
    ("17 notes, B14", "J: vans-only reference", "28.9%", "28.9% not reached", M9),
    ("18", "S: predicted wait 20", "19.9%, 3.8", "| R2(20) | 19.9 | 3.8 |", M9),
    ("18", "S: predicted wait 15", "17.6%, 8.8", "| R2(15) | 17.6 | 8.8 |", M9),
    ("18", "S: predicted wait 10", "14.7%, 17.7", "| R2(10) | 14.7 | 17.7 |", M9),
    ("18", "S: Lyft sooner 5", "18.2%, 6.3", "| R3(5) | 18.2 | 6.3 |", M9),
    ("18", "S: Lyft sooner 2", "15.7%, 12.0", "| R3(2) | 15.7 | 12.0 |", M9),
    ("18", "S: Lyft sooner 0", "14.5%, 15.8", "| R3(0) | 14.5 | 15.8 |", M9),
    ("18 notes", "S: effects vs vans only", "−3.8 [−5.0, −2.7] … −9.2 [−10.8, −7.7]", "| −3.8 [−5.0, −2.7] |", M9),
    ("18, B14", "S: step 20 → 15", "0.47", "| R2(20) → R2(15) | −2.3 [−3.1, −1.6] | +5.0 [+4.2, +5.9] | 0.47 |", M9),
    ("18, B14", "S: step 15 → 10", "0.33", "| R2(15) → R2(10) | −2.9 [−3.6, −2.3] | +8.8 [+8.0, +9.7] | 0.33 |", M9),
    ("18, B14", "S: step 5 → 2", "0.44", "| R3(5) → R3(2) | −2.5 [−3.2, −1.9] | +5.7 [+5.0, +6.4] | 0.44 |", M9),
    ("18, B14", "S: step 2 → 0", "0.32", "| R3(2) → R3(0) | −1.2 [−2.2, −0.3] | +3.8 [+2.6, +5.0] | 0.32 |", M9),
    ("18, B14", "S: strict last step", "−0.9 [−1.8, +0.05]", "−0.9 [−1.8, +0.05]", M9),
    ("15", "Patience range", "12 to 27 min", "12 to 27 min", TC),
    ("15 notes", "Lyft delay range (slide: about 5 to 12 min)", "5.3 to 12 min", "5.3 to 12 min", TC),
    ("15", "Threshold ranges", "10 to 20 min; 0 to 5 min", "R2 10–20, R3 0–5", TC),
    # ---- v0.4 additions (28 Nov): outcome definition, today's practice, compute units, slide wording ----
    ("3, 10", "Measure: a van or a Lyft at the curb counts as reached", "van or Lyft, curb arrival, within 20 min", "not reached by a vehicle (van or Lyft, curb arrival) within **20 min**", "docs/technical/scenario_methodology.md"),
    ("2", "A dispatcher sends the Lyft (today's practice)", "dispatcher can send a Lyft", "the dispatcher sends the Lyft", "docs/technical/scenario_methodology.md"),
    ("2 notes", "Shuttle office's stated rule (unverified, not modelled)", "about 14 min without a van assignment", "transfer when a request has gone 14 min without a van assignment", DL),
    ("5, 8", "Booking lag; Lyft delay median and P90", "2 min; 8 min; 15 min", "lag 2 min → arrival after a lognormal delay (median 8, P90 15)", "docs/technical/scenario_methodology.md"),
    ("12", "Speed pass mark (M5a gate, fixed in advance)", "15 min", "Median night ≤ 15 min", CC),
    ("11", "Busy row nights", "26 on busy nights", "26 (r00–r25; D-62)", FN),
    ("14, 22", "Greedy + predicted wait beats the optimizer alone at", "11.4 bookings per 100 (cheapest tested rule)", "| G + R2(15) | 19.0 | 11.4 |", M9),
    ("17", "Transferred riders who give up before the Lyft, all three bad (best rules)", "about 2 in 3 (64.4%, 69.2%)", "| R3(2) | **−1.0 [−2.0, −0.06]** | +7.1 [+5.6, +8.6] | 6.1 | 0.17 [0.01, 0.33] | 64.4 |", M9),
    ("18", "Threshold sweep evenings", "29 (one dropped after a failed check)", "30 / 29 / 26 (r18 dropped", M9),
    ("17 notes", "Impatience alone, best rule", "8.2 to 4.6", "4.6 [3.5, 5.6]", FN),
    ("16 notes, B4", "M8: predicted-wait rules beat no Lyft", "all 7 settings (base + six changes)", "in **all 7 settings**", TC),
    # v0.6 additions: slide 19 (M10, full evenings) and slide 20 (MP-1 pilot), B19 status
    ("19", "Cap per evening", "11", "cap of 11 Lyft handovers per evening", M10),
    ("19", "Cap as share of R1(10) uncapped bookings", "0.85 of 12.77", "| R1(10) | 22.36 | 25.6 | 12.21 | 7.6 | 12.77 |", M10O),
    ("19", "Not reached in 20 min, After 10 min + cap", "22.0%", "| R1(10)+cap11 | 22.0 | 25.28 | 12.26 | 5.56 |", M10O),
    ("19", "Not reached in 20 min, Predicted wait + cap", "19.0%", "| R2(15)+cap11 | 19.01 | 21.31 | 11.91 | 6.03 |", M10O),
    ("19", "Bookings per 100 (cap)", "5.6 / 6.0", "| R1(10)+cap11 | 22.0% | 25.3% | 12.3 | 5.6 | 9.3 | 10.3 |", M10),
    ("19", "P90 wait (cap)", "12.3 min / 11.9 min", "| R2(15)+cap11 | 19.0% | 21.3% | 11.9 | 6.0 | 10.1 | 10.6 |", M10),
    ("19", "Primary difference, R2(15)+cap11 minus R1(10)+cap11", "3.0 points fewer (2.0 to 4.0)", "| -3.0 | -3.99 | -1.96 |", M10O),
    ("19", "Bookings difference per 100", "0.5 more (0.1 to 0.9)", "| P2 | Lyft bookings per 100 requests | +0.5 | +0.1 to +0.9 |", M10),
    ("19 notes", "P90 difference", "-0.4 [-0.9, +0.2]", "| Sensitivity | Passenger P90 wait, min | −0.4 | −0.9 to +0.2 |", M10),
    ("19 notes", "15-min measure", "-4.0 [-5.4, -2.4]", "| Sensitivity | Not reached within 15 min, points | −4.0 | −5.4 to −2.4 |", M10),
    ("19 notes", "Strict version, 27 evenings", "-3.1 [-4.2, -2.0]", "| Strict, 27 evenings | P1 | −3.1 | −4.2 to −2.0 |", M10),
    ("19 notes", "Cancel after transfer under the cap", "49% / 32%", "49% for R1(10)+cap11, 32% for R2(15)+cap11", M10),
    ("19 notes", "Equivalence with M7", "9 of 9", "All 9 uncapped runs", M10),
    ("19 notes", "Failed checks, main", "2 of 60", "2 of 60, both", M10),
    ("19 notes", "Pilot gap (origin)", "about 9 points (32.1% vs 41.1%)", "| Gap | about 9 points | 3.0 points (2.0 to 4.0) |", M10),
    ("20", "Flat cap B3: bookings, not reached, P90, median", "2.7; 42.4%; 18.8 min; 8.85 min", "| `R1(10)+B3` (flat cap, 3/night every night) | 2.7 | 42.4 | 18.8 | 8.85 |", MP1),
    ("20", "Month90: bookings, not reached, P90, median", "2.7; 42.3%; 18.5 min; 8.95 min", "| **`R1(10)+Month90` (shaped, 2-4/night by weekday)** | **2.7** | **42.3** | **18.5** | 8.95 |", MP1),
    ("20", "Per-night caps by weekday", "Sun 2, Fri 4, others 3", "giving each night a cap of 2 (Sun), 3 (Mon/Tue/Wed/Thu/Sat) or 4 (Fri)", MP1),
    ("20 notes", "T07 total Lyft riders (denominator)", "10,821", "10,821", MP1),
    ("20", "Monthly total", "90", "90-transfer monthly total", MP1),
    ("20 notes", "Weekday Lyft riders/day: Mon, Fri, Sun", "393, 496, 229", "| Monday | 4 | 393 |", T07),
    ("20 notes", "Friday rate", "496", "| Friday | 4 | 496 |", T07),
    ("20 notes", "Sunday rate", "229", "| Sunday | 4 | 229 |", T07),

]

def norm(t):
    t = t.replace("−", "-").replace("–", "-").replace(" ", " ")
    return re.sub(r"\s+", " ", t)

deck_text = norm("".join((DECK / f).read_text() for f in ("build_deck_v0.6.js", "speaking_script.md", "slide_explanations.md")))
cache = {}
out, bad = [], 0
for where, what, shown, needle, src in ROWS:
    text = cache.setdefault(src, norm((ROOT / src).read_text()))
    ok_src = norm(needle) in text
    first = norm(shown.split(" (")[0].split(" / ")[0].split(";")[0].split(",")[0].replace("+", "").strip())
    first = first.split(" ")[0]
    ok_deck = first.replace("about", "") in deck_text or first.lstrip("-") in deck_text
    bad += (not ok_src)
    out.append(f"| {where} | {what} | {shown} | `{needle}` | `{src}` | {'yes' if ok_src else '**NO**'} | {'yes' if ok_deck else 'check'} |")

head = """# Numbers check (final deck, draft v0.6, 30 Nov 2026)

Generated by `check_numbers.py` (run from the repository root). Slide numbers follow v0.6 (23 core slides; 19 and 20 are the Lyft-cap addendum; backups B1 to B20 on slides 25 to 44). v0.6 adds rows for slide 19 (M10, full evenings) and slide 20 (MP-1 pilot); rows written for v0.4 that cited the takeaways as slide 20 now say 22. Earlier: in v0.4 the freeze timeline moved from slide 10 to B20. New in v0.4: the outcome definition, the speed pass mark and the slide-17 share of riders who give up. For each number on a slide or in the speaker notes:
the slides where it is used, the value as shown, the exact string found in its source note, the source, whether the
string was found in the source (after normalising minus signs and dashes), and whether the value's leading figure
occurs in `build_deck_v0.6.js`, `speaking_script.md` or `slide_explanations.md` (a coarse check; "check" means read it by eye).

**Result:** {n} numbers checked; {bad} not found in their source.

Numbers that are not in this table:
- slide counts, timings and word counts (this package);
- decision IDs and dates of decisions (decision_log.md, checked by reading);
- rounded spoken forms ("about six points", "about an hour", "twenty-four to sixteen percent") of numbers that are in the table.

Known wording points (not number errors):
- **Freeze order of M5b.** design_decisions.md §7 says git timestamps prove the freeze came first. The frozen file's commit `e84f73b` is dated 11 Nov 10:00 ET, after M5b group A launched at 02:41 ET (m5b_run_record). The order is shown by the frozen file's SHA-256 (`ed2e7d71c937…`), recorded in every run manifest and matching `e84f73b`. The deck says "frozen before any run" and does not cite git timestamps.
- **"18+ min".** A mean of daily 90th percentiles (18.19 min), shown as "1 in 10 picked-up riders waited 18+ min on an average April day".
- **"47%".** 23,843 / 50,297 = 47.4%; the p07 brief's pooled share of the four digitized statuses is 47.3%. Both round to 47%.
- **Slide 13 "2.1 points worse (0.5 to 3.8)"** is +2.08 [+0.50, +3.78] rounded to one decimal; "Inconclusive" = the frozen reading "inconclusive at this scale" (the non-inferiority bar, upper bound < +2, was not met).
- **"56–74%"** (v0.1 said 55–75%) is the range of the M8 cancel-before-Lyft shares for the grey rules with impatient riders or a slow Lyft (mean over nights of each night's share, M8 §5). figure_notes.md still says 55–75%; it is outside this folder and was not edited.
- **"−2.19 [−4.53, +0.21]"** was computed by the main session on 26 Nov from `outputs/sim/m5/m5b/comparison_preview_per_night.csv` (exploratory) and is recorded only in the review fix list so far.
- **Takeaway 1 "about 6 more requests in 100"** = −6.35 points; "11.4 Lyft bookings per 100" = M9 G4, the cheapest tested rule that lets greedy beat the optimizer alone (not a break-even).
- **Signs (v0.4).** Figures A, C, E and G and slides 11 to 17 show differences with positive = more requests reached (better); the results notes and the backup tables keep negative = fewer missed = better, and each backup table says so in its header.
- **Slide 17 signs.** The M9 J effects are shown with the sign flipped (positive = more riders reached than vans only), as in Figure E; the source strings carry the note's sign.
- **B20 timeline (slide 10 in v0.3).** Positions within a day are schematic; dates and times come from the rows above.
- **Machine.** tests_and_compute.md §3a (corrected 27 Nov): one Apple M4, 10 cores (4 performance), 16 GB; most grids ran 8 workers.

| Slides | What | Shown | String in source | Source | In source | In deck/script |
|---|---|---|---|---|---|---|
"""
(DECK / "numbers_check.md").write_text(head.format(n=len(ROWS), bad=bad) + "\n".join(out) + "\n")
print(f"{len(ROWS)} rows, {bad} not found in source")
for r, o in zip(ROWS, out):
    if "**NO**" in o or "| check |" in o:
        print(o)
sys.exit(1 if bad else 0)
