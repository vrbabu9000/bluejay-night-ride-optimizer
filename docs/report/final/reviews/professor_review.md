# Instructor-style review: final report and final deck (first drafts)

Reviewer stance: Prof. A. J. Kearsley, read as the course instructor. Read 26 Nov 2026 from `BlueJayNightRide_Final.pdf` (16 pp., with `.tex`), `BlueJay_Final_draft_v0.1_preview.pdf` (28 slides), `speaking_script.md`. Numbers were not re-checked; a separate review does that.

## Overall verdict

The report answers my questions directly, in the order I asked them. Table 1 is the right device. The MILP is stated correctly, "exact" is qualified the way I asked, and the evaluation (same evenings, frozen plans, paired bootstrap, a margin, compute measured blind) is better than most graduate work I see. Failures are reported, not buried. Of the three issues that matter most, two are in the report: (1) it never says the simulated clock stops while the MILP solves, which changes how to read the busy-night results; (2) the "gap grows with load" answer to my main question is drawn from rows the text itself says are not compared. The third is in the deck: it presents the optimizer's results without ever showing the optimizer, and the spoken script drops the "over its candidates" qualifier I warned about. Fix those, finish the two placeholder visuals, and this is a strong final.

## Findings, ranked

### 1. MUST: State the zero-latency assumption and what it means for busy nights
**Where:** Report Sec. 4 (decision cycle), Sec. 6.2, Sec. 8; deck slides 9, 11.
**Problem:** A plan computed at time τ takes effect at τ (model design D-46), but the report never says so. On busy first hours a single moment can need 385 s, longer than the 120-s re-plan interval, and one hour took 23.3 h. The −12 pp busy-night gap therefore belongs to a dispatcher that cannot run in real time on this hardware.
**Fix:** Add one sentence to Sec. 4: "Solves take zero simulated time; wall time is logged only." In Sec. 6.1/6.2 and the slide 9 caption, call the busy-night gap an upper bound for a real-time implementation. Add the point to the limitations list.

### 2. MUST: The "when does MILP beat greedy" answer rests on rows you say are not compared
**Where:** Abstract; Sec. 6.1 "Under what conditions"; Fig. 6; Table 1 row 2; slide 9 ("The busier each van, the bigger the gain"); takeaway 1.
**Problem:** The headline answer to my question is that the gap grows with load per van. Sec. 6.1 says the rows "are descriptive and are not compared formally". The five- and six-van rows use the same 30 evenings, so a paired difference-in-differences interval costs a few lines of code. The busy row uses different evenings and is confounded with them. The tested range is also narrow (5 or 6 vans; load ×1.0 or ×1.3), and you found no condition where greedy ties. That is also an answer, and it should be said.
**Fix:** Report the paired (C−G at 5 vans) − (C−G at 6 vans) interval and label it exploratory. Then state the answer as: "In every condition tested (5–6 vans, load ×1.0–1.3) C beat G. The gap was larger at 5 vans than at 6 [interval]. Lighter loads, where greedy may catch up, were not tested."

### 3. MUST: Put the MILP in the main deck, and keep the "exact" qualifier in the spoken words
**Where:** Slide 6; B2; script slide 6.
**Problem:** The graded centerpiece appears only in a backup slide, with no formulation. Slide 6 says "Picks the best set of routes exactly (a MILP)". The script says "picks the best combination exactly … solved to proven optimality each time", with no mention of the candidate set. This is the phrasing I said would get you shouted at.
**Fix:** One main slide (it can replace the slide 3 placeholder or follow slide 6) with the set-partitioning model (eq. 1), one line on the cost (φ, 0.5·ride, 0.1·km, guardrail penalty Ψ), postponement price π = b + M, and the sentence "exact MILP over a restricted candidate set (≤3 new requests per van), solved repeatedly within a rolling-horizon heuristic". It should also say "weighted sum, Lyft not in the objective" and "no hard pickup window; ride guardrail G_r". Those were my proposal points (d) and (f), and the deck currently answers neither.

### 4. MUST: The ±2 pp band means two different things
**Where:** Report Sec. 5 vs Fig. 6 caption and Sec. 6.3; slide 8 ("Within ±2 points counts as no real difference"); slide 13, B6.
**Problem:** In Sec. 5, δ = 2 pp is a non-inferiority margin. The figures and slide 8 call ±2 "no real difference", which is an equivalence claim. Under that wording, R1(10) and R1(15) (−1.4 pp, intervals inside the band) are "no real difference". Yet Sec. 6.3 says "every rule that fired reached more riders than vans only".
**Fix:** Call the band "the agreed margin" everywhere. Say plainly that the R1 effects are detectable but smaller than the margin you set as practically meaningful.

### 5. SHOULD: Label the Lyft-rule headline as exploratory, and say what the one confirmatory test is worth
**Where:** Abstract (−8.2 pp); Sec. 1 "Answers in brief"; slide 13; takeaway 3.
**Problem:** The only confirmatory test in M7 is H3 ("a sixth van makes rules matter less"), and that was close to expected. The result the talk leads with, R3(2) at −8.2 pp and "predicted wait spends bookings better", is exploratory. The abstract and slides do not say so. Also, H3's average includes R1u(10), which never fired, so it adds zero to the average.
**Fix:** Add "(exploratory)" in the abstract sentence and a small tag on slide 13. Add one sentence in Sec. 6.3 saying H3 was the confirmatory claim and why the larger finding is not.

### 6. SHOULD: Show the primary measure no longer rewards transferring early by construction
**Where:** Sec. 6.3–6.4; Appendix C.
**Problem:** The midterm review's main point was that an early transfer plus a 2 + 8 min Lyft lands inside the threshold almost automatically. With 20 minutes that is still largely true (2 + P90 15 = 17 min). Your best answer is already in M8: under Lyft delay ×3/2, R3(2) still gains 5.8 pp. You do not use it as an answer.
**Fix:** Add two sentences to Sec. 6.4 making that argument explicitly, and one line in the slide 14 script.

### 7. SHOULD: Define the predicted wait for postponed requests
**Where:** Sec. 4.3, Table 4.
**Problem:** With K = 3, a backlog beyond three per van is postponed. The predictive rules then read a "tentative ETA" (cheapest single insertion, which ignores competition from other requests; model design §3). The report never defines it, yet R2/R3 fire on it, and it explains why R1u never fires.
**Fix:** One sentence in Sec. 4.3 and the Table 4 note. Mention that the K cap therefore shapes who gets transferred.

### 8. SHOULD: "A sixth van does more than any Lyft rule" needs an interval and a caveat
**Where:** Sec. 1 takeaway; Sec. 6.3 H3 paragraph; slide 13 caption; takeaway 3.
**Problem:** 9.6 vs 8.2 pp, with no interval. The comparison is paired on the same evenings, so one can be computed. A van and 12 Lyft trips per 100 requests also have different costs, and neither cost is modelled.
**Fix:** Report the paired interval for (6 vans, R0) − (5 vans, R3(2)) and add "costs not compared". Otherwise soften to "about as much as the best rule".

### 9. SHOULD: Missing limitations
**Where:** Sec. 8; slide 15.
**Problem:** Not listed: Lyft supply is unlimited and its delay does not depend on load; the base case assumes 100% acceptance; zero solve latency (Finding 1); K = 3 was checked on only eight moments; M8 has no multiplicity control across 28 intervals (the conclusions survive this, but say so); the operator's own stated rule (14-min dispatch wait, 6-min ETA; decision log P-13) is neither modelled nor mentioned, so no status-quo Lyft rule exists.
**Fix:** Add these items in one line each.

### 10. SHOULD: Sensitivity overclaims in the spoken words
**Where:** Script slide 14 ("Which rule is better is not [uncertain]"); slide 14 caption ("the order of the rules does not [move]"); report Sec. 1 "which rule is better does not".
**Problem:** M8 moves one assumption at a time, over ranges you chose, and was written after M7. The report's own Sec. 6.4 "Reading" is properly hedged ("within the ranges tried"). The script and caption are not.
**Fix:** Use "did not change within the ranges tried, one assumption at a time".

### 11. SHOULD: Placeholders and inconsistent labels in the deck
**Where:** Slides 3 and 8 ("VISUAL TO CONFIRM"); slide 7 title "Five ways" vs six rules in the report; C-S6 called "fixed when van is full" (slides 11, B1; script) although it triggers at 6+ parties in a 14-seat van; slide 11 script says C-F is "about fast enough" while slide 12 says it failed on speed; slide 14 plots "fewer not reached" (positive = better) while report Fig. 10/Table 9 use rule − R0 (negative = better).
**Fix:** Draw the two visuals or cut them. Call C-S6 "fixed in crowded vans (6+ parties)". Say "Four Lyft rules, plus Never", and note that R1u was dropped. Use one sign convention, and say it on the axis.

### 12. COULD: Slide readability
**Where:** Slides 9, 11, 13, 14.
**Problem:** Axis labels and annotations are too small for the room. The slide 14 y-label is a double negative ("Fewer riders not reached"). "pp" is never defined on a slide. Slide 7 shows the code name "xfer_hold" (also in report Fig. 5).
**Fix:** Use 18-pt minimum for chart text, "more riders reached (points per 100 requests)", a one-line "points = per 100 requests" on slide 8, and drop code names.

### 13. COULD: Report clarity
- Sec. 4.1: say whether c_vk includes riders already aboard (the text says "requests served by route k").
- Sec. 6.2: the C-F result on the 30 base first hours is listed in Table 5 but never reported.
- "Dial-a-ride" row of Table 1: "Partly answered" is fair. Say the evidence is that exact reordering is worth 1–2 pp, and that re-planning, not routing, carries the gain.
- Busy-cell r26: you report both versions. Good; keep it.

### 14. COULD: Status of decisions
B10 shows most results "Proposed". The report presents them as findings. Either confirm them before 1 Dec or say in one line that the team has reviewed them. I do not want to hear on the day that the team never agreed.

## What is done well (keep)
Table 1 mapping; the qualified "exact" sentence in Sec. 4.1; the weighted-versus-lexicographic paragraph; blind compute gates; refusing to move the 15-minute bar; fresh evenings for C-S6; the honest tie-clause problem; Sec. 8's "verification, not validation".
