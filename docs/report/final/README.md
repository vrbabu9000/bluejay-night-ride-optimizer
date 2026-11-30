# Final written report (draft 5, 30 Nov 2026)

`BlueJayNightRide_Final.pdf` is the team's final written report (22 pages: main text, references and the AI-use disclosure on pages 1 to 19; appendices A to E after them). It follows the midterm report's conventions (`docs/report/midterm/`): the ICML 2026 style, the same title block and author list, numbered references, evidence labels (OBSERVED, DERIVED, ASSUMED, DESIGNED, SIMULATED) and an AI-use disclosure with the syllabus's four items per use.

**Status: draft 5, 30 Nov 2026.** Draft 4 plus the equal-Lyft-cap re-run (M10); see "Revision draft 4 → draft 5". Draft 4 is archived in `versions/draft4_2026-11-28/`. **Draft 4 (28 Nov):** Draft 3 with the round-2 fixes (`docs/presentations/final/deck/reviews/fix_list_round2.md`, "Report"): new Figures 11 to 13 (G, F, H), one sign convention, Table 5 moved to the start of Section 5, decision-log codes out of the main text, a shorter abstract. Earlier drafts are in `versions/` (`draft1_2026-11-26/`, `draft2_2026-11-26/`, `draft3_2026-11-27/`). Open items are listed below.

## Build

```bash
docs/report/final/build.sh
```

Runs `make_report_figures.py` (result figures A–H), `fig_charts.py` and `fig_diagrams.py` (reused midterm figures), then pdflatex three times (TinyTeX, `~/Library/TinyTeX/bin/universal-darwin/`), with `.venv/bin/python`. It ends by listing any overfull or underfull boxes, undefined references and LaTeX warnings; the 28 Nov draft 4 build has none. The ICML style files are copied from the midterm folder. Courier is missing from this TinyTeX, so the typewriter font is Computer Modern (`\ttdefault`).

## Where the content comes from

| Report part | Source |
|---|---|
| Story, data, simulator, MILP, rules | the midterm report (condensed), `docs/technical/model_design.md`, `docs/technical/scenario_methodology.md` (v1.7/v1.8), `docs/technical/preregistration_v2.md` |
| Results | the dated notes in `docs/technical/research_notes/` (M4, M5, M5a–M5d, M6, M7, M8, M9) |
| Test chain, compute and run integrity | `docs/presentations/final/tests_and_compute.md` (checked against the notes it names) |
| Design choices explained | `docs/presentations/final/design_decisions.md` |
| Decision status | `docs/technical/decision_log.md` (D-51 confirmation and D-63 to D-67 approved by the team on 27 Nov; the report says they were approved after their studies ran) |
| AI-use disclosure | `docs/ai_use_log.md` |

`SOURCES.md` maps every number, section by section, to its note and section.

## Figures

| File | Made by | Shows |
|---|---|---|
| `fig_a_gap_by_condition` … `fig_h_thresholds` | `make_report_figures.py` | The eight presentation figures A–H, redrawn at print size from the same data files (`outputs/sim/m5`, `m7`, `m8`, `m9`) with the same layout, sign convention and value assertions as `docs/presentations/final/make_result_figures.py` (28 Nov). The report says "MILP" where the slides say "optimizer", and uses "requests" in axis labels. The slide titles are the first sentence of each caption |
| `d_system`, `d_transfer` | `fig_diagrams.py` (from the midterm; draft 4 relabels the timeline's lag span "ordering lag" instead of "(xfer_hold)") | system diagram; transfer timeline |
| `c_volume`, `c_assumed`, `c_phi` | `fig_charts.py` (copied unchanged from the midterm) | hourly counts; assumed distributions; convex wait penalty |

All figures follow `fig_style.py` (copied from the midterm): drawn at printed width (6.75 in full width, 3.25 in one column), included without `width=`, text 7 to 9 pt; `save()` reports fonts out of range and text overlaps (none on 26 Nov). The other PDFs in `figures/` are produced by the reused scripts and not used by this report.

## Open items for the team
- **Read and revise.** The report does not claim a team review. When the team has read and revised it, add that to the AI-use table (Table 8; a `% TEAM:` comment marks the row). Confirm the title and subtitle.
- **Codex (corrected 28 Nov):** the user has not used Codex; one team member may have. The report does not claim Codex use. A `% TEAM:` comment marks where to add it if that member confirms.
- Decide whether to add a tie clause to the dominance rule (labelled post-hoc) or keep reporting the six-van problem as found.
- Figure 6 (A) keeps its approved title, "The busier each van, the more re-planning pays", followed by a hedge in the caption.
- Page count is 22 (21 in draft 4, 20 in draft 3). If a limit applies, Appendix D and Table 5 are the first places to trim.
- Assign presenters and confirm who answers which section at the board.

## Revision draft 4 → draft 5 (30 Nov 2026)

Draft 4 is archived in `versions/draft4_2026-11-28/` (tex, pdf and `make_report_figures.py`). Only M10 was added (`docs/technical/research_notes/m10_results_2026-11-30.md`, D-68 proposed); nothing else changed:

1. **§6.3** ends its "predicted wait spends bookings better" paragraph with "An equal-cap comparison follows below" (it used to say an exactly matched baseline was not run) and gains a paragraph "Under the same Lyft cap, predicted wait still wins" (exploratory): Miles Zhou's pilot (about 9 pp at cap 5), then M10 on the M7 evenings (cap 11): −3.0 pp [−4.0, −2.0], +0.5 bookings per 100, dominates; strict agrees; cancellation shares; equivalence with M7 and what capping cost each rule.
2. **Tables.** Table 5 gains an M10 row (caption now 10 to 30 November); Table 10 (compute) and Table 11 (failed checks) gain M10 rows. The §6.2 run total stays "about 2,250 … 38 failed" with "M10 later added 69 runs and 4 explained failed checks", so it still matches the deck.
3. **One clause each** in the abstract, Section 8 (one cap value, five vans; M10 is exploratory), Section 9 (conclusion), Appendix C, Appendix D ("Plans, code and approvals": fingerprint `d86a748df9bd`, not yet approved), the AI-use table and the Responsibility paragraph (M10 design drafted by AI, not yet approved).
4. `SOURCES.md` has a "Draft 5 additions" section for every new number.
5. **Cross-check fix (30 Nov, same draft).** The revalidation against the deck and the midterm report found one stale count: §1 said "the ten tests … three exploratory follow-ups" and §5 "(M5a to M9-S)". With M10 these read "eleven tests … four exploratory follow-ups" and "(M5a to M10)". Every other headline number checked agrees with the deck and its results notes (`docs/presentations/final/deck/reviews/revalidation_v0.6_2026-11-30.md`).

Build clean (no overfull boxes, no undefined references, no LaTeX warnings); 22 pages. The figure PDFs are rewritten by every build (new timestamps only); none changed in content.

## Revision draft 3 → draft 4 (28 Nov 2026)

Draft 3 is archived in `versions/draft3_2026-11-27/` (tex, pdf and `make_report_figures.py`). Changes, by item of the round-2 fix list ("Report"):

1. **No review claim.** Table 8's last row no longer says the team "has still to read and revise"; it says "report text drafted by AI", with a `% TEAM:` comment to add the team's review once it has happened.
2. **Table 5 first.** The test chain now opens Section 5 ("we refer to each test by its code there"); Section 5's own text refers to tests in words where it can. A row "M5d, C vs G" adds the fresh-evening replication (base −7.60, busy −10.72). The table still lands at the top of page 9, one page after Section 5 starts, because Table 4 and Figure 5 fill page 8 and Table 5 does not fit beside them.
3. **D-codes.** Removed from Sections 1 to 9 (they now appear only in the AI-use Responsibility paragraph, with a footnote "D-nn entries are rows of the project's decision log", and in Appendix D). P-13 is now "recorded in the project's decision log". H3 is defined at first use; the hypothesis count is reconciled (four planned, H1 to H3 confirmatory at a Bonferroni level over three); H1, H2, H4 are named in Section 7.
4. **New figures.** Figure 11 (G, all three worse at once) in §6.4; Figures 12 (F, greedy vs MILP with Lyft rules) and 13 (H, threshold sweep) in §6.5, drawn at print size with assertions. F and H captions say "means only"; H's says it uses 29 evenings. Table 7 shrank to its two interval columns; the threshold table moved to Appendix E (Table 11) with "gain per booking (average)" and "extra riders per extra booking (step)" columns, and §6.5 names both.
5. **Sign convention.** Figures 6 (A), 8 (C) and 10 (E) are flipped to "more requests reached" (positive = better), as on the slides; D, F, H say "lower is better". Section 5 states the convention once; the per-caption sign warnings (Figure 10, Tables 12 and 13) are gone.
6. **Repetition.** "23.3 hours" appears once in the main text (§6.2); the §6.2 compute paragraph is one sentence pointing to Appendix D; the M5b git/time/SHA detail, the C-S6 fingerprint and the decision-status paragraph moved to Appendix D ("Plans, code and approvals"); Section 7's busy-evening and failed-check paragraphs are shorter.
7. **Abstract** cut from about 350 to about 240 words; "greedy insertion" defined in it; the six-vans-vs-five-vans sentence left the Introduction (it stays in §6.3).
8. **Smaller.** Table 2 cited in §1; Table 1 says "the MILP" and its AI-review row is gone (the review is described once, in Appendix C); "(xfer_hold)" removed from Figure 5; "p_c = 1" now "every rider accepts"; Figure 9's caption states the six-van result; "frozen plan" and "frozen reading" defined in Section 5.
9. **Kept.** No em dashes, no recommendation, no cost comparison, the round-1 fixes, no Codex claim. Also, following the 28 Nov figure notes, "about 11 bookings per 100" is now "11.4 bookings per 100, the cheapest tested rule; not a break-even" throughout.

Build clean (no overfull boxes, no undefined references, no LaTeX warnings); 21 pages.

## Revision draft 2 → draft 3 (27 Nov 2026)

Draft 2 is archived in `versions/draft2_2026-11-26/` (tex and pdf; `make_report_figures.py` unchanged). Changes:

- **M9 in the results (all exploratory).** New §6.5 with Tables 7 (G: rules under greedy, 5 vans) and 8 (S: threshold sweep): predicted-wait rules help more under greedy; G + R2(15) reaches more riders than C with no Lyft at 5 vans (−4.8 [−6.2, −3.5]) at 11.4 bookings per 100, so re-planning is worth about 11 bookings per 100 on this measure; no rule matches at 6 vans (main version; G + R3(2) borderline in strict). Threshold sweep: monotone, diminishing returns (0.47 → 0.33, 0.44 → 0.32), no best threshold, a cost choice (D-45).
- **Joint worst case next to M8.** §6.4 retitled "Sensitivity: one at a time the ranking holds; all at once the gain nearly vanishes"; new paragraph on M9-J (R3(2) −1.0 [−2.0, −0.06], not in strict; R2(15) a tie; R1 rules slightly worse in point estimate; 64–86% of transferred riders cancel; roughly additive, +7.1 vs +8.2 summed) and a three-part reading: one at a time holds, all together nearly gone, ranking of families survives, size does not.
- **Abstract, §1 (takeaway, answers in brief, what is new), Table 1, §4.2 (G with predictive rules via the D-67 wrapper), §8 limitations, §9 conclusion** updated for M9. The abstract now states the R1 losses as counts (R1(10) in 4 of 7 settings, R1(15) in 2).
- **Test chain.** Table 5 now gives, for each of M5a to M9-S, the question, what was held fixed, what was varied, what it showed and the kind of evidence; a paragraph after it lists the uncalibrated assumptions and how far each was moved (tests_and_compute §1, §2).
- **Compute and run integrity.** Short paragraph in §6.2; Appendix D rewritten as "Compute and Run Integrity": per-test compute table (Table 10), what was painful and why (busy nights, why cores do not help, memory, two speed-ups that failed their bars, laptop sleep and hibernation with deterministic resume, 8-way slowdown, D-46 solve time not simulated, the M5b pause rule), and a failed-check table (Table 11) with the no-show pattern, the diagnosis tool, counts per test, the one unexplained M9 case with two untested hypotheses, and the strict versions. §7's failed-check paragraph mentions the M9 case.
- **Approvals.** D-51 (confirmation) and D-63 to D-67 are approved (27 Nov); "proposed / pending" removed from §5, §6.1, §9, the AI-use table (Table 9) and the Responsibility paragraph, which say the approvals came after the studies ran.
- **Codex.** "[team to confirm Codex use]" replaced by "The team also used OpenAI Codex during the project", with the statement that the AI-use log records the use but does not itemise Codex tasks, and a `% TEAM:` comment. *(Withdrawn in draft 4, 28 Nov: Codex use is unconfirmed, so draft 4 makes no Codex claim.)*
- Kept every draft-2 fix (fix_list items 1 to 19); no "the gap grows" claim added. 322 tests (26 Nov) added beside the 290 in §5.

Page count rose from 17 to 20. Build clean (no overfull boxes, no undefined references, no LaTeX warnings).

## Revision draft 1 → draft 2 (26 Nov 2026)

Applied from `reviews/fix_list.md` (items 1 to 19), which the main session checked against the notes, the decision log and saved outputs. Draft 1 is not kept in the folder; the changes are:

- **§5 freeze order (1, 12).** Removed "committed to git before its first run". The M5b order is now proven by the hash: runs began 11 Nov 02:41 ET, the frozen file was committed (`e84f73b`) at 10:00 ET, and its SHA-256 is in all 300 run manifests. "Each plan discloses outcomes already seen" is now scoped to M8.
- **AI-written midterm review (2).** Table 1, §2, §6.3 and Appendix C now say that review was written by an AI agent in the instructor's role, not by Prof. Kearsley; its row is moved to the end of Table 1 under "Not the professor".
- **AI disclosure (3).** "Every use is logged" now covers Claude Code only; Codex kept with "[team to confirm Codex use]". The Responsibility paragraph and Table 7 say AI drafted the M5c and M5d criteria, made the M7 design and scope cuts and chose the M8 ranges, and that the report is an AI first draft the team has still to revise.
- **Decision status (4).** New paragraph in §5, plus §6.1, §9 and the disclosure: D-51 (confirmation) and D-63 to D-66 are proposed, pending team approval.
- **MILP vs greedy answer (5).** Abstract, §1, Table 1, §6.1 (new subsection title), Figure 6 caption and §9: better in every tested condition (5 to 6 vans, load ×1.0 to 1.3; greedy never matched it); the 5-vs-6-van difference is not shown (exploratory, −2.19 pp [−4.53, +0.21]); the larger busy-night lead is descriptive.
- **Limitations (6).** Added: solve time not simulated (busy nights are an upper bound; also one sentence in §4 and §6.2), Lyft supply unlimited and p_c = 1, K = 3 checked on 8 moments, M8 without multiplicity control, the office's R4(14, 6) practice not modelled.
- **±2 pp (7).** Defined once in §5 as the margin for "no worse"; "no real difference" removed from Figure 6's caption and its in-figure label (now "Agreed margin (±2 pp)"; Figure 8's label now "±2 pp margin").
- **M8 wording (8, 16).** R1(10) loses its effect with impatient riders, a slow Lyft and lower acceptance; R1(15) keeps a small effect in 5 of 7 settings. "Does not change" is now "held within the ranges tried, one assumption at a time".
- **Labels (9, 10, 11, 13, 14).** M7 per-rule effects are pre-specified estimates (H3 the only confirmatory test). C-F on riders: "inconclusive at this scale". R1u(10) "made no transfers on the M7 evenings" (it fired 8 times in the midterm pilot; Figure 9's in-figure note updated). 24.5% and 23.9 min are DERIVED in §1 and Table 2. C-S6 needed a new code fingerprint; Figure 8's C-S6 label now reads "Fixed with 6+ parties".
- **Other (15, 17, 18, 19).** "A sixth van does more than any Lyft rule" is now a descriptive comparison of means (14.2% vs 15.6%, no interval, costs not compared). Sign conventions stated in the captions of Figure 10 and Tables 9 and 10. "Predicted wait" defined in §4.3 and the Table 4 caption (tentative ETA for pending requests). The 56–74% range says it is the mean over evenings.

Declined or left to the team, as listed in the fix list: no cost comparison of a van against Lyft (out of scope, D-45); Figure 6's title wording left as approved; Codex left for the team to confirm; no claim that the 20-minute measure no longer rewards early transfer by construction. Deck items (D1 to D12) are handled separately in `docs/presentations/final/deck/`; the deck's figure images (`docs/presentations/final/make_result_figures.py`) still carry the old labels "No real difference (±2 pp)" (A), "Fixed when van is full" (C) and "never fired" (D).

The page count rose from 16 to 17.
