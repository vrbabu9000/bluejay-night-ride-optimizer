# Preparation handbook: slide explanations (final presentation, deck v0.7, 30 Nov 2026)

This handbook backs every slide of [BlueJay_Final_v0.7.pptx](BlueJay_Final_v0.7.pptx). **v0.7 (30 Nov, the team's redesign):** the slides were restyled by a teammate from v0.5; v0.7 applies the v0.6 changes and the revalidation fixes to that redesign (`reviews/changes_v0.6_to_v0.7.md`). **Slide numbers in this handbook are the numbers printed on the slides (1 to 23).** The redesign opens with four slides (logo, team, artwork, cover title) before slide 1, so in PowerPoint each core slide sits 4 places later (slide 1 at position 5, slide 22 at 26, slide 23 at 27); the backup divider is position 28 and B1 to B20 are positions 29 to 48. **v0.6 (30 Nov):** slide 19 now shows the Lyft cap re-run on full evenings (M10, D-68 proposed; section rewritten below); slide 20's scope line and B19's status table changed; nothing else (`reviews/changes_v0.5_to_v0.6.md`). **v0.5 (29 Nov, Miles):** the v0.4 deck plus two exploratory slides on a Lyft budget (slides 19 and 20, new sections below); limits, takeaways and closing are now slides 21 to 23 and backups B1 to B20 are slides 25 to 44. Presenters: Irfan Setiadi (1 to 5), Youzhi Zhang (6 to 10), Vignesh Rajesh Babu (11 to 14), Miles Zhou (15 to 23). **v0.4 (28 Nov, review round 2, `reviews/fix_list_round2.md`):** the outcome is defined on slides 3 and 10 (a Lyft at the curb within 20 min counts as reached); slide 9 is a roadmap of five questions; slide 10 is "How we judge better" with the evidence-tag key, and the freeze timeline moved to backup B20; slides 4, 6 and 8 are native diagrams; codes, "pp", Greek symbols and "MILP" are off the core slides except slide 7; result figures A, C, E and G now show differences with positive = better; footnote lines carrying test codes are cropped off Figures D, E, F and H on the slides. v0.3 rebalanced the talk around the Lyft-rule findings (M7, M8, M9), adds the chain of tests (slide 9), the freeze timeline (slide 10), the compute story (slide 12, backups B15 to B17), the assumptions we moved (slides 15 to 17) and M9 (slides 14, 17, 18). For each core slide it gives the purpose, how the test was told (assumed, showed, varied, showed), the evidence, the sources, and likely questions with answers a teammate can defend at the board. The narration is in [speaking_script.md](speaking_script.md) under the same anchor (`#s01` to `#s23`); every number is traced in [numbers_check.md](numbers_check.md).

**Statement labels** (as at the midterm): **observed** (read from April's dashboards), **derived** (computed from observed numbers), **assumed** (our modelling choice), **simulated** (produced by our model). A simulated result is never a Hopkins fact.

**What "better" means (slides 3 and 10).** The primary measure is the share of all requests not reached by a vehicle (van **or Lyft**, curb arrival) within 20 min of the request; riders who cancel count as not reached (D-50 approval; `scenario_methodology.md` §7c). So a Lyft pickup counts as reached if the Lyft reaches the curb within 20 min of the original request: the clock is not reset by a transfer (D-39). This is settled in the methodology; no caveat is needed.

**Signs (v0.4).** Figures and core slides show differences as "more requests reached" (positive = better). The results notes and backup tables report changes in the share not reached (negative = better); every backup table says its sign in the header.

**Result labels** (shown on slides with the same pills; slide 10 gives the key: confirmatory = pass mark fixed before the run; sensitivity = assumptions moved; exploratory = planned after earlier results were seen). **Confirmatory:** the M5b primary test (5 vans, normal), the M5c and M5d shortcut tests against their frozen pass marks, and H3 in M7 (98.3% interval). **Pre-specified estimate:** an effect named in a frozen plan and reported with its 95% interval, but not a test (each M7 rule against Never, such as Lyft sooner by 2 min −8.2 [−9.6, −6.8]). **Sensitivity:** M8 (planned after M7 was seen; one assumption at a time; no multiplicity control). **Exploratory:** M9 (G, J, S; planned after M7 and M8 were seen; no test), and everything descriptive (other M5b rows, full evenings, the 5-vs-6-van gap difference, the busy-vs-normal contrast). **Exploratory, frozen before its runs:** the Lyft cap on full evenings, slide 19 (M10, 30 Nov; planned after Miles's pilot was seen; D-68 proposed, not yet approved). **Exploratory, and not frozen before its runs:** Miles's Lyft-budget pilot (MP-1, 28 to 29 Nov, small pilot setting, not yet reviewed by the team): slide 20, and the origin of slide 19.

**Wording rules.** The optimizer is "best among its candidate routes" (exact over the candidate set), never just "optimal". ±2 points is the margin for "no worse" (non-inferiority) and for equivalence, never "no real difference"; "reached more riders" means the 95% interval's upper bound is below 0. Figure E's title is true one assumption at a time only: always pair it with slide 17. Strict versions: say "no headline changes", not "the same conclusions everywhere" (three single M9 comparisons differ; slide 17, B14, B17).

**Decision status.** The decision log (`docs/technical/decision_log.md`) wins any conflict. D-50, D-60, D-61 and D-62 are approved; **D-51 (confirmation) and D-63 to D-67 were approved by the team on 27 Nov 2026.** Approval came after the runs; each test's criteria were frozen before its runs. **Slides 19 and 20 are the exception:** Miles's follow-up has no decision-log entry and no frozen plan, and the team has not reviewed it yet (its MP-1 label is Miles's own proposal number, not a D- or P- entry).

**AI use.** The deck has no AI-disclosure slide. If asked: the team used Claude Code as a tool (`docs/ai_use_log.md`; the report's disclosure). Do not claim use of any other AI tool.

**Source documents** (paths from the repository root):
- the test-by-test story and the compute story: `docs/presentations/final/tests_and_compute.md` (27 Nov);
- results: `docs/technical/research_notes/` `m5a_compute_2026-11-10.md`, `m5b_preview_2026-11-16.md`, `m5c_results_2026-11-17.md`, `m5c_diagnostic_results_2026-11-18.md`, `m5d_results_2026-11-21.md`, `m6_results_2026-11-24.md`, `m7_results_2026-11-24.md`, `m8_results_2026-11-26.md`, `m9_results_2026-11-27.md`; run records `m5b_run_record`, `m5d_run_record`, `m7_run_record`, `m8_run_record`, `m9_run_record`; `compute_constraints_2026-11-18.md`;
- figures and their wording: `docs/presentations/final/figure_notes.md`;
- design choices: `docs/presentations/final/design_decisions.md`;
- April evidence: `docs/evidence/briefs/` (p07 status, p10 van/Lyft, p11 wait);
- evenings: `research_notes/m4_l6_build_2026-11-10.md`;
- Lyft cap on full evenings (slide 19): `docs/technical/research_notes/m10_results_2026-11-30.md` and its frozen plan `m10_plan_2026-11.md` (D-68); code `src/sim/m10.py`;
- Lyft-budget pilot (slide 20; slide 19's origin): `docs/technical/research_notes/miles_lyft_budget_results.md` and `docs/technical/miles_dispatcher_lyft_budget_design.md` (Miles, 28 to 29 Nov); code in `src/sim/lyft.py`, `src/sim/engine.py`, `src/sim/miles_lyft_budget.py`;
- instructor's review (25 Nov): recorded in D-66 and in the team's unsent reply `output/email/2026-11-25_kearsley_review/reply_draft.md`.

---

<a id="s01"></a>
## 1 · Title
**Purpose.** State the decision (when to hand a rider to Lyft) and the instructor's question in one glance.
**Sources.** D-26 (research question), D-60 (instructor's proposal feedback, point 2). Artwork from the midterm BlueJayStyle deck.
**Note.** The midterm restyle added a logo slide and a team-introduction slide at the front; the designer may do the same.

---

<a id="s02"></a>
## 2 · Night riders wait, and many end up in Lyft
**Purpose.** What Night Ride is (one line on the slide: Hopkins' evening van service, booked on request; when vans fall behind, a dispatcher can send a Lyft), and the problem riders face, in three observed April numbers.

**Evidence (observed, April 2026, Homewood Night Ride).**
- **18+ min:** the daily 90th-percentile wait (request to pickup) averaged 18.19 min over April (range 16.9 to 21.2). "1 in 10 riders who were picked up waited 18 min or more" is the plain reading of a 90th percentile; it is a mean of daily values.
- **47%:** 23,843 of 50,297 requests ended "Canceled" (pooled 47.3–47.4% depending on the digitized sum).
- **1 in 4:** Lyft carried 24.5% of the 44,374 riders.

**Likely questions.**
- *Is the 18-min wait per rider or per request?* The dashboard does not say. It covers riders who were picked up only, so riders who cancelled are not in it (a selection effect, p11 brief).
- *Does "Canceled" mean riders gave up?* Not only. The label also hides transfers to Lyft; we treat the rider share of "Canceled" as a range (D-39, D-49).
- *What does a Lyft trip cost Hopkins?* Unknown to us. We count bookings, never dollars (D-45).
- *What is today's rule for sending a Lyft?* The JHU page says a dispatcher sends the Lyft (`scenario_methodology.md` §3). The shuttle office has described a practice of transferring after about 14 min without a van assignment, but it is unverified and was not modelled (decision log P-13; slide 21 notes). So none of our five rules is "today's rule"; Never (vans only) is the reference, not the status quo.
- *What is TransLoc?* The vendor dispatch software Night Ride uses; the April dashboards are its reports. We did not model it (slide 21).

**Sources.** `docs/evidence/briefs/p11_wait.md`, `p07_status.md`, `p10_vanlyft.md`; midterm `v0.4/derived/numbers.json`.

---

<a id="s03"></a>
## 3 · Two questions, two dials
**Purpose.** Separate the team's question (Lyft rules, D-26) from the instructor's (optimizer vs greedy, D-60), and show with one picture why the second comes first: it settles which van dispatcher is held fixed (design decision 2).

**The diagram (approved 27 Nov, drawn natively; fixed 28 Nov).** Two dials. Left: the van dispatcher, with "greedy" and "optimizer" at equal size and the needle pointing at "optimizer", with a lock (held fixed in M7, M8, M9 J and S). Right: the Lyft rule, five numbered positions (grey = elapsed wait, blue = predicted wait) and a turning arrow, no pointer: no rule is preferred before any result, and rules 4 and 5 are not bold. Note on the slide: "Unlocked once near the end, as a check" (M9 part G, slide 14). A strip between the questions and the dials defines "better" (see the top of this handbook).

**Likely questions.**
- *Why hold the dispatcher fixed?* Varying the dispatcher and the Lyft rule together would confound them. The question is about Lyft rules (D-25, D-26).
- *Why not study "which dispatcher is best"?* That was the proposal's question; D-26 chose the Lyft-rule question instead. The optimizer-vs-greedy test answers the instructor's narrower question.
- *Does a rider handed to Lyft count as reached?* Yes, if the Lyft reaches the curb within 20 min of the original request (D-50; `scenario_methodology.md` §7c). If the rider's patience runs out first, the rider cancels and is not reached.
- *You unlocked it in M9: doesn't that break the design?* No. M9 G is a labelled exploratory check (D-67) asking whether the rule finding depends on the dispatcher. It does not replace M7.

**Sources.** decision_log.md D-25, D-26, D-51 (confirmation, approved 27 Nov), D-60, D-67; design_decisions.md §2, §5.

---

<a id="s04"></a>
## 4 · We built evenings from April's totals
**Purpose.** Show that the evenings are synthetic but built from the aggregates (design decision 1).

**On the slide (v0.4).** Three native bars, 64 / 50 / 54 requests per clock hour, the same in every evening; the line under them says what is random per evening (request times within each hour, origin and destination, party size). The midterm chart with the rounding legend (ρ_h) is no longer used.

**Evidence (derived).**
- Volume per hour = 5 vans × requests per van-hour: 64.25, 50.50, 53.55, rounded by largest remainder to 64 / 50 / 54 = 168 requests (6 pm to 9 pm).
- Busy pattern: load × 1.3, giving 83 / 66 / 70 = 219.
- 30 evenings of each, frozen with content hashes; the 6-van evenings reuse the 5-van requests and hidden draws exactly (D-37).
- First-hour tests use the first 64 (normal) or 83 (busy) requests.

**Likely questions.**
- *Where do 168 requests come from?* April completed rides at 6 pm (≈170 per evening) × 2.09 requests per completed ride ÷ 27.6 vehicles on duty ≈ 12.85 requests per vehicle per hour, times 5 vans (midterm slide 7; D-35, D-36). 168 is provisional; the illustrative range is about 150 to 260 (D-49).
- *Why 5 vans?* A team design choice (D-36); the dashboard's 27.6 is an all-services average, not a Homewood count.
- *What differs between the 30 evenings?* Not the hourly counts. Request times are uniform random within each hour; origin and destination come from the gravity table; party sizes and hidden traits (patience, presence, Lyft delay) are drawn per request (M4 "How a night is drawn").
- *Do the built nights match April?* They match the recipe (M4 checks). They are not validated against real nights; no trip data exist.

**Sources.** `research_notes/m4_l6_build_2026-11-10.md`; decision_log.md D-02, D-35, D-36, D-37, D-49; midterm figure `f2_volume.png`.

---

<a id="s05"></a>
## 5 · Some rider behaviour we had to assume
**Purpose.** Name the assumptions before any result, and promise to move them on slides 15 to 17.

**Reading the panels (said aloud in v0.4).** Left, party size: share of bookings by riders per booking; XL = a party of 5 rides in a large Lyft (D-33). Middle, patience: share still willing to wait (median 18 min); when it runs out before a vehicle reaches the curb, the rider cancels. Right, Lyft delay after booking: dashed lines at the median (8 min) and the 90th percentile (15 min). The slide also lists "every rider accepts a Lyft offer". The figure still says "Patience (placeholder)"; say "our guess".

**Evidence (assumed).** Party size shape (mean derived from April); patience: each rider's hidden deadline, median 18 min; Lyft delay after booking: median 8 min (P90 about 15 min); 2-min ordering lag; base acceptance 100% (every rider accepts a Lyft offer); Lyft supply unlimited. The dispatcher never sees hidden draws.

**Likely questions.**
- *Why median 18 min?* A placeholder. April cannot identify patience (the midterm explained why: "Canceled" mixes riders who gave up with transfers). M8 moves it to 12 and 27.
- *Why should anyone trust the levels?* They should not, as Hopkins facts. The claim is the paired difference between policies. In M8 the order of the Lyft rules held within the ranges tried, one assumption at a time.

**Sources.** decision_log.md D-38, D-39, D-43; `m4_l6_build_2026-11-10.md` check 2; midterm figure `f4_assumed.png`.

---

<a id="s06"></a>
## 6 · Two ways to dispatch the vans
**Purpose.** Explain the optimizer and greedy in plain words; the only difference is revisiting earlier choices.

**The diagram (v0.4, native, an illustration not a simulated case).** Van A was going to rider 1; rider 2 requests near van A. Greedy slots rider 2 into its cheapest spot (after rider 1) and never changes rider 1's assignment. The optimizer re-plans both vans: van A takes rider 2 first and rider 1 moves to van B. The slide no longer shows the midterm route-scoring example or the codes C and G.

**Evidence.**
- **C (route-selection MILP):** re-plans every 2 min and at every request, cancellation and no-show. Per van, candidate routes with up to K = 3 new pickups, each with its best stop order (including drop-offs of riders aboard). HiGHS picks one route per van: the best plan among its candidate routes. Every re-plan proven optimal over its candidates (M6: 1,591 of 1,591). Formulation: slide 7; cost details: backup B2.
- **G:** cheapest insertion on arrival, never reassigns. Shares C's simulator, cost function and ride guardrail (design decision 5).

**Likely questions.**
- *Is this the MILP from your proposal?* No. The node-arc MILP is too slow to re-solve every two minutes; C chooses among precomputed routes (design decision 3).
- *"Optimal" in what sense?* Optimal for each re-plan over its candidate set, with what is known at that moment. Not optimal over the whole night (M5b "does not show").
- *Is greedy what Hopkins uses?* No. TransLoc's published design also re-plans with reassignment (D-25); greedy is a simple baseline, and C is not a model of TransLoc.
- *Why K = 3?* K = 4 took 47 to 286 s per van per re-plan with 1 to 5 riders aboard (D-52).

**Sources.** decision_log.md D-25, D-51 (update), D-52 and amendments, D-60; design_decisions.md §3, §5; `m6_results_2026-11-24.md` §1; midterm figure `f6_example.png`.

---

<a id="s07"></a>
## 7 · The optimizer's core: one route per van
**Purpose.** Show the model, the graded centerpiece (the only core slide that says "MILP": the banner defines it once as a mixed-integer linear program), in one plain sentence and one compact formula, and answer the instructor's earlier points on the objective and on time windows (fix D1).

**The formulation (report draft §4.1, `model_design.md` §3).** At each decision moment, for each van v, candidate routes k: for every subset of at most K = 3 waiting requests, one route visiting all that van's stops in the best order (exact search), including drop-offs of riders already aboard. The committed-only route is always a candidate, so a plan always exists. Capacity, pickup before drop-off, commitments and the ride guardrail are enforced while routes are built. With y_vk = 1 if van v takes route k and u_r = 1 if waiting request r is postponed to the next decision moment:
- minimise Σ_v Σ_k c_vk y_vk + Σ_r π_r u_r;
- Σ_k y_vk = 1 for every van (one route each);
- Σ over routes containing r of y_vk, plus u_r, = 1 for every waiting request (served once or postponed);
- y, u binary. Solved by HiGHS (one thread, relative gap 0, node limit 100,000).

Route cost c_vk = Σ q_r φ(W_r) + 0.5 Σ q_r H_r + 0.1 × km + Ψ × (guardrail excess), in passenger-minutes; φ is convex (slopes 1, 2.5, 5, 10, 20 points per minute after 0, 5, 10, 15, 20 min). Postponement price π_r = b_r + M (details: B2). Decision moments: every 120 s and at each new request, cancellation or no-show of a waiting request, and van coming on duty.

**Labels.** The cost weights and φ are **assumed**; the formulation is **designed**; "proven optimal at every moment" is a **simulated** check (M6: 1,591 of 1,591).

**Likely questions.**
- *Weighted or lexicographic? (the instructor's proposal feedback)* Weighted. A strict priority on waiting can buy a tiny wait saving with an unbounded on-board detour, and a Lyft term in the van objective could let a small cut in Lyft use buy a large increase in waiting. So the van objective is a weighted sum without Lyft, and service and Lyft use are reported side by side with no single score. The one near-lexicographic element is M in π_r: every optimal plan leaves the fewest requests waiting, then trades minutes. It ranks van service, not Lyft.
- *Time windows? (the instructor's proposal feedback)* No hard pickup window. Waiting is soft and priced from the request time by φ, and a transfer never resets the clock. Ride time has a guardrail G_r = max(25 min, 2 × direct drive + 5 min); no candidate may create or worsen an excess. Published targets (15-minute pickup in April; 20 minutes on the live page) are reporting thresholds, not constraints.
- *"Exact" in what sense?* Exact over the candidate set at each decision moment. Not optimal over all routes (routes outside the candidate set are never considered), and not optimal for the evening (each moment is solved with what is known then; no forecast). It is an exact MILP inside a rolling-horizon heuristic.
- *Does K = 3 cut off good plans?* On 8 sampled moments, K = 4 planned differently in 1 of 8 (2.1 points cheaper) and was 15 to 25 times slower. Checked on 8 moments only; its effect on busy nights is unmeasured.
- *Does solving take time in the simulation?* No (D-46): a plan takes effect at the moment it is computed, and wall time never changes a plan. Harmless at normal load (median 8.5 min of computing per full evening, M6); on busy nights one re-plan can take minutes (385 s median with 7 riders aboard), so busy-night results are an upper bound on what exact re-planning could achieve in real time.
- *Why not the node-arc model from the proposal?* Too slow to re-solve every two minutes (design decision 3).

**Sources.** `docs/report/final/BlueJayNightRide_Final.tex` §4.1 and Appendix A (draft); `docs/technical/model_design.md` §3, §4.2, §5; decision_log.md D-46, D-51 (update), D-52 and amendments; `m5a_compute_2026-11-10.md` ("K = 4 coverage"); `m6_results_2026-11-24.md` §1; design_decisions.md §4.

---

<a id="s08"></a>
## 8 · Five ways to hand a rider to Lyft
**Purpose.** The rules in plain words, split into "look back" (time already waited, grey) and "look ahead" (predicted wait, blue), and the point that a transfer does not end the wait.

**The timeline (v0.4, native).** Request; waiting for a van; decision to hand over; booking lag 2 min; Lyft on its way (median 8 min, P90 15); Lyft at the curb; ride. The patience clock runs from the request to the curb; if it runs out first, the rider cancels even after a transfer (D-39, D-43). No symbols or code names on the slide. The no-Lyft rule is named "Never (vans only)" here; the figures say "Never" (D), "no Lyft" (F) or "vans only" (E, G, H) for the same rule.

**Definitions (scenario_spec.md §6).**
- Never (R0); After 10 / 15 min (R1(10), R1(15)): time already waited.
- Predicted wait over 15 min (R2(15)): the plan's predicted pickup minus request time > 15 min.
- Lyft sooner by 2 min (R3(2)): predicted van pickup later than now + lag + 8 min typical Lyft delay + 2 min.
- After 10 min with no van assigned (R1u(10)) made 0 transfers on the M7 evenings under the optimizer (M7 §3), so there it is identical to Never and not shown. It did fire in the midterm pilot (8 times).
- **Predicted wait** of a request still waiting is its tentative ETA: the cheapest feasible single insertion into a van's plan, computed outside the solver (`model_design.md` §3, §5). The predicted-wait rules read it.

**Likely questions.**
- *Why 15 min and 2 min?* Thresholds chosen before M7; slide 18 (M9 S) moves them and finds nothing special about them.
- *Why does the unassigned rule not fire on the M7 evenings?* The optimizer places every waiting request in some van's plan within a few minutes, even a far van. So "no van assigned" does not stand in for "waiting a long time" (M7 §3).
- *Does the rider's clock restart after a transfer?* No. Patience runs from the request until a vehicle reaches the curb (midterm, D-39).

**Sources.** `docs/technical/scenario_spec.md` §6; decision_log.md D-43; `m7_results_2026-11-24.md` §3; midterm figure `f8_transfer.png`.

---

<a id="s09"></a>
## 9 · Five questions, in the order we asked them (roadmap; v0.4)
**Purpose.** A roadmap before the results: five plain questions, no test codes, no dates and no answers (v0.3's chain table gave the answers away and is now only in backups B3 and B4). 1 Does the optimizer reach more riders than greedy? (slide 11) 2 Is it fast enough to simulate on busy nights? (12) 3 Which Lyft rule reaches the most riders, for how many Lyft trips? (13) 4 Does that answer depend on the dispatcher? (14) 5 What if our guesses about riders are wrong, or the threshold moves? (15 to 18).

The chain below is presenter reference (the same content as B3 and B4).

**The chain (tests_and_compute.md §1).**
| Test (frozen) | Assumed / held fixed | Varied | Showed | Kind |
|---|---|---|---|---|
| M5a (10 Nov, not on the slide) | first hour, 5 vans | load | base 3.6 min a night; busy about 35× slower (2.2 h median); outcomes not read | compute probe |
| M5b (11 Nov) | first hour; no Lyft; same nights | dispatcher; 5 / 6 vans; normal / busy | optimizer better everywhere; −6.35 [−8.65, −4.17] at 5 vans | confirmatory (primary row) |
| M5c, M5d (17, 18 Nov) | busy first hour; pass marks first | drop-off order fixed always / only with 6+ parties | neither fast enough; scope narrowed (D-51) | confirmatory |
| M6 (21 Nov, not on the slide) | base, 5 vans | first hour to full evening | median 8.5 min per evening; 1,591 of 1,591 re-plans proven optimal | compute sizing |
| M7 (24 Nov) | optimizer; full evenings; patience 18, Lyft 8, all accept | 5 rules; 5 / 6 vans | act on the predicted wait; rules matter less with 6 vans | confirmatory (H3) + pre-specified estimates |
| M8 (25 Nov) | as M7, 5 vans | one guess at a time | predicted-wait rules ahead in all 7 settings | sensitivity |
| M9 G (26 Nov) | as M7 | greedy instead of optimizer | holds, more strongly | exploratory |
| M9 J, S (26 Nov) | optimizer, 5 vans | three guesses together; thresholds | Lyft gain nearly vanishes; threshold is a cost dial | exploratory |

**The story in four lines (tests_and_compute.md §1).** Assumed a fixed fleet and synthetic nights, showed re-planning beats greedy; hit a compute wall, tested two speed-ups, narrowed the scope; held the dispatcher fixed and compared Lyft rules; varied what we could not calibrate.

**Likely questions.**
- *Why is M7 "confirmatory" when its per-rule effects are not tests?* Only H3 (rules matter less with a 6th van) is a formal test; the per-rule effects are pre-specified estimates. Slide 13's side note says so.
- *Dates.* B4 dates each part by when its results were recorded (M8 25 to 26 Nov; M9 G 26 Nov; M9 J and S 27 Nov); M9 was frozen on 26 Nov and ran 26 Nov 23:46 to 27 Nov 03:25. The roadmap carries no dates, so v0.3's mismatch is gone.
- *Why are M8 and M9 not tests?* They were planned after M7 (and M8) results were seen, so they cannot be confirmatory. Their plans were still frozen before their runs.
- *Where is each test in full?* Backups B3 and B4.

**Sources.** `docs/presentations/final/tests_and_compute.md` §1; the results notes for M5a to M9; decision_log.md D-51, D-60 to D-67.

---

<a id="s10"></a>
## 10 · How we judge "better" (v0.4)
**Purpose.** Define the outcome (share of requests not reached within 20 min; a van or a Lyft at the curb counts; lower is better; differences in points), the three fairness rules (same evenings, pass marks frozen first, paired intervals with the ±2-point margin), and the key to the evidence tags. The banner is "Every pass mark was written down before its test ran." v0.3's banner ("the results could not have been tuned after we saw them") overclaimed, because M8 and M9 were planned after M7 was seen. The freeze timeline (approved 27 Nov) is now backup B20; its content is below.

**Evidence.**
- Pairing: same requests and hidden draws for every policy (common random numbers).
- Primary measure: share of all requests not reached by a vehicle within 20 min; cancelled or never-reached count as not reached (D-50 approval).
- Readings: "reached more riders" (better) if the 95% interval's upper bound is below 0; "no worse" (non-inferior) if the upper bound is below +2; equivalent if the whole interval lies within ±2 points (D-50, D-60).
- 95% paired percentile bootstrap over nights, 10,000 resamples (seed 20261110 in M7, M8, M9).

**The timeline (dates checked against the notes).**
| Test | Frozen | Runs | Analysed | Source |
|---|---|---|---|---|
| M5b | 11 Nov | 11 Nov 02:41 to 15 Nov 13:28 ET (paused 12 Nov 13:22 to 15 Nov 12:00 after r26) | 16 Nov 08:20 ET | m5b_run_record, m5b_preview |
| M5c | 17 Nov | 17 Nov about 15:17 to 16:51 ET | 17 Nov | m5c_results |
| M5d | 18 Nov | 18 Nov about 17:35 to 19 Nov 20:11 ET | 21 Nov 09:13 ET | m5d_run_record, m5d_results |
| M7 | 24 Nov | 24 Nov about 12:10 (pilot) to 21:16 ET | 24 Nov | m7_run_record, m7_results |
| M8 | 25 Nov | 25 Nov 09:59 to 26 Nov 18:18 ET | 26 Nov | m8_results |
| M9 | 26 Nov | 26 Nov 23:46 to 27 Nov 03:25 ET | 27 Nov | m9_results, m9_run_record |

Positions within one day are schematic (the slide says so); the dates are exact.

**Precision point (M5b).** M5b runs began 11 Nov 02:41 ET; the frozen preregistration was committed in `e84f73b` at 10:00 ET. The order is proven by the frozen file's SHA-256 (`ed2e7d71c937…`), recorded in all 300 M5b run manifests and identical to the committed file; the runner refused to start on an unfrozen file. Git does not prove the order. The slide says "every run file records the fingerprint of the frozen criteria", not "git proves it".

**Likely questions.**
- *Why ±2 points?* Set in advance as the margin for "no worse" (D-50). It is not a zone of "no real difference".
- *Why bootstrap rather than a t-test?* Paired per-night differences, no normality assumption, and it matches the instructor's suggestion (reply draft, 25 Nov).
- *Multiple comparisons?* Only H1 to H3 are confirmatory (98.3% intervals); everything else is labelled at 95% (D-50). M8 and M9 have no multiplicity control.
- *Was the M5b plan really frozen before the runs, if the commit came later?* Yes: the frozen file's hash is in every run manifest and matches the commit, and the runner refused to start without a frozen file.

**Sources.** decision_log.md D-50, D-60, D-61; `m5_preregistration_2026-11.md`; `m5b_run_record_2026-11.md`; the M5c, M5d, M7, M8, M9 notes and run records; design_decisions.md §6, §7, §10.

---

<a id="s11"></a>
## 11 · Foundation: does the optimizer beat greedy? (Figure A; Figure B in backup B6)
**Purpose.** Answer the instructor's question, as the foundation for the Lyft-rule results. Figure B's message (27 of 30 nights) is in the takeaway; the figure is B6.

**v0.4.** Figure A is flipped: right of zero (positive) = the optimizer reaches more requests. The slide states "First hour of service, no Lyft, 30 evenings per row (26 on busy nights). Bars are 95% intervals." The grey band is the ±2-point margin for "no worse", fixed in advance; say so aloud. The figure still prints "pp" and "Agreed margin (±2 pp)": say "points". The table below keeps the notes' sign (negative = better).

**Told as.** Assumed: first hour, no Lyft, the same nights for both. Showed: about 6 points at 5 vans (the preregistered test). Varied: fleet and load. Showed: about 4 with a sixth van, about 12 on busy nights (descriptive).

**Evidence (simulated; first hour; paired 95%).**
| Row | Nights | MILP − greedy, points |
|---|---|---|
| 6 vans, normal | 30 | −4.17 [−5.68, −2.71] |
| 5 vans, normal (the preregistered test) | 30 | −6.35 [−8.65, −4.17] (22.3% vs 28.7%) |
| 5 vans, busy | 26 (D-62) | −12.47 [−14.78, −10.10]; all 30: −11.89 [−14.22, −9.48] |

Night by night: 27 better, 1 tie, 2 worse. Fresh nights r30–r59 (M5d, descriptive): normal −7.60 [−8.85, −6.30]; busy −10.72 [−12.73, −8.80]. Full evenings (M6, 5 nights, descriptive): better on all five by 4 to 14 points.

**Likely questions.**
- *So when does the MILP beat greedy?* Better in every tested condition, within a narrow range (5 to 6 vans, load × 1.0 to 1.3); greedy never tied.
- *Does the lead grow with fewer vans?* Not shown: gap at 5 vans minus gap at 6 vans = −2.19 points [−4.53, +0.21] (exploratory, computed 26 Nov).
- *Does it grow with load?* Descriptively yes (intervals do not overlap), but the busy row uses different evenings and was not a preregistered comparison (D-49).
- *The figure's title and band label?* Drawn as approved; read them with the hedges above (the band is the ±2-point margin for "no worse").
- *Why only the first hour?* Compute (slide 12). Full normal evenings came later (M6, M7).
- *Does the busy-night result stand, given slide 12?* Yes, for the first hour: optimizer vs greedy on busy nights was run and tested as shown. What was too slow is busy **full** evenings, so the Lyft-rule results (slides 13 to 18) are normal nights only.
- *Is 26 nights cherry-picked?* No: the fixed-order stopping rule was set before any run (D-61); including r26 changes nothing (B18).
- *Is greedy vs optimizer still relevant if Lyft is the question?* Yes: slide 14 shows that greedy needs a predicted-wait rule to beat the optimizer with no Lyft; the cheapest tested rule that does it needs 11.4 Lyft bookings per 100 requests.

**Sources.** `m5b_preview_2026-11-16.md`; `m5d_results_2026-11-21.md`; `m6_results_2026-11-24.md` §3; figure_notes.md Figures A and B.

---

<a id="s12"></a>
## 12 · Exactness has a price: computing time (Figure C plus tiles)
**Purpose.** The compute story in one core slide: what was painful, what we tested, and what we did. The C-F pass-mark table is backup B8.

**v0.4.** One time unit on the slide: minutes of computing per hour of service (busy 61, normal 4.5 to 8). The worst night is said as "one busy hour took 23 hours to simulate". Figure C is flipped (higher is better) and retitled "On busy nights, no shortcut was both fast enough and as good", so the slide header ("Exactness has a price: computing time") no longer repeats it. The third tile says what we can claim: optimizer vs greedy on busy nights stands (first hour); the Lyft rules are normal nights only.

**Told as.** Assumed: exact re-planning fits the laptop. Showed: yes on normal nights (4.5 to 8 min per first hour; 8.5 min per full evening), no on busy nights (median 60.6 min per first hour; worst 23.3 h on r03). Varied: two speed-ups with frozen pass marks. Showed: both failed the speed bar; bars kept; claims limited to normal nights (D-51, approved 27 Nov).

**Evidence (busy first hour, 5 vans).**
| Point | Compute, median per first hour | Extra missed vs exact, points (95%) | Nights |
|---|---|---|---|
| Exact MILP | 60.6 min (M5d fresh nights: 58.0) | 0 | 30 |
| Fixed drop order (C-F) | 15.2 min | +2.08 [+0.50, +3.78] | 29 |
| Fixed only with 6+ parties (C-S6; the figure says "when van is full") | 38.2 min | +0.12 [−0.68, +0.92] | 30 (r30–r59) |
| Greedy | 0.24 s | +12.47 [+10.10, +14.78] | 26 |

**Why so slow (tests_and_compute.md §3b).** Around minute 40 of busy night r03, 15 to 17 requests were open while one van carried 6 riders, and each re-plan took 9 to 12 min. The optimizer builds every route for every set of up to 3 new pickups (576 sets per van with 15 open requests) and finds the best drop-off order exactly; re-plans with 6+ parties aboard were 11% of re-plans but 65% of the time.

**Likely questions.**
- *Why 15 minutes?* A compute gate fixed in advance (D-60, the M5a gate: median night 15 min or less, otherwise the number of nights is cut on compute alone), so the planned nights fit on one laptop before 1 Dec. It is not an operational requirement. The script says this aloud.
- *Would more cores or a faster computer fix it?* More cores did not help: each night is a chain of dependent re-plans, each solve uses one thread (so results do not depend on timing), and a busy run needs up to 6 GB, so only 2 fit on 16 GB at once. A faster CPU helps only partly; the cost grows explosively with riders aboard (0.2 s with 3 aboard, 385 s with 7).
- *What machine?* One Apple M4 laptop: 10 cores (4 performance, 6 efficiency), 16 GB; most grids ran 8 workers (B15).
- *Do the busy-night numbers assume the computer keeps up?* Yes. Solve time is not simulated (D-46), so busy-night results are a best case for the optimizer.
- *15.2 vs 15 is nothing. Why not pass it?* The threshold was set before the runs and the probe had shown it was borderline. Moving it after the result is exactly what preregistration prevents. It also cost riders (B8).
- *Did any runs fail?* Across about 2,250 runs, 38 failed one self-check; 37 are explained by a rider no-show that made a late drop-off unavoidable, and 1 (M9, r18) is not. Dropping those nights changes no headline (B17).
- *What was the next idea?* A time budget per re-plan; it would need its own frozen test.

**Sources.** tests_and_compute.md §3; figure_notes.md Figure C; `m5b_run_record`, `m5c_results`, `m5c_diagnostic_results`, `m5d_results`, `m6_results`; `compute_constraints_2026-11-18.md`; decision_log.md D-46, D-51, D-63, D-64; design_decisions.md §4.

---

<a id="s13"></a>
## 13 · Main result: which Lyft rules help, and at what cost? (Figure D)
**Purpose.** Answer the team's question, the main result: the trade-off between requests reached and Lyft bookings, at 5 and 6 vans. The slide introduces the phrase "predict, don't wait" (takeaway) and explains the chart on the right: each dot is one rule; the line is the best trade-off so far; hollow = more bookings, no more requests reached. The pill's side note: "The 6-van comparison was the pre-registered test; the rule-by-rule numbers are estimates." The figure's footnote about the sixth rule is cropped off; if asked, "after 10 min with no van assigned" never fired, so it behaves exactly like Never.

**Told as.** Assumed (held fixed): the optimizer; full normal evenings; patience median 18 min, Lyft median 8 min, every rider accepts. Varied: the Lyft rule, at 5 and 6 vans. Showed: rules that act on the predicted wait reach the most riders at 5 vans; with 6 vans every rule is within about two points of Never (H3). Slides 14 to 18 then vary what was held fixed.

**Evidence (30 full normal evenings per fleet size, optimizer C).**
| Rule | 5 vans: not reached ≤ 20 min | bookings / 100 | 6 vans | bookings / 100 |
|---|---|---|---|---|
| Never | 23.8% | 0.0 | 14.2% | 0.0 |
| After 15 min | 22.4% | 1.9 | 14.3% | 0.3 |
| After 10 min | 22.4% | 7.6 | 14.5% | 2.1 |
| Predicted wait > 15 min | 17.5% | 8.8 | 13.3% | 2.2 |
| Lyft sooner by 2 min | 15.6% | 12.1 | 12.4% | 3.4 |

Against Never at 5 vans (**pre-specified estimates**, 95%, not tests): −8.2 [−9.6, −6.8] (Lyft sooner), −6.3 [−7.6, −5.1] (predicted wait), −1.4 for both elapsed rules. At 6 vans the best gain is 1.8 [1.0, 2.6]. **H3 is the one confirmatory test** (98.3%): rules matter less with a sixth van, +2.74 [+2.12, +3.42].

**Likely questions.**
- *Which rule do you recommend?* None. No rule dominates another under the frozen rule; we report the trade-off with no single score (D-45, D-50). The choice depends on what a Lyft trip is worth to Hopkins, which we do not know.
- *How is the line drawn?* A rule is on it if it reaches more riders than every rule with fewer bookings (paired interval below 0). Descriptive (figure_notes.md).
- *Why do transfers not reach everyone?* 28–47% of transferred riders cancel before the Lyft arrives under our assumptions (M7 §6).
- *Is a sixth van a fair comparison?* Same evenings with one more van (D-37); a description, not a test (M7 §5).
- *Does a sixth van beat any Lyft rule?* Descriptively, with means only (no paired interval across fleet sizes): 6 vans with no rule leave 14.2% not reached; 5 vans with the best rule leave 15.6%.
- *Is a van cheaper than the Lyft trips?* Out of scope: the model has no money in it (D-45). We report bookings, not dollars.

**Sources.** `m7_results_2026-11-24.md` §1–§6; figure_notes.md Figure D; decision_log.md D-65 (approved 27 Nov).

---

<a id="s14"></a>
## 14 · Does "predict, don't wait" need the optimizer? (M9 part G; new in v0.3)
**Purpose.** Unlock the dispatcher dial once: does the rule finding depend on the optimizer? And what is re-planning worth, in Lyft bookings?

**Told as.** Assumed so far: the optimizer as the fixed dispatcher. Varied: greedy instead (same 30 evenings, same rules, same assumptions as M7). Showed: the predicted-wait finding holds, more strongly (11 to 14 points fewer requests missed than greedy alone); and with a predicted-wait rule greedy beats the optimizer with no Lyft. The cheapest tested rule that does it needs 11.4 Lyft bookings per 100 requests. Never call 11.4 (or "about 11") a break-even: rules between the tested ones were not run, and Figure F no longer draws lines between dots for that reason.

**Evidence (5 vans; m9_results §2; exploratory).**
| Dispatcher + rule | Not reached (%) | Bookings per 100 |
|---|---|---|
| Optimizer, no Lyft | 23.8 | 0 |
| Greedy, no Lyft | 30.5 | 0 |
| Greedy + After 10 min | 26.8 | 10.7 |
| Greedy + Predicted wait > 15 min | 19.0 | 11.4 |
| Greedy + Lyft sooner by 2 min | 16.8 | 14.1 |
| Optimizer + Lyft sooner by 2 min | 15.6 | 12.1 |

- G1: under greedy, Predicted wait > 15 −11.5 [−13.0, −9.8]; Lyft sooner by 2 −13.7 [−15.5, −11.9] against greedy alone.
- G2: gain per booking 1.01 and 0.97 against 0.35 for After 10 min (about threefold).
- G3: the predicted-wait rules gain about 5 points more under greedy than under the optimizer (−5.2 [−7.2, −3.3]; −5.5 [−7.7, −3.3]).
- G4: greedy alone is +6.7 [+4.8, +8.6] worse than the optimizer alone; greedy + Predicted wait > 15 is −4.8 [−6.2, −3.5] better, at 11.4 bookings per 100 (the cheapest tested rule that does). At 6 vans no rule under greedy matches the optimizer alone (closest −0.8 [−1.7, +0.1]).

**Likely questions.**
- *So should Hopkins use greedy plus Lyft?* No recommendation. G is a baseline, not TransLoc, and pricing re-planning in Lyft bookings on one measure is not a cost comparison (D-45).
- *Is 11.4 a break-even?* No. It is the bookings of the cheapest tested rule that beats the optimizer alone. A threshold between the tested ones might do it for fewer; greedy + After 10 min spends 10.7 and does not.
- *How can greedy use a predicted-wait rule?* Under greedy a pending request has no feasible insertion; M9 pairs greedy with these rules through a runtime wrapper (no frozen file edited), and a test shows the wrapper leaves greedy with Never and After 10 min event-identical (D-67).
- *Why do the rules help greedy more?* Greedy leaves more riders stranded, so a rule that spots them early has more to fix (M9 §2b reading).
- *Strict version?* 27 nights: G1 and G2 hold; at 6 vans greedy + Lyft sooner becomes a borderline match (upper bound −0.00). No headline changes.

**Sources.** `m9_results_2026-11-27.md` §1, §2, §5; `m9_run_record_2026-11.md`; decision_log.md D-45, D-67.

---

<a id="s15"></a>
## 15 · What we could not calibrate, and how far we moved it (new in v0.3)
**Purpose.** One table of every assumption we could not calibrate, its base value, the range we tried, and where the result is. Credits Prof. Kearsley's 25 Nov question on the slide.

**Evidence (tests_and_compute.md §2).**
| Assumption | Base | Range tried | Why it matters | Where |
|---|---|---|---|---|
| Rider patience | median 18 min | 12 to 27 min (M8); 12 min with the others (M9 J) | moves the Lyft gain most | slides 16, 17 |
| Lyft arrival delay | median 8 min | 5.3 to 12 min (slide and Figure E: "about 5") | a slow Lyft arrives after riders leave | slides 16, 17 |
| Acceptance | 100% | 80%, 60% | fewer accept, fewer rescued | slides 16, 17 |
| Dispatcher | optimizer | greedy | does the finding depend on it? | slide 14 |
| Threshold | 15 min; 2 min | 10 to 20; 0 to 5 | riders vs bookings | slide 18 |
| Fleet; load | 5 vans; normal | 6 vans; busy only in first-hour M5 tests | busy full evenings too slow to simulate | slides 11, 12 |

**Likely questions.**
- *Why these ranges?* Plausible ranges (× 2/3 and × 3/2 of the base; 80% and 60% acceptance), not estimates (M8 plan). Each setting scales the same riders' frozen draws, so the riders are identical across settings.
- *Why not calibrate?* No Hopkins data identify them: "Canceled" mixes riders who gave up with transfers (midterm; D-39).
- *Did you try a full factorial?* No (too slow before 1 Dec, D-66). One at a time (M8) and one joint worst case (M9 J).

**Sources.** tests_and_compute.md §2; `m8_plan_2026-11.md`; `m9_plan_2026-11.md`; decision_log.md D-39, D-45, D-50, D-66, D-67.

---

<a id="s16"></a>
## 16 · What if one guess is wrong? (Figure E)
**Purpose.** First half of the answer to Prof. Kearsley's 25 Nov review: how results change when patience, Lyft arrival time and acceptance change, one at a time. Figure E is retitled "One assumption at a time, the predicted-wait rules hold up", so the slide header is a question and does not repeat it; slide 17 follows directly. "All 7 settings" = the base plus six single changes; say "the base and all six changes".

**Told as.** Assumed in M7: patience 18 min, Lyft 8 min, everyone accepts. Varied: one at a time, down and up. Showed: predicted-wait rules ahead in all 7 settings; patience moves the gain most.

**Evidence (5 vans, same 30 evenings, one assumption at a time; points more reached than vans only, 95%).**
| Setting | Lyft sooner by 2 min | Predicted wait > 15 | After 10 min | After 15 min |
|---|---|---|---|---|
| Base | 8.2 [6.8, 9.6] | 6.3 [5.1, 7.6] | 1.4 [0.2, 2.6] | 1.4 [0.7, 2.2] |
| Patience 12 min | 4.6 [3.5, 5.6] | 3.2 [2.1, 4.4] | −0.2 [−1.1, 0.6] | −0.1 [−0.7, 0.4] |
| Patience 27 min | 11.0 [9.6, 12.4] | 8.9 [7.7, 10.1] | 3.4 [2.1, 4.7] | 1.6 [0.8, 2.4] |
| Lyft delay 5.3 min | 9.4 [8.0, 10.9] | 7.4 [6.1, 8.8] | 3.3 [2.2, 4.4] | 1.5 [0.8, 2.4] |
| Lyft delay 12 min | 5.8 [4.6, 7.0] | 4.5 [3.3, 5.7] | 0.0 [−1.2, 1.1] | 1.4 [0.6, 2.2] |
| 80% accept | 6.5 [5.1, 7.9] | 5.0 [3.7, 6.3] | 0.8 [−0.5, 2.0] | 1.0 [0.4, 1.6] |
| 60% accept | 6.0 [4.8, 7.2] | 4.3 [2.9, 5.7] | 0.7 [−0.5, 1.7] | 0.6 [−0.0, 1.3] |

**Likely questions.**
- *Is this a test?* No. It was planned after the M7 results were seen, so it is a sensitivity analysis; plan, settings and readings were frozen before any M8 run (D-66, approved 27 Nov).
- *Why does a faster Lyft not change bookings?* The rules decide before the delay is known, and "Lyft sooner" uses its built-in 8-min guess. Only what happens after booking changes.
- *Do both grey rules lose their gain?* Not in the same settings. "After 10 min" falls to zero with impatient riders, a slow Lyft, and lower acceptance (80% and 60%). "After 15 min" keeps a small gain (interval above 0) in 5 of 7 settings and loses it only with impatient riders and at 60% acceptance. Do not say "both fixed-wait rules lost their advantage".
- *Why are the grey rules weak?* They act after 10 or 15 minutes of waiting; with impatient riders or a slow Lyft, 56–74% of their transfers cancel before the Lyft arrives (mean over nights of each night's share, M8 §5).
- *Does the order of the rules change?* It held within the ranges tried, one assumption at a time. We do not say it "does not change": joint changes were not run, and M8 has no multiplicity control.
- *Does the 20-min measure favour early transfer?* At most one hedged point: even with a slow Lyft, Lyft sooner by 2 min keeps 5.8 [4.6, 7.0] points. We do not claim the measure is neutral by construction.
- *Why does B10 say up to 47% cancel after transfer, but B12 says 49% for After 10 min?* Different averages of the same runs: M7 pools riders across nights; M8 averages each night's share (M8 §5 note). Both are correct for their definition.
- *Are predicted-wait rules better per booking than "After 15 min"?* We do not claim that. Reading (b) compared them with "After 10 min" only; "After 15 min" books rarely, with wide intervals (M8 §4).
- *What about changing several assumptions at once?* M9 part J moved all three to their bad end together: the Lyft gain nearly vanishes (slide 17). A full factorial was not run.

**Sources.** `m8_results_2026-11-26.md` §1–§5, §7; figure_notes.md Figure E; decision_log.md D-66; reply draft of 25 Nov.

---

<a id="s17"></a>
## 17 · What if all three guesses are wrong together? (M9 part J)
**Purpose.** The second half of the answer to Prof. Kearsley: one at a time the predicted-wait rules hold; all three bad together, the Lyft benefit nearly vanishes. The reason is on screen: "About 2 in 3 riders handed to Lyft give up before it arrives" (64.4% and 69.2% for the predicted-wait rules; 79.0% and 85.7% for the elapsed-wait rules; about 30% at base). Figure G's title ("Every rule's gain shrinks toward zero when all three go wrong") does not repeat the header.

**Told as.** Assumed in M8: one guess moved at a time. Varied: patience × 2/3 (12 min), Lyft delay × 3/2 (12 min) and acceptance 60%, together (optimizer, 5 vans, 30 evenings). Showed: the best rule's gain falls from 8.2 to 1.0 (borderline), predicted wait > 15 is a tie, the elapsed-wait rules are slightly worse than vans only.

**Evidence (m9_results §3; the slide flips the sign so positive = better, as in Figure E).**
| Rule | Effect vs vans only (note's sign) | Shift from base | Bookings per 100 | Cancel after transfer |
|---|---|---|---|---|
| After 10 min | +0.7 [−0.1, +1.5] | +2.1 | 2.3 | 79.0% |
| After 15 min | +0.2 [−0.5, +0.8] | +1.6 | 0.4 | 85.7% |
| Predicted wait > 15 | −0.8 [−1.7, +0.1] | +5.5 | 3.7 | 69.2% |
| Lyft sooner by 2 | −1.0 [−2.0, −0.06] | +7.1 | 6.1 | 64.4% |

**Likely questions.**
- *Is the 1.0 real?* Only just: its upper bound is −0.06 in the main version, +0.02 in the strict version (28 nights), where it no longer holds.
- *Is this worse than adding up M8?* Slightly less: the joint shift for Lyft sooner (+7.1) is close to the sum of M8's single shifts (+3.6 + 2.4 + 2.2 = +8.2). The three act roughly additively.
- *Why does the gain vanish?* Impatient riders give the rules less time, a slow Lyft arrives after more have left, and fewer accept. About two thirds of transferred riders cancel before the Lyft arrives (64 to 86%), against about 30% at base.
- *So is "predict, don't wait" wrong?* No: the predicted-wait rules still tie or slightly beat vans only, while the elapsed-wait rules are slightly worse. The ranking survives; the size does not.
- *Is the joint worst case likely?* We do not know; none of the three is calibrated. It is a stress test, not a forecast.
- *Which vans-only run is the reference?* The M8 impatient-riders run (28.9% not reached); Lyft delay and acceptance do not change a vans-only night.

**Sources.** `m9_results_2026-11-27.md` §3; `m8_results_2026-11-26.md` §2, §5; tests_and_compute.md §1, §2; decision_log.md D-45, D-50, D-67.

---

<a id="s18"></a>
## 18 · The threshold is a cost dial, not a right answer (M9 part S; new in v0.3)
**Purpose.** Show that the thresholds we froze (15 min, 2 min) were not special, and that choosing one is a cost decision. The slide says why 29 evenings: night r18 was dropped after it failed a self-check the diagnosis tool could not explain (the frozen rule drops such a night; B17).

**Told as.** Assumed: 15 and 2 min, chosen before M7. Varied: 10, 15, 20 min (predicted wait) and 0, 2, 5 min (Lyft sooner). Showed: monotone, diminishing returns, no best threshold.

**Evidence (m9_results §4; 29 nights, r18 out).**
| Rule | Not reached | Bookings per 100 | vs vans only (95%) |
|---|---|---|---|
| Vans only | 23.8% | 0 | |
| Predicted wait 20 / 15 / 10 | 19.9% / 17.6% / 14.7% | 3.8 / 8.8 / 17.7 | −3.8 / −6.2 / −9.1 |
| Lyft sooner 5 / 2 / 0 | 18.2% / 15.7% / 14.5% | 6.3 / 12.0 / 15.8 | −5.5 / −8.0 / −9.2 |

Steps: 0.47, 0.33 (predicted wait) and 0.44, 0.32 (Lyft sooner) extra riders reached per extra booking.

**Likely questions.**
- *Which threshold do you recommend?* None. Every step buys more riders and more bookings; where to stop depends on what a Lyft trip is worth to Hopkins, which is not in the model (D-45).
- *Why do 15 min and 2 min differ from slide 13?* Night r18 is out of this part (one unexplained failed check; plan §5), so 17.6% and 15.7% here vs 17.5% and 15.6% in M7.
- *Which family is better?* At similar booking levels Lyft sooner reaches slightly more riders, but the difference is small and was not tested.
- *Is the last step real?* Lyft sooner 2 → 0 is −1.2 [−2.2, −0.3]; in the strict version (26 nights) −0.9 [−1.8, +0.05], not clearly better.

**Sources.** `m9_results_2026-11-27.md` §4, §5; `m9_run_record_2026-11.md`; decision_log.md D-45, D-67.

---

<a id="s19"></a>
## 19 · Same Lyft cap: which rule should spend it? (M10 on full evenings; rewritten in v0.6)
**Purpose.** If nobody can price a Lyft trip, cap the number of Lyft handovers instead: when both rules have the same cap, does acting on the predicted wait still beat waiting for time to pass?

**Status (say it if asked).** Exploratory. Miles first ran the idea on the small pilot (MP-1, 28 to 29 Nov). On 30 Nov the team re-ran his headline comparison on full evenings (M10). Its comparisons, nights, cap and decision rules were frozen before any M10 run (plan sha `30cc07b67391`), but after the pilot results were seen, so it is exploratory, not confirmatory. D-68 is proposed and not yet approved by the team.

**Setting: the same as slide 13** (v0.7 says "base rider assumptions, as on slide 13"; v0.6 said "slides 13 to 18", which was loose: slides 16 and 17 moved the assumptions, slide 19 uses the base ones). Full normal evenings (L6 base, 168 requests), 5 vans, M7's 30 evenings, the optimizer as in M7, base rider assumptions (patience median 18 min, Lyft median 8 min, everyone accepts). **The cap:** at most 11 handovers to Lyft per evening for each rule; once spent, the rule stops firing. 11 = 0.85 × 12.77, the mean bookings of "after 10 min" uncapped in M7, the same ratio as Miles's pilot cap (5 against 5.9).

**What it shows** (`m10_results_2026-11-30.md`; paired bootstrap over 30 evenings, B 10,000, seed 20261110):
| Plain name | Code | Not reached in 20 min | Bookings per 100 requests | P90 wait |
|---|---|---|---|---|
| After 10 min, capped at 11 | R1(10)+cap11 | 22.0% | 5.6 | 12.3 min |
| Predicted wait over 15 min, capped at 11 | R2(15)+cap11 | 19.0% | 6.0 | 11.9 min |
| Difference (predicted wait minus after 10 min) | | −3.0 points [−4.0, −2.0] | +0.5 [+0.1, +0.9] | −0.4 min [−0.9, +0.2] |

- Predicted wait is better under the cap: the whole interval is below 0, and below −2, so also better under the D-50 margin. Its extra bookings sit well inside the 2-per-100 margin. It dominates under D-50 amendment 1 at bookings margins 1 and 2.
- Same answer on the 15-min measure (−4.0 [−5.4, −2.4]) and in the strict version (27 evenings, −3.1 [−4.2, −2.0]).
- **Against the pilot:** 41.1% vs 32.1% on the pilot, about 9 points. On full evenings the gap is 3, about a third. Two vans meeting a one-hour burst exaggerate the gain. Use 3.
- **Why look back loses:** it hands over riders who have already waited 10 minutes, and 49% of them cancel before the Lyft arrives (32% for look ahead).
- **What capping costs:** the look-ahead rule loses 1.5 points [+0.7, +2.4] against its uncapped self for 2.8 fewer bookings per 100; the look-back rule loses nothing clear (−0.4 [−0.9, +0.1]) for 2.0 fewer. Both still beat vans only (−4.8 and −1.8 points). Descriptive, no verdict.
- **How often the cap ran out:** 11 handovers on 70% of evenings (look back) and 87% (look ahead). A handover becomes a booking only if the rider is still waiting when it is placed, so bookings can be below 11 when the cap is spent (the plan's bookings-based count: 23% and 50%).

**Checks.** The new code (Miles's budget code switched off) reproduced M7's event logs exactly on 9 of 9 uncapped runs, so M7's runs serve as the uncapped baselines. Two of 60 capped runs failed the long-ride check; `sim.m7_explain` explains both as excess shared after a van no-show, as in M7. No crash.

**Wording guards.**
- Say "under the same cap, on full evenings with 5 vans and our base assumptions". Not "on Night Ride".
- Do not say the after-10-min rule is "what TransLoc does" or "today's rule". The shuttle office's stated practice (about 14 min without a van assignment, P-13) is unverified and was not modelled.
- A cap counts handovers, not dollars (D-45). One cap value only.
- Do not call it confirmatory: the plan was written after the pilot was seen.

**Likely questions.**
- *Why 11?* To keep the pilot's ratio: 0.85 of what "after 10 min" uses uncapped. Other values would be a new plan.
- *Where is the paced version?* Not re-run. Its demand curve is the full 18:00 to 02:00 night and its setting was tuned on the pilot (M10 plan §3). It stays a pilot result (`miles_lyft_budget_results.md`).
- *Does the predicted-wait rule beat the uncapped after-10-min rule?* On means, yes: 19.0% against 22.4%, with fewer bookings (6.0 against 7.6 per 100). That pair was not a planned comparison, so it has no interval.
- *Would the gap hold with impatient riders?* Not tested; M8 and M9 show the size of any Lyft gain depends on patience.
- *The cap is 11 an evening, but the table shows 9.3 and 10.1 bookings. Why?* The cap counts handovers. A handover becomes a booking only if the rider is still waiting when the order is placed 2 minutes later; riders who give up in that lag use up the cap without a booking. Handovers per evening: 10.3 and 10.6. The slide's "capped at 11 Lyft bookings" is shorthand for "11 handovers".
- *11 is 0.85 of bookings, but the cap counts handovers. Is that mixing units?* Slightly. The ratio copies the pilot's choice (cap 5 against 5.9 bookings uncapped). It sets how tight the cap is; it is not a calibrated budget. Other values would be a new plan.
- *Uncapped, slide 13 shows a 4.8-point gap between these two rules. Why only 3 here?* The cap bites the predicted-wait rule harder: uncapped it books 8.8 per 100, capped 6.0, and it loses 1.5 points; the look-back rule loses nothing clear. Both numbers are honest; they answer different questions (no limit vs the same limit).
- *How often did the cap run out?* All 11 handovers were used on 70% of evenings (look back) and 87% (look ahead).
- *Did adding the cap code change any earlier result?* No. With the cap switched off, the new code reproduced M7's event logs exactly on 9 of 9 runs.
- *Is this approved?* No. D-68 was proposed on 30 Nov and is not yet approved by the team (backup B19). Its plan was frozen before the runs.
- *Is the cap a recommendation for Hopkins?* No. One cap value, no prices (D-45), one assumption setting, 5 vans, normal evenings.

**Sources.** `research_notes/m10_results_2026-11-30.md`; `m10_plan_2026-11.md` (frozen 30 Nov 08:11 ET); `outputs/sim/m10/comparison_m10.md`; `miles_lyft_budget_results.md` (pilot); decision_log.md D-45, D-50, D-68.

---

<a id="s20"></a>
## 20 · Dynamic allocation: shape the budget, don't flatten it (Lyft-budget follow-up; new in v0.5)
**Purpose.** Same monthly Lyft total, split across nights by weekday instead of evenly: does the shape alone change outcomes?

**Status and setting.** Exploratory, on the small pilot (2 vans, 28 requests, one hour, 30 nights), not frozen in advance, not yet reviewed by the team. Unlike slide 19, it was not re-run on full evenings: those evenings have no weekday pattern (M10 plan §3).

**The recipe** (results note, Phase 5; design doc §7). A night's cap = round(90 × that weekday's rate / 10,821). Rates are April's Lyft riders per day by weekday (insight T07): Mon 393, Tue 309, Wed 378, Thu 315, Fri 496, Sat 412, Sun 229. Night r00 is mapped to Wednesday 1 April 2026, so the 30 nights have April's day counts (Wednesday and Thursday 5 each, other days 4), and the rate-weighted total is exactly 10,821. Caps: Sunday 2, Friday 4, every other day 3. The month total is 90, an average of 3 a night: the same as the flat cap of 3.

**What it shows** (means over 30 nights):
| | Flat cap (3 a night) | Shaped by weekday |
|---|---|---|
| Bookings per night | 2.7 | 2.7 |
| Not reached in 20 min | 42.4% | 42.3% |
| P90 wait | 18.8 min | 18.5 min |
| Typical (median) wait | 8.85 min | 8.95 min |

**How to read it.**
- Under the D-50 amendment 1 rule the shaped split comes out ahead of the flat cap (results note), **through the P90 wait only**. Re-run 30 Nov, paired 95%: primary −0.12 points [−0.60, +0.36] (not better); P90 −0.27 min [−0.56, −0.03] (better); bookings identical. The typical wait is 0.1 min longer.
- Only the 4 Friday and 4 Sunday nights have a different cap from the flat version; the other 22 nights have the same cap in both. So the difference comes from 8 nights (on the primary measure, 5 nights differ at all).
- The pilot nights are independent draws with no weekday pattern; the weekday is a label from the mapping above. Any gain comes from moving bookings between nights (a cap of 4 on some nights helps a little more than a cap of 2 on others hurts), not from following real weekday demand. The design doc says this itself.
- Fair summary: **shaping the budget costs nothing here; whether it helps needs evenings with real weekday demand**, which the project has not built.

**Wording guards.** Do not say "statistically dominates" (v0.6's wording, removed from the slide in v0.7); say "same bookings and share reached, slightly shorter slowest waits". Miles tried eight budgeted or paced variants (nine counting the first pacing setting) with no multiplicity control, so a small winner among them is weak evidence.

**Likely questions.**
- *Why 90?* Thirty nights × 3, so the shaped and flat versions have the same average.
- *Would this work at Hopkins?* Not shown. It needs scenarios whose demand really varies by weekday.
- *Is 0.1 point within noise?* Yes. Re-run on 30 Nov: −0.12 points [−0.60, +0.36]. The interval includes 0, and only 5 of 30 nights differ at all (3 better, 2 worse). The comparison rule counts it as "dominates" only because the P90 wait is shorter, −0.27 min [−0.56, −0.03], with the same bookings. Treat it as "no cost", not "a gain" (`reviews/revalidation_v0.6_2026-11-30.md` §3).
- *Does it dominate on the primary measure?* No. It is no worse on the primary measure and better only on the P90 wait. v0.7's slide says exactly that; v0.6's overclaimed.

**Sources.** `research_notes/miles_lyft_budget_results.md` (Phase 5, including the median-wait note added 29 Nov); `miles_dispatcher_lyft_budget_design.md` §7; insight T07 (`docs/evidence/insights/`, restricted).

---

<a id="s21"></a>
## 21 · What this does not show
**Purpose.** State the limits plainly, in the words the results notes use.

**Items and where each comes from.**
- Synthetic evenings from aggregates (D-02; every results note).
- Assumed patience, Lyft delay and acceptance; levels assumption-dependent. One at a time the ranking held (M8 §7: "the level of the gain (5–11 points for R3(2)) is assumption-dependent; the ranking R3(2) ≥ R2(15) > R1 rules is not"); all three bad together the Lyft benefit nearly vanished (M9 §3). The ranking of the families survives; the size does not.
- Lyft rules on the base pattern only (M7 §9; D-65); M9 J and S at 5 vans only (M9 §5).
- High-load full evenings limited by compute (D-51 confirmation, approved 27 Nov; M5c, M5d).
- Solve time not simulated (D-46, `scenario_spec.md` §17): busy-night results are a best case for the optimizer (what exact re-planning could achieve if the computer kept up).
- Lyft supply unlimited; the base case assumes every rider accepts Lyft (acceptance 80% and 60% only in M8).
- K = 3 checked against K = 4 on 8 moments only; M8 and M9 have no multiplicity control (descriptive); the shuttle office's stated 14-minute practice was not modelled.
- TransLoc is the vendor dispatch software Night Ride uses; it also re-plans (D-25). We did not model it: greedy is a simple baseline and the optimizer is not a model of TransLoc (D-25, D-51; M5b). The card is worded so it does not undercut the comparison: the comparison is optimizer vs a simple baseline, stated as such from slide 6.
- No recommendation and no best threshold (M7 §9, M8 §7, M9 §5); M9 G prices re-planning in bookings, not dollars (D-45).
- Spoken only (the slide is unchanged from v0.4): the Lyft cap (slide 19) used one cap value; the weekday split (slide 20) only the small pilot setting (2 vans, 28 requests, one hour). Both are exploratory.

**Likely questions.**
- *So what is the use?* A defensible comparison within a stated model: which kinds of rules work and why (predict early rather than wait), and how much a sixth van is worth relative to Lyft, ready to be re-run with real trip data.
- *Why not calibrate patience and Lyft delay?* No trip-level records reached us (D-02); the April dashboards give totals, not individual waits or cancellation times. So we moved each guess over a range (slides 15 to 17) instead of fitting it.
- *How would you validate this?* With trip records: replay real nights, compare simulated and observed waits and cancellations, then fit patience and Lyft delay. Until then the comparisons are the claim, not the levels.
- *Lyft supply is unlimited in your model. Does that matter?* It flatters every Lyft rule equally; a Lyft that is slow on busy nights is partly covered by the slow-Lyft setting (median 12 min) on slide 16. A load-dependent Lyft delay was not modelled.
- *Why only normal evenings for the Lyft rules?* Busy full evenings were too slow to simulate exactly on our laptop (slide 12; D-51).
- *Does the Lyft cap change any limit here?* It adds two: one cap value, and the weekday split only on the small pilot (spoken on this slide).

---

<a id="s22"></a>
## 22 · Takeaways
**Purpose.** Four sentences a listener can repeat.
**Wording guard.** Takeaway 3 says the predicted-wait rules "reach the most riders", "under either dispatcher and with one guess moved at a time"; the script keeps "one assumption at a time". Do not upgrade it to "best value per booking" (M8 §4), "robust to all assumptions" (M9 J) or "recommended" (M7 §9). Takeaway 1's 11.4 bookings is the cheapest tested rule with which greedy overtakes the optimizer alone (M9 G, exploratory): not a break-even and not a cost comparison.
**Likely questions.**
- *What should Hopkins do?* We do not recommend a rule: the model has no prices (D-45) and the rider behaviours are assumed. What we can say: if Lyft is used, decide on the predicted wait, not on time already waited; and greedy needed a predicted-wait rule and 11.4 Lyft bookings per 100 requests to overtake the optimizer alone (the cheapest tested rule that did; not a break-even).
- *Which result is the most solid?* Optimizer beats greedy (the one preregistered test at 5 vans, −6.35 [−8.65, −4.17]; it replicates on fresh nights). Then "predict, don't wait": it holds under both dispatchers, one assumption at a time, and under the same Lyft cap (slide 19, exploratory).
- *Which results are confirmatory?* M5b's 5-van test, the two shortcut tests (M5c, M5d) and H3 in M7 (rules matter less with a sixth van). Everything else is an estimate, a sensitivity analysis or exploratory, and is tagged on its slide.
- *Is a sixth van better than Lyft?* Descriptively: 6 vans with no Lyft leave 14.2% not reached; 5 vans with the best rule 15.6%. No paired interval across fleet sizes, and no cost, so we do not rank them.

**Sources.** As slides 11 to 18; slide 19 answers from `m10_results_2026-11-30.md`.

---

<a id="s23"></a>
## 23 · Thank you
Closing slide; backups follow (jump table in the script and on the backup divider, PowerPoint position 28).

---

## Backup slides (B1 to B20)
| Backup | Slide | Content | Sources |
|---|---|---|---|
| B1 | 25 | Plain names and codes, including M9 thresholds and the joint setting | scenario_spec.md §6; M7 §3; M9 plan; D-60, D-63, D-64, D-67; M4 note |
| B2 | 26 | How the optimizer chooses: cost terms, waiting penalty figure, K and M | D-51 (update), D-52 and amendments; model_design.md; M6 §1; midterm figure f5_phi |
| B3 | 27 | The chain of tests in full, M5a to M6 (question, assumed, varied, showed, kind) | tests_and_compute.md §1; M5a to M6 notes; D-51 |
| B4 | 28 | The chain of tests in full, M7 to M9 | tests_and_compute.md §1; M7, M8, M9 notes |
| B5 | 29 | Optimizer vs greedy, all six M5b cells; why the re-plan timer barely matters | M5b preview; design_decisions.md §11 |
| B6 | 30 | Figure B: every night (core slide 11 in v0.2) | figure_notes.md Figure B; M5b preview; M6 §3 |
| B7 | 31 | Secondary measures (first hour) and five full evenings | M5b preview; M6 §1, §3 |
| B8 | 32 | The shortcut that failed its pre-set bar (core slide 13 in v0.2) | M5c results; diagnostic; D-63 |
| B9 | 33 | The two shortcut tests; where the compute goes | M5c, diagnostic, M5d notes |
| B10 | 34 | Lyft rules at 5 vans, all measures | M7 §2, §6 |
| B11 | 35 | Lyft rules at 6 vans; H3; the dominance tie problem | M7 §1, §4, §8 |
| B12 | 36 | One-at-a-time sensitivity table; cancellations after transfer | M8 §2, §5; figure_notes.md Figure E |
| B13 | 37 | Lyft rules under greedy, 5 and 6 vans, G1 to G4 | M9 §2 |
| B14 | 38 | All three at once (detail) and the threshold steps; strict versions | M9 §3, §4b |
| B15 | 39 | Computing per test (runs, machine time, elapsed, per run) | tests_and_compute.md §3a; run records |
| B16 | 40 | What was painful, and why (six tiles) | tests_and_compute.md §3b |
| B17 | 41 | Why some nights failed a self-check; the one unexplained case (hypotheses labelled untested) | tests_and_compute.md §3c; run records |
| B18 | 42 | Stopping rule and the r26 check failure | D-61, D-62; M5b run record |
| B19 | 43 | Decision status: D-51 confirmation and D-63 to D-67 approved 27 Nov; the Lyft cap (slide 19, D-68) and the pilot cap study (slide 20) not yet reviewed | decision_log.md |
| B20 | 44 | Freeze timeline: when each test was frozen, run and analysed (core slide 10 in v0.3); the pink bar is the M5b pause | result notes and run records; design_decisions.md §6, §7, §10 |

Every backup table of differences says its sign in the header (negative = fewer requests missed = better, as in the results notes); B5, B10 and B14 point to the core slide that shows the same numbers flipped.

## Q&A on compute and failed checks (backups B15 to B17)
- *How long did everything take?* About 2,250 runs on one Apple M4 laptop (10 cores, 4 of them performance cores; 16 GB). The painful part was the M5b busy cell: about 58–60 CPU-hours and 4 days elapsed, including a 3-day pause. M7 took 67 CPU-h (8 h 06 min elapsed), M8 177 CPU-h (32 h, including about 7 h of laptop sleep), M9 28 CPU-h (3 h 40 min). Greedy took under 1 second per night throughout.
- *Why not run in parallel?* We did (8 workers for M7 to M9), but each run then goes about 3× slower; a single busy night cannot be split, because its re-plans depend on each other and each solve uses one thread (for reproducibility); and a busy run needs up to 6 GB, so only 2 fit at once.
- *The laptop slept: are results affected?* No. Runs resumed in place; the solver's budget is a node limit and its time cap did not count the sleep; each run is deterministic. Only elapsed time suffered (M8 results, "Interruptions").
- *Why did some nights fail a check?* The check "no unexplained van ride over the guardrail" fails when a rider does not show, the van waits up to 3 min, and with 2+ riders aboard no drop-off order keeps everyone within their ride limit. The check allows a fixed 150 s per no-show plus 13 s of rounding and nothing for excess that must be shared. The diagnosis tool checks every drop-off order; 37 of 38 flagged runs are explained this way. It is a fact of the night, not a dispatcher or simulator bug.
- *Why did M8 have 26?* Likely, but not tested: with patient riders (13 of the 26) vans carry more people, so a no-show more often lands with 2+ aboard; and the same few evenings (r00, r02, r04) repeat across settings because Lyft delay or acceptance hardly change what the vans do.
- *And the unexplained one?* M9, threshold sweep, predicted wait over 20 min, r18: 289 s over against an unavoidable 258 s, 31 s more than any drop-off order had to give. Possible reasons, not investigated: the optimizer's objective trades this rider's excess against other riders' waits; or a later re-plan inserted a pickup between the no-show and the drop. Under the frozen rule, r18 was dropped from part S.
- *Does dropping flagged nights change anything?* No headline changes. Three single M9 comparisons differ in the strict versions: all-three-bad Lyft sooner by 2 min no longer holds (upper bound +0.02); the Lyft sooner 2 → 0 step is not clearly better (−0.9 [−1.8, +0.05]); at 6 vans greedy + Lyft sooner becomes a borderline match for the optimizer alone (upper bound −0.00).
- *Do these totals include the Lyft-cap re-run (M10, 30 Nov)?* No. The "about 2,250 runs, 38 failed, 37 explained" totals (slide 12 notes, B15, B17) predate it. M10 added 69 runs (13 CPU-h, 2 h 02 min elapsed with 8 workers) and 4 failed checks, all explained: 2 of the 60 capped runs, plus 2 of the 9 equivalence runs, which reproduce M7's own two flagged runs exactly. With M10: about 2,320 runs, 42 failed a check, 41 explained.
- *Why not fix the check?* It is in a frozen file; fixing it would mean re-running everything, so we diagnose each flagged run instead (D-62; tests_and_compute.md §3c). The r26 gap was fixed under the new fingerprint before the full-evening runs (B18), but the check still has no allowance for excess that must be shared among riders.
