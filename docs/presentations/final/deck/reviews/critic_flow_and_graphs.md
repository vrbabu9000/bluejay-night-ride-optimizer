# Critic review: flow and graphs (draft v0.3 preview, 41 slides)

Reviewer stance: presentation coach and data-visualization reviewer, zero prior context.
Materials read: `BlueJay_Final_draft_v0.3_preview.pdf` (rendered at 60 and 110 dpi), `figures/fig_*.png`, `speaking_script.md`.
Slide is 960 x 540 pt (13.3 in wide). "Under 12 pt" below means text that is roughly 7 to 10 pt at slide scale, judged from the 110 dpi render.

---

## Part A. Flow for a zero-context audience (core slides 1 to 21)

### A1. The story as an audience member would retell it

1. **Title.** A team is asking when a campus night shuttle should give up on a waiting rider and send a Lyft instead. Their professor also wants to know when a fancy optimizer beats a simple dispatcher.
2. **Problem.** In April, 1 in 10 picked-up riders waited 18+ minutes, almost half of requests ended "Canceled", and a quarter of riders went by Lyft. Lyft costs Hopkins money, so the hand-off timing matters.
3. **Two questions, two dials.** Two questions: which Lyft rule, and does the optimizer beat greedy. They settle the dispatcher first and lock it, then turn the Lyft dial. (I was briefly confused: the locked dial's needle points at "greedy", not "optimizer".)
4. **Evenings.** No trip data, so they built 30 fake evenings that match April's hourly totals, 168 requests, 5 vans. A busy version has 219.
5. **Assumptions.** Rider patience and Lyft arrival time are guesses (median 18 and 8 minutes). They will compare policies, not claim absolute levels. (I did not know why there was a party-size chart.)
6. **Two dispatchers.** The optimizer re-plans everything every 2 minutes; greedy slots each request once and never moves it. (The route picture did not show me "revisiting"; it showed two routes with scores.)
7. **MILP.** Each van picks exactly one candidate route; any request left out pays a price. A solver finds the cheapest combination, exact over the candidates.
8. **Five Lyft rules.** Never; after 10 or 15 minutes waited; predicted wait over 15; Lyft sooner by 2 minutes. Grey rules look back, blue rules look ahead. A transfer does not stop the clock.
9. **Tests in order.** A big table of six tests with codes and dates, and the results already filled in. (Here I stopped reading and waited for the speaker. I now know the answers before seeing any evidence.)
10. **Honesty.** Same evenings for everyone, pass marks frozen first, paired intervals with a 2-point margin. A Gantt chart of M-codes. (I accept the claim; I did not read the chart.)
11. **Optimizer vs greedy.** The optimizer misses about 6 fewer requests per 100 at 5 vans, 4 with 6 vans, 12 on a busy night. Wins 27 of 30 nights. (What is "pp"? What is "MILP"? Is left good?)
12. **Compute price.** Exact re-planning took up to 23 hours to simulate one busy hour. Two shortcuts failed their bars, so claims are limited to normal nights. (The chart was too small to read; I took the cards.)
13. **Main result.** With 5 vans, "Lyft sooner by 2 min" cuts riders missed from 24% to 16% for 12 Lyft bookings per 100. "After 10 min" is a bad deal. With 6 vans, rules barely matter. (The tag says CONFIRMATORY but the side note says the per-rule effects are not tests. Which is it?)
14. **Greedy check.** Under greedy, predicted-wait rules help even more. Greedy needs about 11 Lyft bookings per 100 to catch the optimizer. (But the grey line crosses the dashed line at about 6 or 7 on the x axis, so the chart seems to say 6 or 7, not 11.)
15. **What we moved.** A table of assumptions and ranges, with slide numbers. (Repeats slide 5 and previews 16 to 18. I skimmed.)
16. **One guess at a time.** Each assumption moved up and down; the two blue rules stay above zero throughout, the grey ones sometimes do not. Patience matters most.
17. **All three bad at once.** If riders are impatient, Lyft is slow and only 60% accept, the Lyft benefit nearly disappears. The ranking of rules survives.
18. **Threshold.** Lowering a threshold reaches more riders and books more Lyfts, with diminishing returns. No threshold is "best"; choosing one means pricing a Lyft trip.
19. **Limits.** Synthetic evenings, assumed behaviour, normal nights only, no solve time, greedy is not the real dispatcher, no costs.
20. **Takeaways.** Re-planning beats greedy; exactness costs compute; predict, don't wait; how much Lyft helps depends on riders.
21. **Thank you / questions.**

### A2. Judgement

**Clear question up front?** Yes. Slide 1 and slide 3 state both questions plainly. This is the deck's strongest structural feature.

**Clear answer at the end?** Mostly. Takeaway 3 ("predict, don't wait") is the answer to the main question, but it is third of four and is phrased as a slogan, not as an answer. A zero-context listener wants one sentence: "Hand a rider to Lyft when the van's own plan says they will wait too long, not after a fixed wait." Takeaway 1 answers Prof. Kearsley's "when does the optimizer beat greedy" with "always, in what we tested", which does not answer "when". The honest answer is "in every condition we tested, and more the busier each van is" (that is literally Figure A's title). Say it.

**Order.** Setup (1 to 5), method (6 to 10), results (11 to 18), limits (19), takeaways (20). The macro order is right. Three local problems:
- **Slide 9 front-loads every result** in a 6 x 6 table before any evidence is shown. It kills suspense and is the first point where attention drops hard (codes M5b, M5c, M9 J, S; dates; "confirmatory/sensitivity/exploratory" undefined). The full chain already exists as B3/B4.
- **Slide 10's Gantt** is a process artifact. The three cards carry the message; the timeline is for a grader who asks. And it overclaims: slide 16 itself says M8 was "planned after M7 was seen", so "the results could not have been tuned after we saw them" is too strong as a deck-wide banner.
- **Slide 15** introduces "what we moved" after slide 14 has already moved the dispatcher, and lists slide numbers as a navigation column. It mostly repeats slide 5.

**Where attention drops.** Slide 9 (table wall), slide 10 (Gantt with codes), slide 12 (unreadable chart, 23.3 hours dominates), slide 15 (table), slide 16 (three small multiples with overlapping bands). Five of the eight densest minutes sit in the middle.

**Missing.**
- **The outcome measure is never defined on a core slide before it is used.** "Not reached within 20 min" first appears as an axis label on slide 11. Define it once, on slide 10 (what counts as "better": share of requests not reached by a vehicle within 20 minutes of asking; lower is better; differences in percentage points).
- **"Points" / "pp"** is never explained.
- **Plain-language stakes.** 24% to 16% at 168 requests a night is roughly 13 more riders reached per evening for about 20 Lyft bookings. One sentence on slide 13 would make the result tangible.
- **What "confirmatory / sensitivity / exploratory" mean.** The coloured tags are used on 9 core slides and never defined.

**Repeated.**
- "All three bad, the Lyft gain nearly vanishes": slides 17 (header, chart title, banner), 19, 20. Five times.
- "Kept our pass marks, limited claims to normal nights": slides 9, 12 (card and banner), 20, B8.
- "Comparisons are the claim, not the levels": slides 5 and 19.
- Slide 17's banner restates slide 16's finding instead of its own.

**Belongs in backup.** Slide 9 table (keep a stripped roadmap), slide 10 Gantt, slide 15 rows "Van dispatcher", "Rule threshold", "Fleet; load" and the "Where" column.

**Time.** About 1,895 spoken words, 15.2 min at 125 wpm plus pauses and three handoffs: 17 to 19 min. Plausible inside 18 to 20, but with no slack, and slides 9, 10, 12, 16 will overrun because the audience is reading. Cutting slide 9 to a roadmap and slide 10 to cards saves about 60 to 80 seconds, which pays for defining the metric.

### A3. Proposed slide order (core)

Same spine; two swaps, two slimmings. New numbers in the left column.

| New | From | Slide | Change |
|---|---|---|---|
| 1 | 1 | Title | none |
| 2 | 2 | Night riders wait | none |
| 3 | 3 | Two questions, two dials | fix dial needle (see B) |
| 4 | 4 | Evenings from April's totals | simplify chart |
| 5 | 5 | Behaviour we assumed | drop party-size panel |
| 6 | 6 | Two ways to dispatch | redraw example to show revisiting |
| 7 | 7 | MILP core | none |
| 8 | 8 | Five Lyft rules | remove math symbols and code |
| 9 | 10 | **How we judge "better"** | three cards plus the outcome definition and "lower is better"; Gantt to backup; soften banner |
| 10 | 9 | **Roadmap: five questions** | questions only, no codes, no "Showed" column; full table stays in B3/B4 |
| 11 | 11 | Optimizer vs greedy | fix signs and labels |
| 12 | 12 | Exactness has a price | enlarge chart, fix sign |
| 13 | 13 | Main result | retag, add stakes sentence |
| 14 | 14 | Greedy check | remove misleading interpolation |
| 15 | 15 | What we could not calibrate | three behaviour rows only (or merge into 16) |
| 16 | 16 | One guess at a time | fix axis wording |
| 17 | 17 | All three at once | de-duplicate title, new banner |
| 18 | 18 | Threshold is a cost dial | minor |
| 19 | 19 | What this does not show | none |
| 20 | 20 | Takeaways | lead with the one-sentence answer |
| 21 | 21 | Thank you | none |
| B | 10 (Gantt) | New backup "Freeze timeline" | moved |

If the slot is tight, merge new 15 into 16 (put the three ranges in the left gutter of 16) and drop to 20 core slides.

---

## Part B. Every graph, diagram and table

### B0. Cross-deck consistency problems (fix these first)

1. **Sign and direction of "better" changes from chart to chart.**
   - Slide 11 (Fig A): optimizer minus greedy, **left / negative = better**.
   - Slide 12 (Fig C): extra riders missed vs MILP, **up / positive = worse**. Greedy is "+12.5 pp" here; on slide 11 the same comparison is "-12 pp". Same fact, opposite sign, consecutive slides.
   - Slides 13, 14, 18, B6 (Fig D, G, H, B): level of "not reached", **down = better**.
   - Slide 16 (Fig E): "fewer riders not reached", **up / positive = better**.
   - Slide 17 (Fig J): "more riders reached", **right / positive = better**.
   - Backups: B10 and B13 negative = better; B12 positive = better (8.2 in B12 is -8.2 in B10); B14 left table "Effect vs no Lyft" negative = better (Lyft sooner -1.0, which slide 17 plots as +1.0) and "Shift from base" positive = worse.
   - **Fix:** one rule for the whole deck. Level charts: "% of requests not reached within 20 min, lower is better", with a "better" arrow on the axis. Difference charts and tables: "riders reached, points, **positive = better**". That means flipping Fig A (optimizer reaches +6 more per 100), flipping Fig C's y axis to "riders lost vs exact optimizer" with a "worse" arrow, and flipping B10, B13 and the left half of B14.

2. **Colour meaning drifts.**
   - Slide 8 defines **grey = elapsed-wait rules, blue = predicted-wait rules**. Fig E and Fig J follow it. Fig H uses navy and light blue for the two predicted rules, consistent.
   - Fig D (slide 13) colours by **"on the frontier"** instead: Never and After 15 are filled navy (same as the predicted rules); After 10 is hollow grey. Rule type is lost.
   - Fig G (slide 14) uses **grey = greedy dispatcher**, navy = optimizer. A viewer primed by slide 8 reads the grey line as "elapsed rules".
   - Fig J uses **blue circle = base guesses, grey square = impatient only**, again reusing the rule colours for a different variable.
   - Slide 6 uses blue and purple for rider r1 and r2.
   - **Fix:** reserve grey/blue strictly for rule type. Dispatcher: use line style (solid optimizer, dashed greedy) or a third hue. Assumption scenarios in Fig J: shape and fill only (hollow = base, half = impatient only, filled red = all three).

3. **Naming drift.** Figures A, C and B6 say **"MILP"**; every slide header and the script say **"optimizer"**. Figures say **"pp"**; the script says "points". Slide 6 introduces "(C)" and "(G)" codes the script says never to read aloud; B9 header uses "full C". Fig E subtitle says "(M8)", Fig E footnote "base = M7", Fig G and H footnotes "(M9)", slide 9 and 10 are built on M-codes. **Fix:** "optimizer", "greedy", "points" everywhere on core slides; no C, G, M-codes, pp on any core slide.

4. **Axis scales differ on charts meant to be compared.** Slide 14 says "same evenings and rules as slide 13", but slide 13's y runs 10 to 25% and x 0 to 12, slide 14's y runs about 13 to 31% and x 0 to 16, slide 18's y 14 to 24% and x 0 to 18. **Fix:** one frame for D, G, H: y 10 to 32%, x 0 to 16.

5. **Duplicated titles.** Slide 17 header and chart title are identical ("All three guesses bad at once: the Lyft gain nearly vanishes"). Slide 16 header and chart title say the same thing in different words, plus a third subtitle line. **Fix:** strip in-image titles from figures that go on titled slides, or make the chart title the axis-level "what you are looking at" line.

6. **Text size.** Tick labels, callouts and footnotes inside Figures A, C, D, E, G, H, J and B6 are roughly 7 to 10 pt at slide scale. Fig C (slide 12) is the worst: tick labels and callout boxes are about 7 pt and unreadable from the back row. Slide footers ("Source: ...") are about 6 pt; fine as a paper trail but they are clutter on a projected slide. **Fix:** re-export figures with tick labels at 14 pt+ and callouts at 12 pt+ at the size they are placed; or place them larger.

7. **Status tags undefined.** CONFIRMATORY / SENSITIVITY / EXPLORATORY / ASSUMED / OBSERVED / DERIVED chips appear on 11 core slides but are never defined. **Fix:** a three-line legend on the new "How we judge" slide.

### B1. Item-by-item verdicts

#### Core slides

**S2. Three stat cards (OBSERVED).** Readable in 10 s. Card border colours (red, gold, blue) carry no meaning; harmless. "Canceled" in quotes is good. **Keep.**

**S3. Two dials diagram.** The locked dial's needle points straight up at the grey word "greedy", while "optimizer" sits inside the dial at the bottom left. At a glance the dispatcher is **set to greedy**. "greedy" is about 9 pt. The right dial's 1 to 5 numbering and colours (grey 1 to 3, blue 4 and 5) match slide 8. **Fix:** point the needle at an "optimizer" label outside the rim, put "greedy" opposite it at the same size, keep the lock.

**S4. Requests per hour (bar chart).** The message is three numbers (64, 50, 54). The legend ("exact 5ρ_h", "floor of 5ρ_h", "leftover unit", "+1") is rounding machinery that a zero-context viewer cannot parse in 10 s. "(5 vans)" in the caption is irrelevant to request volume. **Fix:** plain three bars with value labels, no legend, no dashed lines; caption "Requests per hour, one built evening (168 total)". Rounding detail to backup.

**S5. Three assumption panels.** Party size is not mentioned in the script and is not one of the "guesses" in the ASSUMED line, so it confuses what is assumed. "XL" unexplained. "Patience (placeholder)" sounds unfinished. "median 18" lacks "min". The Lyft-delay panel has two dashed lines and only one is ever explained (median 8). **Fix:** drop party size (or tag it separately as derived); retitle "Rider patience (assumed)" and "Lyft arrival (assumed)"; label both dashed lines ("median 8 min", "90th pct 15 min" or whatever it is); add "min".

**S6. Route example (timeline plus stacked bars).** The slide's claim is "the optimizer may revisit earlier choices", but the picture shows two fixed routes and their scores. It does not show revisiting, or greedy. "dwell omitted", "route score (points)" and the up/down triangles need decoding. Green waiting/riding/driving palette appears nowhere else. **Fix:** redraw as two frames: (1) greedy inserts r2 after r1 and is stuck; (2) the optimizer, on r2's arrival, swaps the order and saves X points. Or **move to backup** and let the two text cards carry the slide.

**S7. MILP formulation (equation box).** Clean, large, readable. Notation is standard and defined beneath. For a math course this is the right density. **Keep.** Small fix: say "minimise total cost" in words above the Σ line for the non-specialists.

**S8. Transfer timeline plus five rule boxes.** Timeline carries math symbols (t_r, τ, ℓ, λ_r) and a code name "(xfer_hold)". "Never" is boxed in grey, but the legend says "Grey: act on time already waited"; Never does not act at all. **Fix:** remove symbols and "xfer_hold" (use "request", "decide", "book", "Lyft arrives", "drop-off"); give Never a white outlined box and change legend to "Grey: wait-time rules. Blue: predicted-wait rules. White: no Lyft."

**S9. Test chain table.** Six columns, six rows, text about 9 to 10 pt, codes and dates in column 1, results given before evidence. Not readable in 10 s, nor in 60. Kind colours (blue/yellow/purple) do match the chips used later, which is good. **Move to backup** (B3/B4 already hold it) and replace with a 5-line roadmap: "1 Does re-planning beat greedy? 2 Can we afford it? 3 Which Lyft rule? 4 Does it depend on our guesses? 5 On the dispatcher? On the threshold?" No codes, no answers.

**S10. Freeze Gantt plus three cards.** The cards are good. The Gantt uses M-codes, a pink "paused" bar and a 10 pt footnote about SHA-256; it is evidence for a grader, not a story beat. The banner "could not have been tuned after we saw them" overclaims for M8/M9, which slide 16 says were planned after M7. **Fix:** keep the three cards, add the outcome definition and "lower is better", add the tag legend; **move the Gantt to backup**; banner: "Every test's pass mark was fixed before its own runs."

**S11. Figure A (dot-and-interval by condition).** Good form: one row per condition, highlighted test row, shaded ±2 margin, direction arrows. Problems: "MILP" and "pp" unexplained; negative = better is the opposite of slides 16 and 17; the "Agreed margin (±2 pp)" label and tick labels are about 9 pt; the row label boxes look like buttons. Header and chart title are different (good). **Fix:** "optimizer", "points"; flip to "more requests reached than greedy, points" so the dots sit at +4, +6, +12 to the right; enlarge ticks; plain-text row labels.

**S12. Figure C (compute time vs riders lost, log x).** The idea is excellent; the execution does not project. Ticks and callouts about 7 pt, y-axis label is a long rotated phrase, "within ±2 pp" band label tiny. The fixed-drop-order dot sits exactly on the 15-min budget line, so it reads as a pass; the 0.2-min miss is invisible. Greedy shows "+12.5 pp" here vs "-12 pp" on slide 11. Chart title says "the shortcuts cost riders" but one shortcut (6+ parties) cost nothing measurable. The "CONFIRMATORY speed-up tests" chip floats under the cards. **Fix:** make the chart take two-thirds of the slide; callouts 12 pt+; annotate "15.2 min: missed the 15-min bar"; title "Shortcuts were either too slow or cost riders"; y axis "Riders lost vs exact optimizer (points), down is better" or flip per B0.1; move the chip to the top-left like every other slide.

**S13. Figure D (riders missed vs Lyft bookings, 5 and 6 vans).** Best chart in the deck conceptually: cost on x, outcome on y, one dot per rule. Problems: the connecting line is an efficient frontier but is not labelled as one; hollow vs filled is not explained (it means "off the frontier", not rule type); colour does not follow slide 8's grey/blue rule types; the 6-van panel's labels crowd and After 15 is a hollow circle nearly under Never; the CONFIRMATORY chip contradicts the side note "per-rule effects: pre-specified estimates". Footnote about "no van assigned" is a code leak for a rule that is not on slide 8. **Fix:** colour by rule type (grey/blue), label the line "best trade-off", explain hollow = "costs more for no gain"; chip "PRE-SET ESTIMATES" with "one formal test: 6 vans" in the note; drop the R1u footnote to backup; add one stakes line ("about 13 more riders a night for about 20 Lyft bookings", check numbers); share axes with slides 14 and 18.

**S14. Figure G (greedy vs optimizer with rules).** Headline: "Greedy needs about 11 Lyft bookings per 100 to beat the optimizer." But the straight grey line from greedy-no-Lyft (0, 30.5%) to greedy + predicted wait (11.4, 19.0%) crosses the dashed "optimizer, no Lyft" line at about **6.6 bookings**. The chart visually contradicts its own title and the takeaway "worth about 11 Lyft bookings". Lines between discrete rules are not interpolable. Grey = greedy clashes with grey = elapsed rules. The legend on the right is text only, with no swatch. Greedy's elapsed-wait rules (including After 10 min at 10.7 bookings, which does **not** beat the optimizer) are omitted, which hides why "11" and not "about 7". **Fix:** remove the connecting lines (or make them faint and dotted with "rules are discrete; no policy exists between points"); mark the greedy points that fall below the dashed line in a highlight; optionally add greedy's After 10 min point to show "10.7 bookings is not enough if spent badly"; use dashed line style for greedy instead of grey; match axes to slide 13.

**S15. Assumption table.** Six rows by five columns, about 11 to 12 pt; readable but slow. Rows 4 to 6 (dispatcher, threshold, fleet/load) are not "rider behaviour we could not calibrate" and repeat slides 12 to 14. "Where" column is navigation, not content. **Fix:** three rows (patience, Lyft arrival, acceptance), columns "Base guess", "We tried", "Why it matters". Or merge into slide 16.

**S16. Figure E (sensitivity small multiples).** Three panels, four rules, 95% bands. Colour follows slide 8 (good). The y-axis label "Fewer riders not reached in 20 min vs vans only (pp)" is a double negative and differs from slide 17's "More riders reached within 20 min than vans only" for the same quantity. Navy and light-blue bands overlap into a muddy block; ticks and "median" labels about 8 pt; the zero reference label "no better than vans only" sits only in panel 2. Header, subtitle and chart title triple-state the message, and the subtitle has "(M8)". **Fix:** y label "More riders reached than vans only (points)"; drop the bands for the grey rules or lighten all bands; enlarge ticks to 14 pt; delete the in-chart title and the subtitle line; label the zero line in every panel.

**S17. Figure J (dumbbell: base, impatient, all three).** Clear form; red diamond for the stress case pops. Problems: header and chart title are identical; blue circle and grey square reuse rule colours for scenarios; CI shown only for the diamond with a 9 pt key; the impatient-only square for After 15 min is hidden under the diamond. **Fix:** delete in-chart title; base = hollow black circle, impatient = grey-outlined square, all three = red diamond; nudge overlapping markers; banner should state this slide's own finding: "With all three bad, about two thirds of transferred riders give up before the Lyft arrives."

**S18. Figure H (threshold sweep).** Readable; colours consistent with E. Labels alternate above and below points so "5 min" (navy) and "15 min" (light blue) can be misattributed; x extends past 16 without a tick; the side text repeats the banner. "29 evenings" differs from 30 elsewhere without being flagged in speech. **Fix:** colour each point label like its series; put labels on the same side per series; share axes with D and G; delete the side paragraph.

**S19. Limits cards.** Six cards, readable. **Keep.**

**S20. Takeaways.** Numbered, readable. **Fix:** open with the one-sentence answer to the main question; reword takeaway 1 to answer "when" ("in every condition tested, more the busier each van"); make sure "worth about 11 bookings" matches a fixed slide 14.

**S21. Thank you.** **Keep.**

#### Backup slides

**B-divider (22).** Index of backups. **Keep.**

**B1 code table.** Good and necessary. **Keep.**

**B2 waiting-penalty curve.** Readable; "slope" row and slope numbers are about 8 pt; "points per passenger" undefined. **Keep**, enlarge the slope labels.

**B3, B4 test chain tables.** Dense (about 8 to 9 pt) but this is backup reference. **Keep.** Fix date mismatch: slide 9 says M9 J, S on 26 Nov and M8 on 25 Nov; B4 says 27 Nov and 25 to 26 Nov.

**B5 every-condition table.** Clear, negative = better. **Keep**, apply deck sign rule.

**B6 Figure B (night-by-night scatter).** Strong chart: diagonal, shaded "optimizer better" region, 27 navy below the line. Uses "MILP"; ticks about 8 pt; the "Same result" callout sits far from the line. **Keep**, rename to "optimizer", enlarge ticks.

**B7 secondary measures and five full evenings.** Two small tables, readable. **Keep.**

**B8 shortcut pass-mark table.** Clear and the best "honesty" slide in the deck. **Keep.** Consider promoting its message into slide 12's speech.

**B9 two shortcut tests.** Uses "full C", "Gate fail", "non-inferior". **Keep**, replace codes.

**B10 Lyft rules, 5 vans.** Clear. Sign negative = better, conflicts with B12. **Fix sign.**

**B11 Lyft rules, 6 vans.** "98.3% interval" unexplained; dominance paragraph is internal process. **Keep**, add "(adjusted for 3 tests)" or whatever the reason is.

**B12 sensitivity table.** Positive = better; matches slides 16 and 17. **Keep.**

**B13 greedy table.** Seven columns, two sign conventions inside one table ("vs greedy alone" negative = better; "greedy + rule minus optimizer alone" negative = better but reads as a cost), "Gain per booking" undefined. **Fix:** apply deck sign rule, define "gain per booking", split 5 and 6 vans visually.

**B14 two tables.** Left table mixes "Effect vs no Lyft" (negative = better) and "Shift from base" (positive = worse); slide 17 plots the same effect positive = better. **Fix sign**, and split into two slides if space allows.

**B15 compute table.** Readable for backup. **Keep.**

**B16 six cards.** **Keep.**

**B17 self-check table plus cards.** Coral used for "hypothesis" here but for "headline number" on slide 12 and "limits" on slide 19. **Keep**, use italics rather than coral for hypotheses.

**B18 stopping rule cards.** **Keep.**

**B19 approval table.** **Keep.**

### B2. Verdict table

| Slide | Item | Verdict | Main fix |
|---|---|---|---|
| 2 | Three stat cards | Keep | none |
| 3 | Two dials | Fix | needle points at "greedy"; point it at "optimizer" |
| 4 | Requests per hour bars | Fix | drop ρ legend and dashed lines; plain value bars |
| 5 | Party size, patience, Lyft delay | Fix | drop party size; label both dashed lines; "min" |
| 6 | Route example and score bars | Fix or move to backup | does not show revisiting; redraw greedy vs re-plan |
| 7 | MILP equations | Keep | add one plain-words line |
| 8 | Transfer timeline and rule boxes | Fix | remove τ, ℓ, λ, xfer_hold; Never not grey |
| 9 | Test chain table | Move to backup | replace with 5-question roadmap |
| 10 | Freeze Gantt | Move to backup | keep cards, add metric definition and tag legend |
| 11 | Fig A by condition | Fix | MILP to optimizer, pp to points, flip sign, bigger ticks |
| 12 | Fig C compute vs riders | Fix | enlarge to 2/3 slide, 12 pt+ callouts, show 15.2 miss, sign |
| 13 | Fig D rules vs bookings | Fix | colour by rule type, label frontier, retag, shared axes |
| 14 | Fig G greedy vs optimizer | Fix (urgent) | lines imply crossing at ~6.6, not 11; drop lines |
| 15 | Assumption table | Fix | 3 rows only, drop "Where"; or merge into 16 |
| 16 | Fig E sensitivity | Fix | de-double-negative axis, lighter bands, bigger ticks, one title |
| 17 | Fig J all three bad | Fix | remove duplicate title, recolour scenarios, own banner |
| 18 | Fig H thresholds | Fix (minor) | series-coloured labels, shared axes, drop side text |
| 19 | Limits cards | Keep | none |
| 20 | Takeaways | Fix (minor) | lead with one-sentence answer |
| B1 | Code table | Keep | none |
| B2 | Waiting penalty curve | Keep | enlarge slope labels |
| B3, B4 | Test chain tables | Keep | fix M8/M9 dates vs slide 9 |
| B5 | Condition table | Keep | sign rule |
| B6 | Fig B scatter | Keep | MILP to optimizer, bigger ticks |
| B7 | Secondary tables | Keep | none |
| B8 | Pass-mark table | Keep | none |
| B9 | Shortcut table | Keep | remove "full C" |
| B10 | Rules 5 vans table | Fix | sign conflicts with B12 |
| B11 | Rules 6 vans table | Keep | explain 98.3% |
| B12 | Sensitivity table | Keep | none |
| B13 | Greedy table | Fix | one sign rule, define gain per booking |
| B14 | Joint and threshold tables | Fix | sign conflicts with slide 17 |
| B15 | Compute table | Keep | none |
| B16 | Pain cards | Keep | none |
| B17 | Self-check table | Keep | coral meaning |
| B18 | Stopping rule cards | Keep | none |
| B19 | Approval table | Keep | none |
| new B | Freeze Gantt (from slide 10) | Backup | as is |

---

## Part C. The eight most important fixes

1. **Slide 14 chart contradicts its own headline.** The greedy line crosses the optimizer line at about 6.6 Lyft bookings, but the title and takeaway 1 say 11. Remove the interpolating lines between discrete rules.
2. **One sign convention for the whole deck.** Same comparison is -12 on slide 11 and +12.5 on slide 12; 8.2 in B12 is -8.2 in B10; slide 17's +1.0 is B14's -1.0. Positive = better for every difference; "lower is better" arrows on every level axis.
3. **Define the outcome on a core slide before slide 11.** "Not reached within 20 minutes, lower is better, differences in points." Put it on the "How we judge" slide with the tag legend.
4. **Slide 9 to backup; replace with a questions-only roadmap.** It spoils every result in a code-filled table and is the first big attention drop.
5. **Slide 3's locked dial points at "greedy".** The first diagram of the method tells the audience the wrong thing.
6. **Slide 13 colour and tag.** Colour by rule type (grey/blue, as slide 8 promised), label the frontier, and stop calling the slide CONFIRMATORY when its per-rule effects are not tests.
7. **Slide 12 chart is unreadable at projection size** and hides the 15.2-vs-15 miss; enlarge to two-thirds of the slide, 12 pt+ callouts, fix the title ("too slow or cost riders").
8. **Kill codes and duplicate titles on core slides.** MILP, pp, C, G, M7/M8/M9, xfer_hold, τ/ℓ/λ, R1u out; delete in-image titles on slides 16 and 17 and give slide 17 its own banner.
