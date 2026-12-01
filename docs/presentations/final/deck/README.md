> **v0.7 (30 Nov 2026), the deck to present:** `BlueJay_Final_v0.7.pptx` (preview `BlueJay_Final_v0.7_preview.pdf`) is the team's redesign of v0.5 with the v0.6 changes (slide 19 on full evenings, slide 20 scope line, B19 status) and the five revalidation fixes applied by `make_deck_v0.7.py`. It has 48 slides: four opening slides come first, so core slide n sits at position n + 4 (slide 1 at 5), the divider at 28, and B1 to B20 at 29 to 48. Every change, and the points left for the team: [`reviews/changes_v0.6_to_v0.7.md`](reviews/changes_v0.6_to_v0.7.md). Script and handbook follow v0.7. Team pack: `../team_share/v1.2/`.

> **v0.6 (30 Nov 2026):** `BlueJay_Final_draft_v0.6.pptx` (preview `…_v0.6_preview.pdf`), built by `build_deck_v0.6.js`. Only the edits the full-evening Lyft-cap re-run (M10, `research_notes/m10_results_2026-11-30.md`, D-68 proposed) required: slide 19 rebuilt with the full-evening numbers, one scope line on slide 20, and backup B19's status table. Every other slide and every slide number is as in v0.5 (checked: slide text and images identical). Exact list for anyone re-editing the slides: [`reviews/changes_v0.5_to_v0.6.md`](reviews/changes_v0.5_to_v0.6.md). `speaking_script.md` and `slide_explanations.md` follow v0.6. Team pack: `../team_share/v1.1/`.

# Final presentation, draft v0.4 (28 Nov 2026)

> **v0.5 (29 Nov 2026, Miles):** `BlueJay_Final_draft_v0.5_lyft_addendum.pptx`, built by `build_deck_v0.5_lyft_addendum.js` (a fork of `build_deck.js`, which is unchanged and still writes v0.4). It adds two exploratory slides on a Lyft budget after slide 18 (now slides 19 and 20; limits, takeaways and closing are 21 to 23; backups B1 to B20 are 25 to 44). `speaking_script.md` and `slide_explanations.md` now follow v0.5 and name the presenters (P1 Irfan, P2 Youzhi, P3 Vignesh, P4 Miles); their v0.4 text is in git history. `numbers_check.md` still covers v0.4 only: the slide 19 and 20 numbers were checked by hand against `research_notes/miles_lyft_budget_results.md`. The team prep pack is in `../team_share/v1.0/`. The rest of this README describes v0.4.

The talk is on **Mon 1 Dec 2026**. This is a content draft for the team. v0.4 applies the vetted round-2 review list (`reviews/fix_list_round2.md`, critiques in `reviews/`): the outcome is defined early, slide 9 is a roadmap, slide 10 says how we judge "better", slides 4, 6 and 8 are native diagrams, and codes are off the core slides; see "v0.3 → v0.4" below. The v0.1 to v0.3 files are kept unchanged. It follows the midterm package's conventions and the BlueJayStyle look, and the designer owns the final visual polish.

## Files
| File | What it is |
|---|---|
| `BlueJay_Final_draft_v0.4.pptx` | Editable deck: 21 core slides, a backup divider (22) and B1 to B20 (23 to 42). Speaker notes on every slide list key points and **sources**. |
| `BlueJay_Final_draft_v0.4_preview.pdf` | The same deck rendered by LibreOffice. Fonts and wrapping may differ slightly from PowerPoint. |
| `BlueJay_Final_draft_v0.3.pptx`, `…_v0.3_preview.pdf`; `…_v0.2…`; `…_v0.1…` | Earlier drafts, kept for comparison. Not rebuilt: `build_deck.js` now writes v0.4. |
| `speaking_script.md` | Narration per slide, transitions, presenter roles P1 to P4 (for the team to assign), timings, presenter reference, Q&A jump table. |
| `slide_explanations.md` | Preparation handbook: purpose, how each test is told, evidence, sources, and likely questions with answers, per slide; plus Q&A on compute and failed checks. |
| `numbers_check.md` | Self fact-check: 218 numbers, each traced to the exact string in its source note (0 missing). |
| `build_deck.js` | Builds the PPTX. No simulation runs and no new chart image is drawn; diagrams are native shapes. |
| `check_numbers.py` | Regenerates `numbers_check.md` and fails if any number is missing from its source. |
| `reviews/` | Round-2 critiques and the vetted fix list applied in v0.4. |
| `assets/` | Designer artwork copied unchanged from the midterm BlueJayStyle deck. |

## Rebuild (from the repository root)
```
NODE_PATH=<dir containing pptxgenjs> node docs/presentations/final/deck/build_deck.js
cd docs/presentations/final/deck && soffice --headless --convert-to pdf BlueJay_Final_draft_v0.4.pptx && mv BlueJay_Final_draft_v0.4.pdf BlueJay_Final_draft_v0.4_preview.pdf
python3 docs/presentations/final/deck/check_numbers.py
```
- **pptxgenjs:** on this machine it is at `~/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules` (version 4.0.1; the midterm used 3.12). The build uses only basic calls.
- **Theme:** colours are set per element from the BlueJayStyle palette: navy `1B2540`, band `BBDDEA`, blue `2681AC`, coral `ED5D62`, green `82B134`, yellow `EDBE43`. Font: Calibri. v0.3 adds three evidence pills (confirmatory, sensitivity, exploratory) in the midterm pill style.
- **Inputs (read only):** the result figures `../figures/fig_a…fig_h.png`, used as drawn (v0.4 crops the bottom footnote line of D, E, F and H on the slide, because it carries test codes; the image files are unchanged); midterm figures `f4_assumed, f5_phi.png` (v0.4 replaced `f2_volume`, `f6_example` and `f8_transfer` with native diagrams); the source notes listed in `numbers_check.md`, including `../tests_and_compute.md` and `research_notes/m9_results_2026-11-27.md`.

## Story (core slides, v0.4)
| # | Title | One line | Tag |
|---|---|---|---|
| 1 | Title | The decision and the instructor's question | |
| 2 | Night riders wait, and many end up in Lyft | What Night Ride is (dispatcher can send a Lyft); three April facts | observed |
| 3 | Two questions, two dials | Both questions, "better" defined, dial locked on the optimizer, Lyft dial turns | |
| 4 | We built evenings from April's totals | Native bars 64 / 50 / 54; what is random per evening | derived |
| 5 | Some rider behaviour we had to assume | Party size, patience, Lyft delay (dashed lines labelled); every rider accepts | assumed |
| 6 | Two ways to dispatch the vans | Native illustration: greedy keeps rider 1's plan, the optimizer re-plans both vans | |
| 7 | The optimizer's core: one route per van | The formula; MILP defined once | |
| 8 | Five ways to hand a rider to Lyft | Native transfer timeline; look back vs look ahead; "Never (vans only)" | |
| 9 | Five questions, in the order we asked them | Roadmap: questions only | |
| 10 | How we judge "better" | Measure, three fairness rules, evidence-tag key | |
| 11 | Foundation: does the optimizer beat greedy? | Figure A (positive = better); scope line on the slide; 27 of 30 nights | confirmatory |
| 12 | Exactness has a price: computing time | Figure C; minutes of computing per hour of service; what we can claim | confirmatory |
| 13 | Main result: which Lyft rules help, and at what cost? | Figure D; "predict, don't wait"; how to read the line and hollow markers | confirmatory (6-van test) |
| 14 | Does "predict, don't wait" need the optimizer? | Figure F; greedy + predicted wait beats the optimizer alone at 11.4 bookings per 100 | exploratory |
| 15 | What we could not calibrate, and how far we moved it | Table of assumptions and ranges | assumed |
| 16 | What if one guess is wrong? | Figure E | sensitivity |
| 17 | What if all three guesses are wrong together? | Figure G; about 2 in 3 riders handed to Lyft give up | exploratory |
| 18 | The threshold is a cost dial, not a right answer | Figure H; 29 evenings and why | exploratory |
| 19 | What this does not show | Limits; TransLoc defined | |
| 20 | Takeaways | Four takeaways | |
| 21 | Thank you | | |

Backups: B1 codes, B2 optimizer, B3 and B4 the chain of tests in full, B5 optimizer vs greedy cells, B6 Figure B, B7 other measures, B8 the C-F pass-mark table, B9 shortcut tests, B10 and B11 Lyft rules at 5 and 6 vans, B12 sensitivity table, B13 rules under greedy, B14 all three at once and threshold steps, B15 compute per test, B16 what was painful, B17 why checks failed, B18 stopping rule and r26, B19 decision status, **B20 freeze timeline (new; slide 10 in v0.3)**. Every backup table of differences states its sign in the header.

## Figure leftovers (images not edited here; for the main session)
- **Figure A** now prints "points" ("+6 points", "Agreed margin (±2 points)"; checked 28 Nov, the v0.4 file embeds this image). Its title "The busier each van, the more re-planning pays" is kept from v0.2.
- **Figure D** names the no-Lyft rule "Never", **Figure F** "no Lyft", **Figures E, G, H** "vans only". Slide 8 names it "Never (vans only)" to bridge them.
- **Midterm figure f4_assumed** (slide 5) still says "Patience (placeholder)" and "XL"; the slide caption explains XL and the dashed lines.
- **Figure G** keeps its footnote (no codes). D, E, F and H footnotes are cropped on the slides; their scope is stated in each slide's left note.

## Open points for the team
- **Final slot length is not confirmed.** The script runs about 2,157 words (17.3 min at 125 wpm); with pauses and handoffs about 19.1 min, inside 18 to 20 min but with little slack. Not rehearsed.
- **Presenters P1 to P4** need assigning. Suggested split: slides 1 to 5, 6 to 10, 11 to 14 and 15 to 21 (about 4:20, 4:30, 4:25, 5:00).
- **Decision status.** D-51 (confirmation) and D-63 to D-67 were approved on 27 Nov (decision log); B19 says so everywhere. Some results notes' headers (M5c, M5d, M6, M7) still carry their old status line; the decision log wins.
- **AI disclosure.** The deck has no AI-disclosure slide; B19's notes and the handbook say the team used Claude Code (as the report's disclosure does). No document claims use of any other AI tool.
- **Freeze-order wording.** B20 (slide 10 in v0.3) says every run records the fingerprint of the frozen criteria; it does not cite git timestamps (M5b's prereg was committed at 10:00 ET, after runs began at 02:41 ET; the SHA-256 in all 300 manifests proves the order). design_decisions.md §7 was corrected on 26 Nov.
- **tests_and_compute.md per-run times for M7** (R0 median 18 min, max 61) differ from the M7 run record's pilot figures (23.8 min, max 42.9). The deck uses neither; it says only "about 3× slower" with 8 workers.
- **The instructor's 25 Nov review text** is not in `output/email/2026-11-25_kearsley_review/`; its content is taken from D-66 and the team's reply draft.

## What the deck does not claim
No recommendation to Hopkins, no best threshold, no cost comparison (D-45). The levels are not Hopkins facts. It does not claim that the predicted-wait rules beat "After 15 min" per booking (M8 §4), that they are robust to every assumption (M9 J), or that greedy is TransLoc. 11.4 Lyft bookings per 100 is the cost of the cheapest tested rule with which greedy beats the optimizer alone (M9 G), not a break-even and not dollars.

## v0.3 → v0.4 (28 Nov 2026, review round 2)
Source: `reviews/fix_list_round2.md` (Deck items 1 to 17). Shared figures were updated by the main session the same day (A, C, E flipped to positive = better; "lower is better" on D, F, H; F without joining lines; titles changed so they do not repeat slide headers).

| Item | Status | What changed |
|---|---|---|
| 1 Outcome and today's practice early | Done | Slide 2: what Night Ride is, a dispatcher can send a Lyft. Slide 3: "better" = fewer requests not reached within 20 min; a van or a Lyft at the curb counts as reached. Settled in `scenario_methodology.md` §7c (D-50): Lyft curb arrival within 20 min of the request counts; the handbook says so. The office's stated 14-min practice is in slide 2 notes as unverified and not modelled (P-13). |
| 2 Slide 9 roadmap | Done | Five questions, no codes, dates or answers. Chain stays in B3/B4; the date mismatch disappears with the dates (B4 notes explain its dates). |
| 3 Slide 10 "How we judge better" | Done | Measure, three cards, tag key; banner "Every pass mark was written down before its test ran." Timeline moved to new backup B20 with the pink pause explained. |
| 4 Slide 3 needle | Done | Needle points at "optimizer"; labels equal size; right dial has a turning arrow, no pointer; rules 4 and 5 not bold. |
| 5 Codes and jargon | Done on slide faces, except inside figure images | No MILP outside slide 7 and backups (also removed from core notes), no C/G, M-codes, xfer_hold, Greek or R1u on core slide faces; D, E, F, H footnotes cropped. Figure A now prints "points" (image redrawn the same day). |
| 6 Slide 6 diagram | Done | Native illustration: new request; greedy keeps rider 1's plan; the optimizer re-plans both vans. |
| 7 Slides 4 and 5 | Done | Slide 4: native bars, script explains them. Slide 5: caption for dashed lines and XL; script explains all three panels; "every rider accepts a Lyft offer" added. |
| 8 Slide 11 | Done | Scope line on the slide; script explains the ±2 band. |
| 9 Slide 12 | Done | One unit (minutes of computing per hour of service), "23 hours to simulate"; header differs from the figure title; script says why 15 min (D-60 gate); busy-night claim clarified on slide and in script. Slide 19: "best case for the optimizer". |
| 10 Slide 13 | Done | "Predict, don't wait" introduced; line and hollow markers explained on the slide; side note fixed. |
| 11 Slide 14 | Done | Takeaway and script use 11.4 for the cheapest tested rule; "11 to 14 points fewer requests missed". |
| 12 Slide 15 | Done | "too slow to simulate"; "slides 11, 12"; "about 5 to 12 min" on slide and in script (5.3 in notes). |
| 13 Slides 16 to 18 | Done | Headers are questions that do not repeat figure titles; slide 17 shows "about 2 in 3 riders handed to Lyft give up before it arrives"; slide 18 says why 29 evenings. |
| 14 Slide 19 | Done | TransLoc defined; dispatcher card reworded. |
| 15 Takeaway 3 | Done | Script keeps "one assumption at a time". |
| 16 Backups | Done | Sign in every difference-table header; B5, B10, B14 point to the flipped core slides. |
| 17 Script, handbook, check, README | Done | Script about 2,157 words (about 19.1 min); handbook updated; `check_numbers.py` 218 numbers, 0 missing (slide numbers remapped, timeline rows to B20, 10 rows added). |

## v0.2 → v0.3 (27 Nov 2026)
Requests of 27 Nov: explain each test (assumed, showed, varied, showed); explain the compute (what was painful, why checks failed); fold in M9; mark D-51 and D-63 to D-67 approved; draw the two approved diagrams.

**Structure (18 → 21 core slides; 10 → 19 backups).**
- Rebalanced: the dispatcher comparison is now the foundation (slides 11, 12) and the Lyft-rule findings the main result (slides 13 to 18). v0.2's Figure B slide moved to B6; v0.2's C-F pass-mark slide moved to B8; v0.2's Figure C slide became "Exactness has a price" with three tiles.
- New core slides: 9 chain of tests; 12 compute; 14 M9 G (greedy, "re-planning is worth about 11 bookings"); 15 assumptions we could not calibrate, crediting Prof. Kearsley on the slide; 17 M9 J next to M8; 18 M9 S.
- Slide 3 "two dials, one locked" and slide 10 freeze timeline drawn as native diagrams (approved 27 Nov). Timeline dates checked against the notes and run records (M5b 11 Nov, M5c 17 Nov, M5d 18 Nov, M7 24 Nov, M8 25 Nov, M9 26 Nov).
- Slide 16 (Figure E) header and takeaway say "one at a time"; slide 17 follows directly.
- Updated: slide 19 (does not show), slide 20 (four takeaways), slide 5 (points to 15 to 17).
- New backups: B3, B4 (chain in full), B13 (M9 G), B14 (M9 J, S detail), B15 (compute per test), B16 (what was painful), B17 (why checks failed; untested hypotheses labelled). B19 decision status: all approved.
- Evidence pills for confirmatory / sensitivity / exploratory on every result slide.

**Wording.** D-51, D-63 to D-67 shown as approved everywhere. Strict versions: "no headline changes" (three single M9 comparisons differ). Total runs about 2,250; 38 failed the self-check, 37 explained. Laptop: Apple M4, 10 cores (4 performance), 16 GB; most grids 8 workers.

**Script and handbook.** `speaking_script.md` rewritten for 21 slides (1,895 words; P1 to P4 kept for the team). `slide_explanations.md` rewritten: each test told as assumed, showed, varied, showed; new Q&A on M9, compute and failed checks. `check_numbers.py`: slide numbers remapped; 85 rows added (tests_and_compute.md, m9_results, run records); 208 numbers, 0 missing.

## v0.1 → v0.2 (26 Nov 2026, review round 1)
Source: `docs/report/final/reviews/fix_list.md`, deck items D1–D12, using the values under "Facts established by the main session". Slide numbers below are v0.2 numbers (v0.1 slides 7–17 are now 8–18; backups B1–B10 moved from 19–28 to 20–29).

**Applied**
- **D1, new slide 7 "The optimizer's core: one route per van".** One plain sentence, the route-selection MILP in one compact formula (one route per van; each waiting request served once or postponed at price π_r), a three-line key, and the takeaway "Solved by HiGHS, exact over its candidates, every 2 min and at each event". No new chart. Its notes and handbook entry answer the instructor's points on weighted vs lexicographic objectives and on time windows, and say what "exact" means, the K = 3 check (1 of 8 moments) and that solve time is not simulated. Taken from the report draft §4.1 and `model_design.md` §3–§5. Backup divider, jump tables and every slide reference renumbered.
- **D2.** Slide 6 tile: "picks the best plan among its candidate routes". Narration on slides 6 and 7 says "best among its candidates" and "exact over the candidates". "Exact optimizer / exact re-planning" in slide text and narration became "full optimizer" (slides 12, 13; B5).
- **D3.** Slide 9 tile: "±2 points is the margin for “no worse”". Slide 9 and 10 notes, the script and the handbook define it as the margin for "no worse" (non-inferiority) and equivalence, never "no real difference".
- **D4.** Slide 15 notes, script s15 and handbook: both grey rules lose their gain with impatient riders; only "After 10 min" also falls to zero with a slow Lyft and lower acceptance; "After 15 min" keeps a small gain in 5 of 7 settings, losing it only with impatient riders and at 60% acceptance.
- **D5.** Slide 10 takeaway: "Better in every tested condition. The lead looks larger on busy nights (descriptive)." Notes, script and handbook add the narrow tested range (5 to 6 vans, load × 1.0 to 1.3; greedy never tied), the exploratory 5-vs-6-van difference −2.19 points [−4.53, +0.21] (not shown to grow), and that the busy contrast is descriptive. Figure A unchanged.
- **D6.** Slide 16: the "Busy full evenings" box became "Busy evenings in real time" (solve time not simulated, so busy results are an upper bound). Its notes, the script and the handbook add unlimited Lyft supply and the base assumption that every rider accepts Lyft, plus the K = 3 check, no multiplicity control in M8, and the unmodelled 14-minute practice.
- **D7.** Slide 14 takeaway and script: "12 Lyft bookings per 100 requests".
- **D8.** 55–75% → 56–74% (slide 15 notes, script, handbook), with its definition (mean over nights, M8 §5).
- **D9.** Slide 10 notes and handbook: the 5- and 6-van rows run on the same evenings; "different random streams" now applies only to the busy row.
- **D10.** C-S6 is "fixed drop order when a van carries 6+ parties" in slide 12 and 13 notes, B1, B5, slide 17 notes, the script (spoken: "six or more parties") and the handbook. The presenter is told that Figure C's label still says "when van is full".
- **D11.** Slide 15 takeaway: "Rule order held within the ranges tried." Script: "the order of the rules held within the ranges we tried, one assumption at a time". Slide 16 ("the rule ranking held as each one moved") and the handbook (slides 5, 15, 16) use the same idea.
- **D12.** Slide 14 and 17 notes, script s14 and handbook label the per-rule effects (R3(2) −8.2 and the others) as pre-specified estimates, not tests; H3 is the one confirmatory test. The handbook has a new "Result labels" paragraph.

**Also changed, for consistency with the facts in the fix list**
- Slide 9 notes and handbook: the M5b freeze order wording now uses the main session's facts (runs began 02:41 ET; commit `e84f73b` at 10:00 ET; SHA-256 in all 300 manifests; the runner refused an unfrozen file; git does not prove the order).
- Slide 13 verdict for riders: "Not shown" → "Inconclusive" (the frozen reading "inconclusive at this scale").
- "Never fired" for R1u(10) scoped to the M7 evenings (slide 8 notes, B1, handbook); it did fire in the midterm pilot.
- Slide 8 notes and handbook define "predicted wait" (the tentative ETA, cheapest feasible single insertion, computed outside the solver).
- "A sixth van does more" became descriptive (means 14.2% vs 15.6%; no paired interval across fleet sizes) on slides 14 and 17 and in the script.
- Script: 18 slides, about 2,060 words, about 18.1 min with pauses and handoffs; presenters 1–5, 6–9, 10–13, 14–18. Trimmed slides 4, 6, 8 (the optional sixth-rule sentence), 9, 13 and 17 to make room for slide 7.
- `check_numbers.py`: slide numbers renumbered, 55–75% row replaced by the two M8 rows behind 56–74%, and 10 rows added for the new numbers (−2.19, K = 4 check, slopes, guardrail, node limit, C-S6 fingerprint, SHA-256, 14.2 vs 15.6). Result: 123 numbers, 0 missing.

**Declined or left to the team (not applied)**
- The two coral placeholder boxes (slides 3 and 9) were kept: new visuals need the team's layout and wording approval first.
- No figure image was changed. Figure A's title ("The busier each van, the more re-planning pays") and band label ("No real difference (±2 pp)"), Figure C's label "Fixed when van is full" and "MILP (exact)", and Figure D's footnote that the unassigned rule "never fired" are still in the images; the notes tell the presenter how to say them. figure_notes.md (outside this folder) still says 55–75% and "full vans".
- Cost of a van vs Lyft trips: out of scope (no money in the model, D-45); the jump table and handbook say so if asked.
- The argument that the 20-min measure no longer rewards early transfer: not made as a claim. The handbook has one hedged answer citing the slow-Lyft setting (R3(2) still 5.8 [4.6, 7.0]).
- Codex in the AI disclosure and the report items 1–19: report-only, handled elsewhere.
