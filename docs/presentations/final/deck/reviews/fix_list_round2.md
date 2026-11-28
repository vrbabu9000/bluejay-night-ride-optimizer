# Round 2 fix list (28 Nov 2026), vetted by the main session

Sources: four zero-context critiques in this folder (`critic_slides_01_11.md`, `critic_slides_12_21.md`, `critic_flow_and_graphs.md`) and `docs/report/final/reviews/round2_zero_context_review.md`. Each item below was checked against the deck, report and notes; items not listed were declined or deferred (see the end).

## Already done by the main session (shared figures, `make_result_figures.py`)
- **One convention for differences: positive = more riders reached.** Figure A flipped (optimizer minus greedy, now "+6 pp" with "optimizer better" to the right); Figure C flipped (shortcuts sit below 0, "higher is better"); Figure E y-label now "More riders reached within 20 min than vans only". Figure G already positive = better.
- **Levels: "lower is better"** cue on Figures D, F, H.
- **Figure C:** larger text; pass mark labelled "speed pass mark: 15 min"; 15.2 min shown; title now "On busy nights, no shortcut was both fast enough and as good"; "MILP" renamed "Optimizer".
- **Figure E title:** "One assumption at a time, the predicted-wait rules hold up".
- **Figure F:** joining lines removed (they implied a crossing at about 6.6 bookings); greedy "after 10 min" point added (10.7 bookings, does not beat the optimizer alone); title "With the right Lyft rule, greedy overtakes the optimizer alone"; side text names the cheapest tested rule (11.4 bookings).
- **Figure G:** title "Every rule's gain shrinks toward zero when all three go wrong" (no longer duplicates slide 17's header); legend "Base assumptions / Impatient riders only / All three worse together"; hidden marker lifted.
- **Codex:** the user did not use Codex; a teammate may have. No document may claim Codex use (report has a `% TEAM:` comment). Do not reintroduce it.

## Deck (v0.3 to v0.4)
1. **Define the outcome and today's practice early (slide 2 or 3).** One line: what Night Ride is, and that "better" means fewer ride requests not reached within 20 minutes. Check in the notes how a Lyft pickup counts (reached or not) and say it; if the notes do not settle it, say so in the handbook, not on the slide.
2. **Slide 9 becomes a roadmap**: four or five plain questions, no test codes, no dates, no answers. The full chain table stays in B3/B4 (fix the M8/M9 date mismatch between slide 9 and B4).
3. **Slide 10 becomes "How we judge better"**: keep the three cards; add the outcome definition and a one-line key for the evidence tags (confirmatory = pass mark fixed before the run; sensitivity = assumptions moved; exploratory = planned after earlier results were seen). Move the timeline to a new backup. Banner: replace "could not have been tuned" (overclaims: M8 and M9 were planned after M7 was seen) with "Every pass mark was written down before its test ran."
4. **Slide 3:** the locked needle must point at "optimizer", not at "greedy"; do not bold rules 4 and 5 before any result.
5. **Codes and jargon off core slides:** MILP (except slide 7, defined once as "mixed-integer linear program"), "pp" (say "points"), C/G, M5b/M7/M8/M9 on slide faces, "xfer_hold", Greek symbols, the R1u footnote on slide 13 (say "a sixth rule, 'after 10 min with no van assigned', never fired"). Use "the optimizer" everywhere. Name the no-Lyft rule "Never (vans only)" once on slide 8 and keep it consistent. Riders vs requests: use "requests" for the measure.
6. **Slide 6:** the picture must show the difference: a new request arrives; greedy inserts it without changing earlier plans, the optimizer re-plans every van. A simple native diagram is fine.
7. **Slides 4 and 5:** the script must explain each chart shown (slide 4's hourly bars; slide 5's party-size panel and both dashed lines), or the panel moves to backup. Add "every rider accepts a Lyft offer" to slide 5's assumptions.
8. **Slide 11 (Figure A, now flipped):** add "first hour of service, no Lyft, 30 evenings; bars are 95% intervals" on the slide; say aloud what the ±2 band is.
9. **Slide 12:** one time unit on the slide (minutes of computing per hour of service; mention the 23.3-hour worst night as "one busy hour took 23 hours to simulate"); the slide header and figure title must not repeat; script explains why 15 min is the pass mark. Clarify busy nights: the optimizer-vs-greedy result on busy nights stands (first hour); the Lyft-rule results are normal nights only. On slide 19 replace "upper bound" with "best case for the optimizer".
10. **Slide 13:** introduce the phrase "predict, don't wait" here; explain the hollow markers and the line ("the best trade-off so far"); the CONFIRMATORY tag's side note must not contradict it (say: "the 6-van comparison was the pre-registered test; the rule-by-rule numbers are estimates").
11. **Slide 14 (Figure F):** takeaway and script: "With a predicted-wait rule, greedy beats the optimizer with no Lyft. The cheapest tested rule needs 11.4 Lyft bookings per 100 requests." Never "about 11" as a break-even. Fix the script line that says rules reach "eleven and a half and almost fourteen more riders" (clashes with the bookings axis); say "11 to 14 points fewer requests missed".
12. **Slide 15:** "unaffordable" to "too slow to simulate"; fix the "Where" references (busy nights: slides 11, 12); say "5 min" consistently with the script (or say 5.3).
13. **Slides 16 to 18:** one message per slide; no header that repeats the figure title. Slide 17: on screen, "about 2 in 3 riders handed to Lyft give up before it arrives". Slide 18: say why 29 evenings (one dropped after a failed self-check).
14. **Slide 19:** define TransLoc (the vendor dispatch software Night Ride uses) and reword "which also re-plans" so it does not undercut the greedy comparison.
15. **Takeaway 3:** the script must keep "one assumption at a time".
16. **Backups:** every table of differences says its sign in the header ("negative = fewer requests missed = better") or is flipped to positive = better; B10, B12, B13, B14 must not contradict slides 11 and 17 without saying so.
17. Update `speaking_script.md` (keep 18 to 20 min), `slide_explanations.md`, `check_numbers.py` (0 missing), README. Build **v0.4** (keep v0.3).

## Report (draft 3 to draft 4)
1. **Table 9's last row:** delete "AI-drafted first revision that the team has still to read and revise". Leave a `% TEAM:` comment to state the team's review once it is done. Do not claim a review that has not happened.
2. **Table 5 (test chain) earlier**, before the first use of any test code; add the fresh-evening replication row (C minus G on r30 to r59: base −7.60, busy −10.72; `m5d_results_2026-11-21.md`).
3. **D-codes:** footnote at first use ("D-nn entries are rows of the project's decision log"); drop D-codes where the sentence reads the same without them. Define H3 at first use; make the hypothesis count consistent (p8 vs p15).
4. **Add Figures G (§6.4, "All three worse at once"), F and H (§6.5)** at print size, in the report's figure style (`make_report_figures.py`, with assertions like the others). Captions say "means only" for F and H, and that H uses 29 evenings (so its 15-min and 2-min values differ slightly from Table 6). Then shrink Table 7 to its interval columns and move Table 8 to the appendix; in Table 8 name both "gain per booking (average)" and "extra riders per extra booking (step)".
5. **Sign convention:** mirror the flipped Figures A, C and E in the report's print versions. State once in §5: figures show differences as "more requests reached" (positive = better); tables report changes in the share not reached (negative = better). Drop per-caption sign warnings that this makes redundant.
6. **Cut repetition:** "23.3 hours" once in the main text; §6.2's compute paragraph to one sentence pointing to Appendix D; move git hash, timestamps, SHA, fingerprint and the decision-status paragraph to Appendix D.
7. **Abstract** to about 200 words; define "greedy insertion" at first use; move "six vans beat five vans plus the best rule" out of the introduction's takeaway.
8. Smaller: cite Table 2 in the text; Table 1 "C" to "the MILP" and drop its AI-review row; remove "xfer_hold" from Figure 5's caption or label if editable; "p_c = 1" to "every rider accepts"; Figure 9 caption: state the six-van result instead of "(see text for six)"; define "frozen reading" at first use.
9. Keep: no em dashes, no recommendations, no cost comparison (D-45), every number traced (SOURCES.md), the round-1 fixes. Archive draft 3 to `versions/draft3_2026-11-27/` first. Build clean; report the page count.

## Declined or deferred
- **Removing source footers from slides:** kept (small, for the instructor's traceability).
- **Recolouring Figure D by rule type:** deferred; the colour marks the best trade-off line, which the slide will now say in words.
- **Same axes on slides 13, 14, 18:** deferred; the ranges differ (6 vans, greedy at 30%), and forcing one range shrinks the 6-van panel.
- **Intervals on Figures F and H:** not added; captions and notes say "means only" and the intervals are in the backups / tables.
