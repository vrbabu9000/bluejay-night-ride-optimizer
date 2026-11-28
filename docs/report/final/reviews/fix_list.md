# Fix list after review round 1 (26 Nov 2026)

Sources: `professor_review.md` (instructor-role review, AI-written) and `fact_check.md` (independent fact check). Each item below was checked by the main session against the notes, the decision log or saved outputs before being accepted. Items marked DECLINED or TEAM are not to be applied.

## Facts established by the main session (use these exact values)
- **Order of the M5b freeze:** runs began 11 Nov 02:41 ET; the frozen preregistration was committed in `e84f73b` at 10:00 ET. Proof of order: its SHA-256 `ed2e7d71c937…`, recorded in all 300 M5b run manifests and identical to the committed file; the runner refused to start on an unfrozen file. Git does not prove the order.
- **5 vs 6 vans, C − G gap (exploratory, computed 26 Nov from `outputs/sim/m5/m5b/comparison_preview_per_night.csv`, same 30 evenings, paired bootstrap as preregistered):** gap at 5 vans minus gap at 6 vans = −2.19 pp [−4.53, +0.21]. The interval includes 0: the design does not show that the MILP's lead grows from 6 to 5 vans. The busy-load row (−12.47 [−14.78, −10.10]) uses different evenings, so it is not paired with the base row; its interval does not overlap the base row's (−6.35 [−8.65, −4.17]), so a larger lead at busy load is clear descriptively, but it was not a preregistered comparison.
- **Solve time is not simulated (D-46, `scenario_spec.md` §17):** a plan takes effect at the moment it is computed, and wall time never changes a plan. At normal load this is harmless (a full evening takes a median 8.5 min of computing, M6). On busy nights one re-plan can take minutes (385 s median with 7 riders aboard, design_decisions §4) and a busy first hour took a median 60.6 min of computing (worst 23.3 h). So busy-night results describe a dispatcher that could not keep up in real time: read them as an upper bound on what exact re-planning could achieve.
- **"Predicted wait" for a pending request** is its tentative ETA: the cheapest feasible single insertion, computed outside the solver (`model_design.md` lines 141, 201). The predicted-wait rules read it.
- **K = 3 check:** M5a solved 8 epochs with K = 3 and K = 4; K = 4 planned differently in 1 of 8 (`m5a_compute_2026-11-10.md`, "K = 4 coverage").

## Report (`docs/report/final/`) — MUST
1. §5: remove "also committed to git before its first run"; use the freeze facts above.
2. Table 1, §2, Appendix C: the midterm "referee review" was written by an AI agent playing the instructor's role, not by Prof. Kearsley. Attribute it as such, or drop it from the professor's-questions table (keep only his real comments: proposal feedback, the midterm-era "MILP vs greedy" question, the 25 Nov review).
3. AI disclosure: remove "every use is logged" for tools not in `docs/ai_use_log.md`; keep "OpenAI Codex" only with a bracketed TEAM note `[team to confirm Codex use]` (do not delete it: the team may have used it). Remove "the criteria and every design decision were made by the team": say AI drafted designs and criteria (M5c, M5d criteria; M7 scope cuts; M8 ranges were chosen by AI per the log), the team reviews them, and D-51 confirmation and D-63–D-66 are still proposed.
4. Add an explicit statement that holding C fixed (D-51 confirmation) and D-63, D-64, D-65, D-66 are proposed, pending team approval.
5. Results §6.1: the MILP answer to "when does it beat greedy": better in every tested condition (narrow range: 5–6 vans, load × 1.0–1.3; greedy never tied). Replace any claim that the lead grows with fewer vans by the exploratory paired number above; the busy-load contrast is descriptive. Figure A's caption may keep the approved title sentence only if followed by this hedge.
6. Limitations §8: add solve time not simulated (upper-bound reading on busy nights); Lyft supply unlimited; base case assumes every rider accepts Lyft (p_c = 1); K = 3 cap checked on 8 epochs only; M8 has no multiplicity control (descriptive); the shuttle office's stated 14-minute practice (R4(14, 6), P-13) not modelled.
7. ±2 pp: define it once as the margin for "no worse" (non-inferiority/equivalence), never as "no real difference"; "reached more riders" means the 95% upper bound is below 0.

## Report — SHOULD
8. M8 wording (abstract, §6.5): R1(10) loses its effect under impatient riders, slow Lyft and lower acceptance; R1(15) keeps a small effect (upper bound below 0) in 5 of 7 settings and loses it only with impatient riders and at 60% acceptance. Do not say "both fixed-wait rules lost their advantage".
9. Label the M7 per-rule effects (e.g. R3(2) −8.2 pp) as pre-specified estimates, not tests; H3 is the only confirmatory test.
10. C-F: the frozen reading on riders was "inconclusive at this scale", not "no"; the speed gate failed.
11. "Never fires": R1u(10) made 0 transfers on the M7 evenings; it did fire in the midterm pilot (8 times). Scope the claim.
12. "Each plan discloses which outcomes were already seen": true for M8 only; M7 plan and preregistration v2 do not. Fix the wording.
13. April labels: 24.5% Lyft share and 23.9 min ride P90 are DERIVED (23.9 is the mean of daily 90th percentiles).
14. C-F and C-S6 are not "settings of the same code": C-S6 needed a new code fingerprint (`1f318cef8ad4`).
15. "A sixth van does more than any Lyft rule": no paired interval exists across fleet sizes in the note. Say it descriptively with means (6 vans, no rule: 14.2% not reached; 5 vans, best rule: 15.6%).
16. "Ranking does not change": say "within the ranges tried, one assumption at a time".
17. Sign convention: Appendix E tables use negative = better; Figure E uses positive gain. State the convention in each caption.
18. Define "predicted wait" (above) where the rules are introduced.
19. Cancellation shares: 56–74% (M8 table) everywhere; say which definition (mean over nights vs pooled).

## Deck (`docs/presentations/final/deck/`) — MUST
D1. Add one core slide on the MILP, the graded centerpiece, after slide 6: in plain words plus a compact formulation (choose one candidate route per van or leave a request pending at a price; minimize waiting, riding and driving cost; exact over the candidate set; HiGHS; re-solved every 2 min and at each event). Text and a small formula are fine; no new chart. Answer, in its notes, the instructor's earlier points on weighted vs lexicographic objectives and time windows (from the report §4).
D2. Slide 6 and narration: every "exact"/"optimal" becomes "best among its candidate routes" (exact over the candidate set).
D3. Slide 8 and anywhere else: ±2 points is the margin for "no worse", not "no real difference".
D4. Speaking script s14, slide 14 notes, handbook: only "After 10 min" falls to zero with a slow Lyft and lower acceptance; "After 15 min" keeps a small gain except with impatient riders and at 60% acceptance.
D5. Slide 9 (Figure A) takeaway and notes: "better in every tested condition"; the larger lead at busy load is descriptive; the 5-vs-6-van difference is not shown (exploratory −2.19 [−4.53, +0.21]). Do not change the figure image (its title was approved by the user; flagged to the user separately).

## Deck — SHOULD
D6. Add to slide 15 (limits) or its notes: solve time not simulated (busy-night results are an upper bound); Lyft supply unlimited; base assumes everyone accepts Lyft.
D7. "12 Lyft trips per 100" → "12 Lyft bookings per 100 requests".
D8. 55–75% → 56–74%.
D9. 5- and 6-van rows run on the same evenings; remove "different random streams" for them.
D10. C-S6 is "fixed drop order when a van carries 6+ parties", not "when full".
D11. Script and slide 14 caption: "the order of the rules held within the ranges tried, one assumption at a time", not "does not change".
D12. Label R3(2) −8.2 as a pre-specified estimate (not a test); H3 is the one confirmatory test.

## DECLINED or left to the team
- Placeholders on slides 3 and 8 (VISUAL TO CONFIRM): kept; new visuals need the user's layout and wording approval first.
- Cost comparison of a van vs Lyft trips: out of scope (no financial modelling, D-45); say so if asked.
- Figure A's title wording: left as approved; flagged to the user.
- Codex in the AI disclosure: TEAM confirms.
- Arguing that the 20-min measure no longer rewards early transfer by construction: not applied as a claim; at most one hedged sentence citing the slow-Lyft setting (R3(2) still −5.8 [−7.0, −4.6]).
