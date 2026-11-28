# Fact check: final report and final deck, first drafts (26 Nov 2026)

**What was checked.**
- **Report:** `docs/report/final/BlueJayNightRide_Final.tex`, every section and appendix.
- **Deck:** `docs/presentations/final/deck/build_deck.js` (slide text and speaker notes), `speaking_script.md` and `slide_explanations.md`.

**How it was checked.**
- Each claim was compared with the authoritative sources: the research notes, `decision_log.md`, `preregistration_v2.md`, `model_design.md`, the evidence briefs and `ai_use_log.md`.
- Where a note was ambiguous, the saved outputs were used: `outputs/sim/m5/m5b/comparison_preview_per_night.csv` and `run_log.jsonl`, `outputs/sim/m7/pair_intervals.csv` and `h3.json`, `outputs/sim/m8/effects.csv`, and the run manifests.
- Read-only git was used to date commits.
- The authors' `SOURCES.md` and `numbers_check.md` were not trusted as evidence.

**What was confirmed correct** (so these are not listed below):
- Every M5b, M5c, M5d, M6, M7 and M8 number in the report's tables and figure captions.
- The 27 / 1 / 2 night count, recomputed from the per-night CSV.
- The greedy median of 0.24 s, from `run_log.jsonl`.
- The C busy median of 60.6 min.
- All 28 M8 effects, shifts and gains per booking, against `effects.csv`.
- The H3 contrast and the per-rule shrinkage.
- The April arithmetic: 50,297 = 24,095 + 23,843 + 2,359; 12.85 requests per vehicle-hour; 64 / 50 / 54 and 83 / 66 / 70; 8.9% = 2,359 / 26,454.
- The midterm pilot figures.
- The decision-status slide B10.
- The prereg and plan SHA-256 values in the M5b and M7 manifests. Both match the frozen files on disk.

**Severity.**
- **ERROR:** the claim is false against the source, or attributes something wrongly.
- **IMPRECISE:** right in substance, but the measure, scope, label or condition is loose enough to mislead.
- **STYLE:** wording only.

## Problems found

| # | Draft | Location | What the draft says | What the source says | Source (path, section) | Severity |
|---|---|---|---|---|---|---|
| 1 | Report | §5 "Frozen before running" | "The first benchmark's preregistration was also committed to git before its first run." | M5b group A launched 11 Nov 02:41 ET (first G run logged 02:41:14). The frozen file was committed in `e84f73b` at **10:00:06 ET**. The 02:40 commit `753933a` holds a **DRAFT** with a different SHA-256 (`634703…`, not `ed2e7d…`). Only the SHA-256 in the run manifests (`prereg_sha256 = ed2e7d71…`, which equals the frozen file) proves the order. The deck already words this correctly. | `research_notes/m5b_run_record_2026-11.md` "Runs"; `git log` of `m5_preregistration_2026-11.md`; `outputs/sim/m5/m5b/run_log.jsonl`; `.../base5_C_R0_t120/r00/rep1/manifest.json` | ERROR |
| 2 | Report | Table 1 caption ("The professor's questions…"), row "Midterm draft review"; §2 first paragraph; Appendix C ("A referee-style review of the midterm draft made three points") | Presents the midterm-draft review among "the professor's questions". It is described only as "referee-style", with no word on who wrote it. | That review was written by an AI subagent playing the role of Prof. Kearsley / an OR referee ("simulated Prof. Kearsley / OR referee"). It is not the instructor's. The file header reads "Reviewer stance: Prof. A. J. Kearsley … read as an ORSA/TIMS referee". | `docs/ai_use_log.md` row 2026-11-02; `docs/report/midterm/reviews/professor_review.md` header | ERROR |
| 3 | Report | AI-Use Disclosure, "Tools" | Lists "OpenAI Codex" and says "Every use is logged in the project's AI-use log". | `ai_use_log.md` has **0** entries mentioning Codex. Every row is Claude Code (Opus or Sonnet). Either Codex use went unlogged (the log is incomplete) or Codex should not be listed. The only trace is an untracked `AGENTS.md`. | `docs/ai_use_log.md` (whole file; `grep -ci codex` = 0) | ERROR |
| 4 | Report | AI-Use Disclosure, "Responsibility"; Table 7 "Experiments" row | "the scope, the decision criteria and every design decision were made by the team and recorded in the decision log"; "Decision criteria, margins and stopping rules decided by the team" | D-63, D-64, D-65 and D-66 are still **Proposed**, not approved. D-66: "chosen by AI on the user's standing instruction; running is not approval". The AI-use log records the M7 "design, scope cuts, criteria implementation and code by AI" and the M8 "ranges … chosen by AI". The M5c and M5d criteria were "drafted by AI". | `decision_log.md` D-63, D-64, D-65, D-66 (status column); `ai_use_log.md` rows 2026-11-17, -18, -24, -25 | ERROR |
| 5 | Deck | `speaking_script.md` s14; slide 14 speaker notes; `slide_explanations.md` s14 | "The two grey rules … fall to zero in those settings", where the settings named are impatient riders, slow Lyfts and 60% accepting. Notes: "The grey rules fall to zero with impatient riders, slow Lyft or fewer accepting." | With a slow Lyft, R1(15) (After 15 min) is unchanged: −1.4 [−2.2, −0.6], upper bound below 0. At 80% acceptance R1(15) is −1.0 [−1.6, −0.4]. Only R1(10) falls to zero there. Both grey rules fall to zero only with impatient riders and at 60% acceptance. The deck's own B8 table shows this. | `research_notes/m8_results_2026-11-26.md` §2; `outputs/sim/m8/effects.csv` (`lyft_slow` and `consent_80`, R1(15): `holds_a=True`) | ERROR |
| 6 | Report | §6.5 "Result"; Abstract ("rules that wait a fixed time did not") | "The elapsed-wait rules lost their effect when riders were less patient, Lyft was slower or fewer accepted"; the elapsed rules did not keep "a clear advantage". | R1(15) keeps an upper bound below 0 in 5 of 7 settings: base, patient riders, fast Lyft, slow Lyft and 80% acceptance. R1(10) does so in 3 of 7. The M8 note's headline uses the same loose wording, but its §2 table contradicts it. Better: "R1(10) lost its effect …; R1(15)'s small effect survived except with impatient riders and at 60% acceptance". | `m8_results_2026-11-26.md` §2 table; `effects.csv` | IMPRECISE |
| 7 | Report | §6.2 "Two shortcuts" | "The frozen test said no on both counts" (speed and riders) | Speed: gate fail. Riders: the preregistered reading was **"inconclusive at this scale"**. Non-inferiority was not shown and the interval excludes 0, but the frozen reading is not "no". Deck slide 12 correctly says "Not shown". | `m5c_results_2026-11-17.md` "Result against the frozen criteria" | IMPRECISE |
| 8 | Report | §4.2 "C-F and C-S6" | "Both are settings of the same code" | C-F is a setting (fingerprint unchanged). C-S6 needed a new switch, `fix_drop_order_min_parties`, and a **new code fingerprint** (`1f318cef8ad4`, together with the r26 check fix). | `decision_log.md` D-63 and D-64 | IMPRECISE |
| 9 | Report | §6.1 last sentence ("we held C fixed"); whole report | Holding C fixed is presented as settled. The report never says which decisions are only proposed. | D-51 (confirmation) is **Proposed**, and D-51 (update) is only "provisionally decided". D-63 to D-66, which cover M5c, M5d, M7 and M8, are all Proposed. The deck does disclose this (B10). | `decision_log.md` D-51 (confirmation, proposed), D-63 to D-66 | IMPRECISE |
| 10 | Report | §5 "Frozen before running" | "Each plan discloses which outcomes had already been seen when it was written." | True for the M5b, M5c, M5d and M8 plans. The M7 plan and prereg v2 contain no such disclosure, although the midterm L5 outcomes for the same six rules, and the M5 and M6 outcomes, were known when they were frozen on 24 Nov. | `m7_plan_2026-11.md` header and §1; `preregistration_v2.md` | IMPRECISE |
| 11 | Report | §6.4 "Two findings about the rules"; §7 "A rule that never fires"; deck `speaking_script.md` s07 ("the optimizer always places a request in some van's plan") | R1u(10) never fires "under an optimizing dispatcher" | Under the same dispatcher C, R1u(10) **did** fire in the midterm L5 pilot: 8 times on 6 of 30 nights, during the burst, when the K = 3 cap bound. The report's own Appendix C lists 0.2 R1u orders per night. The finding holds for the M7 base evenings only. M7 itself says C places requests "within a few minutes", not "always". | `docs/presentations/midterm/slide_explanations.md` (L5: "fired 8 times on 6 of 30 nights"); `m7_results_2026-11-24.md` §3 | IMPRECISE |
| 12 | Report | §6.4 "Five vans" | "every rule that fired reached more riders than vans only, and the gain grew with the Lyft bookings it spent" | R1(15) and R1(10) gain the same −1.4 pp at 1.9 and 7.6 bookings per 100. The gain does not grow with bookings from R1(15) to R1(10). | `m7_results_2026-11-24.md` §2 | IMPRECISE |
| 13 | Report | Table 2 (April) labels; §1 "Why it matters" | All rows are labelled OBSERVED, including "Lyft share of riders 24.5%" and "Ride time, 90th percentile 23.9 min". The text calls 23.9 "the 90th-percentile ride". | 24.5% is DERIVED from the digitized daily series (the printed figure is only the 44,374 total). 23.9 min is the **mean of the daily P90s** (range 20.8 to 29.4), DERIVED, not a monthly P90. | `docs/evidence/briefs/p10_vanlyft.md` "Summary numbers (DERIVED…)"; `p12_ride.md` line 28 | IMPRECISE |
| 14 | Report | §3 "The evenings"; §5 "Power" | r30 to r59 are fresh evenings "used only where a test needed nights not seen before" | The M7 power pilot used base_5 r30–r39 on 24 Nov. Those nights had already been run and read in M5d (C, C-S6 and G first hours, 18 to 21 Nov). The pilot did not need unseen nights; it only estimated variance. | `m5d_results_2026-11-21.md` header; `m7_run_record_2026-11.md` "Power pilot" | IMPRECISE |
| 15 | Report | §6.2 (end of the first paragraph); §7 "Busy full evenings"; deck slide 15 ("too slow to run them") | Full busy evenings were "not" affordable or "too slow" | Never timed. This is inferred from busy **first hours**: median 60.6 min, worst 23.3 h. M5b lists "that C is affordable at high load over a full evening" under "does not show". The inference is reasonable but should be stated as one. | `m5b_preview_2026-11-16.md` "What this does not show"; D-51 (confirmation) | IMPRECISE |
| 16 | Report | §5 "Verification"; Table 7 | "a separate brute-force program enumerated 292,181 plan combinations **on one evening**" | 292,181 = 151,710 + 140,471, counted over **two L4 runs**: the original pending price and price A on the same designed evening. "One evening" is defensible; "two runs on one designed evening" is exact. | `docs/presentations/midterm/slide_explanations.md` ("292,181") | STYLE |
| 17 | Report | Abstract ("every comparison is a paired bootstrap") | Every comparison has a paired bootstrap interval | The M6 C-vs-G full evenings (5 nights) and the fresh-night C-S6 − G figures (−10.60 / −7.34) have no interval. The report labels M6 as descriptive elsewhere. | `m6_results_2026-11-24.md` §3; `m5d_results_2026-11-21.md` | STYLE |
| 18 | Deck + Report | Report §6.5 ("56 to 74%"); deck s14 notes, script and handbook ("55–75%") | Share of the elapsed rules' transfers that cancel, with impatient riders or a slow Lyft | Source values: 66, 74, 60 and 56%, so the range is **56–74%**. The deck's 55–75% does not match the source or the report. | `m8_results_2026-11-26.md` §5 | IMPRECISE |
| 19 | Deck | Slide 9 speaker notes; `slide_explanations.md` s09 | "Rows are not compared with each other: different patterns use different random streams (D-49)"; "rows are not paired" | That is true for busy vs normal only. The 6-van and 5-van rows run on byte-identical requests and hidden traits (base_6 = base_5), so those two rows are paired nights. The report words it correctly ("busy evenings are different evenings"). | `m4_l6_build_2026-11-10.md` check 4; `decision_log.md` D-37 | IMPRECISE |
| 20 | Deck | Slide 13 takeaway; script s03, s13 ("twelve Lyft trips per hundred", "Lyft trips booked") | "12 Lyft trips per 100 requests" | The measure is **bookings** per 100. 30–47% of transferred riders cancel before the Lyft arrives, so bookings are not trips. The report correctly says "bookings". | `m7_results_2026-11-24.md` §2, §6; `decision_log.md` D-45 (bookings vs completed trips counted separately) | IMPRECISE |
| 21 | Deck | Slide 6 tile ("Picks the best set of routes exactly"); script s06 ("solved to proven optimality each time") | Exact or optimal with no qualifier | Optimal over the restricted candidate set at each re-plan only. The instructor flagged "be careful with 'exact'" (proposal point 7). Backup B2 and the handbook carry the qualifier; the core slide and the narration do not. | `docs/proposal/feedback_proposal_kearsley.md` point 7; `m5b_preview` "does not show" | IMPRECISE |
| 22 | Deck | Slide 8 takeaway ("The results could not have been tuned after we saw them"); script s08 | Covers every result | The M8 settings were chosen after the M7 results were seen. The C-S6 threshold was chosen on r00–r29 outcomes and then tested on fresh nights. The deck notes say both elsewhere, but the slide's blanket claim overstates. | `m8_plan_2026-11.md` "Written"; `m5d_preregistration_2026-11.md` "Outcomes seen before writing" | IMPRECISE |
| 23 | Deck | `slide_explanations.md` s12 ("And it failed on riders too"); script s12 ("So it failed") | C-F failed on riders | The frozen reading on riders was "inconclusive at this scale" (non-inferiority not shown). The slide table's "Not shown" is right; the handbook answer is not. | `m5c_results_2026-11-17.md` | IMPRECISE |
| 24 | Report | Appendix A ("The node limit, not wall time, is the only budget… this never occurred") | The node limit was never reached | Confirmed only where solver status was summarized: M5a (0 of 388), the busy probe, and M6 (1,591 of 1,591). Not summarized for M5b, M5c, M5d, M7 or M8. The caption of Table 8 is properly scoped; the appendix sentence is not. | `m5a_compute_2026-11-10.md`; `m6_results_2026-11-24.md` §1 | STYLE |
| 25 | Report | AI table, "Figures and writing" row | "text revised by the team" | The AI-use log row for 26 Nov records the report as a first draft "drafted by AI at the user's request". There is no record yet of team revision. | `ai_use_log.md` row 2026-11-26 | IMPRECISE |
| 26 | Report + Deck | Report Fig. 6 caption ("fixed only when a van is full (C-S6)"); deck B1, B5 and script ("when a van is full") | "Full" van | C-S6 fixes the order in vans carrying 6 or more **parties**; vans have 14 seats. "Busy" or "6+ parties" would be exact. | `decision_log.md` D-64; `scenario_spec.md` §2 (14 seats) | STYLE |

## Consistency between report and deck
- **Inconsistent numbers:** only row 18 (56–74% in the report against 55–75% in the deck).
- **Inconsistent terms:** "bookings" (report) against "Lyft trips" (deck) in row 20, and the readings of "frozen test said no" (report) against "Not shown" (deck slide) in rows 7 and 23.
- **Process in the deck, done better:** the deck handles M5b's git order and the proposed D-numbers more carefully than the report.
- **Matching numbers:** every other shared number is identical: −6.35 [−8.65, −4.17]; −4.17; −12.47; −11.89; 15.2 min; +2.08; +0.12; 38.2 min; 23.8% to 15.6%; −8.2 [−9.6, −6.8]; 12.1; +2.74 [+2.12, +3.42]; +2.86; 1.8 [1.0, 2.6]; the M8 table.

## Labels (confirmatory, exploratory, sensitivity)
These are correct in both drafts:
- M5b cell 1, M5c and M5d are preregistered tests, and the other M5b cells are descriptive.
- H3 is the only confirmatory test in M7, at 98.3%.
- The rest of M7 is exploratory.
- M8 is a sensitivity analysis, not a test.
- The C-F diagnostic is exploratory.
- M6 is descriptive.

## D-numbers called approved
- **Report:** no D-number is called approved. The problem is the reverse (rows 4 and 9): the AI disclosure implies team decisions that the log records as Proposed.
- **Deck:** slide B10 and the B9 tiles ("approved" for D-61 and D-62) match the log. D-50, D-60, D-61 and D-62 are approved; D-51 (confirmation) and D-63 to D-66 are Proposed.

## Count
| | Items checked (approx.) | ERROR | IMPRECISE | STYLE |
|---|---|---|---|---|
| Report (`.tex`) | ~190 numbers and factual or process claims | 4 | 12 | 3 |
| Deck (`build_deck.js`, script, handbook) | ~165 numbers and claims, the same number counted once per file | 1 | 6 | 0 (row 26 is shared) |
| **Both** (rows can cover both drafts) | ~355 | **5** | **17** | **4** |

Rows 18 and 26 cover both drafts and are counted once each.
