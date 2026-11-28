# Critic review: core slides 1 to 11 (deck draft v0.3 preview)

Reviewer stance: first-time audience member, zero prior context. I judged only the slide images (rendered from `BlueJay_Final_draft_v0.3_preview.pdf`) and the spoken text in `speaking_script.md` for the opening and slides 1 to 11. Nothing else was read.

## Cross-cutting problems (apply to many slides)

- **Source footers are internal file paths and decision codes.** Every slide carries lines like "decision_log.md D-26, D-60", "research_notes/m4_l6_build_2026-11-10.md", "docs/evidence/briefs/". To an audience these are noise, and they advertise codes the script promises never to say. Replace with plain sources ("Source: Hopkins TransLoc dashboards, April 2026") or one line "Sources and numbers: backup slides", or remove.
- **The outcome measure is never defined before the first result.** Slide 11 suddenly measures "Requests not reached within 20 min". Slides 1 to 10 never tell me what "better" means. I also do not know whether a rider handed to Lyft counts as "reached".
- **What Night Ride is, and what it does today, is never said.** I never learn that it is an on-demand van service, who it serves, how big the area is, or whether there is a current Lyft hand-off rule. Without "today's rule", I cannot judge whether any of the five rules is an improvement over the status quo.
- **Codes leak onto slides.** (C), (G), MILP, HiGHS, xfer_hold, M5b, M5c, M5d, M7, M8, M9 G, M9 J, S, SHA-256, pp, rho_h. The script's own rule says never read a code on a core slide; the slides show them anyway, and the audience reads slides.
- **"Optimizer" vs "MILP" vs "re-planning" vs "C".** Four names for one thing across slides 3, 6, 7, 9, 11. Pick "the optimizer" and use only that on slides and chart axes.
- **Over 8 minutes before the first result.** Slides 1 to 10 run roughly 8:45 by the script's own timings. Slides 9 and 10 (process) cost about 1:50 of that.

---

## Slide 1: Title

1. **5 seconds:** A team asks when a campus shuttle should send a waiting rider to Lyft, and whether an optimizer beats a simple dispatcher. Wants me to know the two questions.
2. **Slide/script fit:** Good overall. Script says "Hopkins' Night Ride"; slide says only "Night Ride" and shows a van labelled "Blue Jay Shuttle". Mismatch of names: is it Night Ride or Blue Jay Shuttle? Neither the slide nor the script says what Night Ride is (free on-demand evening van service for students?).
3. **Jargon:** Night Ride, Lyft hand-off (concept), "simple dispatcher", EN.553.402/602, "draft v0.3".
4. **Charts:** None. Illustration is fine.
5. **Transition:** N/A (opening).
6. **Fixes:**
   1. Add one line under the subtitle: "Night Ride: Johns Hopkins' on-demand evening van service (Homewood campus)." Or have the script say it in one sentence.
   2. Remove "draft v0.3" before the talk.
   3. Make the van illustration and the service name agree (or say "Night Ride vans" in the script so the "Blue Jay Shuttle" decal is not confusing).

**Clarity 4/5. Fit 4/5.**

---

## Slide 2: Night riders wait, and many end up in Lyft

1. **5 seconds:** Riders wait long, half of requests are cancelled, a quarter go by Lyft, and Lyft costs money. Wants me to accept that the Lyft hand-off is a real cost decision.
2. **Slide/script fit:** Matches nearly word for word. But neither explains the three numbers' relationship. "47% ended marked Canceled": cancelled by whom? Does that include riders moved to Lyft? If 47% cancelled and 25% Lyft, are only about 28% served by vans? I would sit there doing that arithmetic and not hear the next sentence. Neither the slide nor the script says how the Lyft hand-off happens today (dispatcher judgment? fixed rule?).
3. **Jargon:** TransLoc, "Homewood", "marked Canceled" (why the quotes?), "1 in 10 riders who were picked up" (a disguised 90th percentile).
4. **Charts:** Three number cards, readable at distance. The three "OBSERVED" pills are redundant (the subtitle already says the data source) and look like buttons. Footer "mean daily 90th percentile 18.2 min" is unreadable at projection size and is the only place the real statistic is defined.
5. **Transition:** From title, natural.
6. **Fixes:**
   1. Add a one-line clarifier under 47%: "includes riders who gave up waiting; [does/does not] include Lyft hand-offs". Or have the speaker say it. This is the first question a skeptic asks.
   2. Add, in the script or banner, how hand-offs are decided today ("today a dispatcher decides case by case" or whatever is true). Without a status quo, the rest of the talk has no baseline.
   3. Remove the three "OBSERVED" pills; the header already says "April 2026 ... dashboards".
   4. Rewrite card 1 as "1 in 10 picked-up riders waited 18+ min" (shorter, same meaning).

**Clarity 4/5. Fit 4/5.**

---

## Slide 3: Two questions, two dials

1. **5 seconds:** Two questions; one dial locked, one turned. Wants me to understand the experimental design: fix the dispatcher, vary the Lyft rule.
2. **Slide/script fit:** Mostly fits. Mismatches:
   - The right panel lists five Lyft rules with 4 and 5 in bold. The script never mentions the list or why two are bold. I am left guessing ("are 4 and 5 the winners?"). The same list is explained properly on slide 8, so here it is premature.
   - Script: "Near the end we unlock the first dial once". Slide: "Unlocked once, on purpose (slide 14)". Fine, but "slide 14" is a reference to a slide the audience has not seen.
3. **Jargon:** greedy, optimizer, "re-plans every van", dispatcher, "predicted wait", "Lyft sooner by 2 min" (all undefined here).
4. **Charts:** The left dial is ambiguous. Its needle points straight up at nothing; "greedy" is in tiny grey text at the top-left corner outside the dial; "optimizer" is written below the hub. I cannot tell at a glance which setting the dial is on. The right dial's needle points at position 4, which implies "we chose rule 4" before any result. The numbered circles 1 to 5 around the dial are small.
5. **Transition:** Script line "That gives us two questions, and two dials" works.
6. **Fixes:**
   1. Left dial: put two clear tick labels ("greedy" and "optimizer") at equal size, needle pointing at "optimizer", lock on it.
   2. Right dial: remove the needle or make it obviously moving (a curved arrow sweeping 1 to 5). Drop the bold on rules 4 and 5, or replace the list with "5 rules (slide 8)".
   3. Replace "Unlocked once, on purpose (slide 14)" with "Unlocked once at the end, as a check."
   4. Add the outcome measure here, in the "Our question" box: "help riders = fewer requests left waiting over 20 min". This is the right place to define success.

**Clarity 3/5. Fit 3/5.**

---

## Slide 4: We built evenings from April's totals

1. **5 seconds:** A bar chart of requests per hour (64, 50, 54) with a confusing legend. I would guess "this is one evening's demand". Wants me to understand that test evenings are synthetic but consistent with April.
2. **Slide/script fit:** Poor. The script never mentions the chart. It says "168 requests", "five vans", "219 busy", "thirty evenings, froze them". The chart shows rounding of an hourly rate ("exact 5 rho_h", "floor of 5 rho_h", "leftover unit", "+1") that the speaker never explains. Nothing on the chart shows "30 evenings" or "busy version". The chart's subtitle "(5 vans)" implies request counts depend on van count, which is never explained.
3. **Jargon:** rho_h (Greek, undefined), "floor of", "leftover unit", "exact 5 rho_h", "DERIVED" pill, "built evening", "busy version".
4. **Charts:** Axes readable. The legend is the problem: three items, all about integer rounding, which nobody in the room needs. The dashed lines at 64.25, 50.50, 53.55 and the "+1" are visual clutter. Biggest misread: I would think every evening has exactly 64/50/54 requests and wonder what differs between the 30 evenings (times? pickup locations? party sizes?). Nothing tells me.
5. **Transition:** "First, where do our evenings come from?" Fine.
6. **Fixes:**
   1. Remove the rho legend, dashed lines, decimals and "+1". Keep plain bars labelled 64, 50, 54, y-axis "requests in the hour", caption "Same hourly counts in every evening; request times, places and party sizes are random."
   2. Add a small "x30" stack or three faint overlaid evening icons to show "30 evenings", and a second, lighter bar set or note "busy: 219 requests (+30%)" so the busy version is visible.
   3. Have the script say one sentence on what is random across evenings and what is fixed. That is the actual question a listener has.
   4. Drop the "DERIVED" pill.

**Clarity 2/5. Fit 2/5.**

---

## Slide 5: Some rider behaviour we had to assume

1. **5 seconds:** Three small charts of assumptions; patience median 18 minutes; these are guesses. Wants me to know which inputs are guesses and that the claims are comparisons.
2. **Slide/script fit:** Partial. The script covers patience (median 18) and Lyft delay (median 8). The **party-size panel is never mentioned** in the script. Is party size observed or assumed? The orange "ASSUMED" note only names patience and Lyft delay, so party size is unexplained. The Lyft delay chart has two dashed lines (at 8 and at 15) with no labels; the script says "eight minutes" so I can guess one, but the 15 line is unexplained. The script does not say what happens when patience runs out (the rider cancels?). That is the link to the 47% on slide 2 and it is missing.
3. **Jargon:** "placeholder" (in "Patience (placeholder)"), XL (Lyft XL?), "booking", "share still willing to wait", "levels" in "comparisons are the claim, not the levels".
4. **Charts:** Three panels with different y-axis meanings; the Lyft panel has no y-axis label or ticks. The "XL" label at party size 5 is unexplained. Fonts on axes are small at projection distance. "Results that depend on these guesses are labelled" promises labels I have not yet seen.
5. **Transition:** "Some things April cannot tell us at all." Good.
6. **Fixes:**
   1. Label the Lyft-delay dashed lines ("median 8" and whatever 15 is, or delete the 15 line).
   2. Either drop the party-size panel or mark it "from April data" vs the two "assumed" panels with visible tags above each panel.
   3. Script: add "When patience runs out, the rider cancels. That is how our model produces cancellations like the 47% on slide 2."
   4. Rename "Patience (placeholder)" to "Patience (our guess)". Explain or remove "XL".
   5. Banner: "We compare policies against each other; exact wait levels depend on these guesses." (plainer than "the comparisons are the claim, not the levels").

**Clarity 3/5. Fit 3/5.**

---

## Slide 6: Two ways to dispatch the vans

1. **5 seconds:** Optimizer re-plans, greedy does not; the left side is an unexplained route example with a bar chart. Wants me to understand that the only difference is revisiting earlier choices.
2. **Slide/script fit:** Poor on the left half. The script never mentions Route A vs Route B, r1 and r2, the scores 66.5 and 81, or "points". The example illustrates **how a route is scored**, not **how the optimizer differs from greedy**, which is what the title and banner are about. The script's key idea (greedy places a request once and never moves it; the optimizer revisits) is not drawn anywhere. Also, "Same simulator, same costs, same evenings" is said and shown; fine.
3. **Jargon:** (C), (G), MILP (first appearance, never expanded), "candidate routes", "open work", r1, r2, "dwell omitted", "route score (points)", "pick/drop".
4. **Charts:** The timeline is readable but tiny (pick/drop labels about 8 pt at projection). The stacked bar's legend (waiting, riding, driving) uses dark green vs light green vs grey; driving is a sliver and invisible. Unit "points" undefined. "Lower wins" is only in a small grey caption. I would misread A vs B as "optimizer vs greedy".
5. **Transition:** From assumptions to dispatchers; the handoff line "[P2] will show the two ways we dispatch the vans" makes it clear.
6. **Fixes:**
   1. Replace the left example with a two-step story that shows revisiting: "8:00 request r1 placed in van 1. 8:02 r2 arrives. Greedy: r2 goes to the end, r1 stays. Optimizer: swaps order, both wait less." Then the picture matches the banner.
   2. If the route-scoring example stays, move it to slide 7 where the cost c_vk is defined, and have the speaker say "Route A scores 66.5, Route B 81, so A wins".
   3. Remove "(C)", "(G)" and "(a MILP)" from the boxes, or expand MILP once: "mixed-integer linear program".
   4. Put "Lower score wins" in the chart's axis label, not the caption.

**Clarity 2/5. Fit 2/5.**

---

## Slide 7: The optimizer's core: one route per van

1. **5 seconds:** A small integer program: choose one route per van, or let a request wait at a price. Wants me to see the math core and know it is "exact over candidates".
2. **Slide/script fit:** Mostly fits. Mismatches:
   - Script: "each minute of waiting counts more the longer someone has waited." Slide only says "waiting penalty". The rising penalty is the interesting modelling choice and it is not shown.
   - Script: "a candidate adds up to three new pickups ... including drop-offs of riders already on board." Slide says "up to 3 new pickups, in the best stop order"; the on-board drop-offs are missing.
   - Script names HiGHS without saying what it is.
   - pi_r ("price") is never quantified or explained: how big is it compared to a route cost? Does it grow with waiting?
3. **Jargon:** MILP (still unexpanded), HiGHS, c_vk, y_vk, u_r, pi_r, the "k contains r" summation notation, "exact over its candidates", "each event", "ride already over its limit" (which limit?), "0.1 per km" (units of what?).
4. **Charts:** The formula box is legible. Missing "for every van v" and "for every waiting request r" on the constraints, which a math audience will notice. Mixed units in c_vk (minutes, km, "penalty") with no unit stated. The definitions below the box are in small text.
5. **Transition:** "Here is the optimizer's core in one line of math." Fine, though it is three lines.
6. **Fixes:**
   1. Add "for each van v" and "for each waiting request r" to the two constraints.
   2. Show the growing wait penalty: a tiny inline sparkline or the words "waiting penalty (grows with time already waited)".
   3. Replace "Solved by HiGHS" with "Solved by an open-source MILP solver (HiGHS)" and expand MILP once on this slide: "mixed-integer linear program".
   4. One clause on pi_r: "price of waiting, set so that leaving someone unassigned is costly".
   5. State the number of candidates per van ("about N candidates per van") so "exact over candidates" has a scale. Say whether "keep current route" is always a candidate.

**Clarity 3/5. Fit 3/5.**

---

## Slide 8: Five ways to hand a rider to Lyft

1. **5 seconds:** Timeline of a transferred rider plus five rule boxes, grey vs blue. Wants me to know the five rules and that a transfer does not end the wait.
2. **Slide/script fit:** Good on the rules. Gaps: the timeline segments "lag l (xfer_hold)" and "board 30 s" are never spoken; how long is the lag? The script does not say what happens if patience runs out during the Lyft delay (does the rider cancel anyway?). That matters because it is the whole point of "the Lyft still has to arrive".
3. **Jargon:** t_r, tau, tau + l, lambda_r, "xfer_hold" (a code variable name on a slide), "lag", "booking", "patience clock", "van's planned pickup", "expected Lyft".
4. **Charts:** Timeline is mostly readable. The Greek symbols add nothing for this audience. Colored segment boxes are pale and will wash out on a projector. The purple patience arrow is the most useful element and is understated. The rule boxes are clear; grey/blue split is explained in a caption that is easy to miss.
5. **Transition:** "Now the second dial: the Lyft rule." Good, ties back to slide 3.
6. **Fixes:**
   1. Delete all Greek symbols and "(xfer_hold)". Replace "lag l" with "booking lag (N min)" with the actual number.
   2. Script: add "If patience runs out before the Lyft arrives, the rider still cancels."
   3. Move "Grey: act on time already waited. Blue: act on the predicted wait." into two small headers above the box groups ("Look back" / "Look ahead"), matching the script's words.
   4. Strengthen segment colours for projection.

**Clarity 3/5. Fit 4/5.**

---

## Slide 9: Our tests, in order: each answer set up the next

1. **5 seconds:** A 6-row, 6-column text table of test codes. I cannot absorb it. Wants me to see the chain of tests and their type.
2. **Slide/script fit:** The script narrates the logic well, but the slide is a reference table, not a visual. Mismatches and problems:
   - Codes M5b, M5c/M5d, M7, M8, M9 G, M9 J, S fill the first column; the script never says them, so the audience reads codes with no meaning. Why is there no M6? Why does numbering start at 5? It looks like missing tests.
   - The "Showed" column gives away results (Act on the predicted wait; Lyft gain nearly vanishes; Threshold is a cost dial) before the results section, without numbers or evidence. Spoilers without support undermine the later slides.
   - "Neither fast enough. Claims limited to normal nights" vs slide 11, which shows a busy-night result. Contradiction a listener will notice.
   - "Predicted-wait rules ahead in all 7 settings": which 7? Never said.
   - Banner "Detail for each test: backups B3 and B4" is meaningless to the audience.
3. **Jargon:** M5b, M5c, M5d, M7, M8, M9 G, M9 J, S, "frozen", confirmatory, sensitivity, exploratory, "pass marks", "drop-off order fixed (always, or with 6+ parties)", "shortcut", "first hour", "Holds, more strongly", "cost dial", "settings".
4. **Charts:** Table text is about 14 pt equivalent at full size; at projection, 36 cells of text is unreadable in the 65 s allotted. The "Kind" column colour coding (blue, yellow, purple) is the only scannable element. Dates column adds nothing.
5. **Transition:** From slide 8 ("Here is how all our tests fit together") it is abrupt: I just learned the rules and now get a meta-table instead of results.
6. **Fixes:**
   1. Replace the table with a 4-box horizontal flow: "1 Does the optimizer beat greedy?" then "2 Is it fast enough on busy nights?" then "3 Which Lyft rule helps most?" then "4 Does that survive when we change our guesses?" Questions only, no answers. Reuse the boxes as a progress tracker on result slides.
   2. Remove every M-code and date. If codes must exist, keep them in backups only.
   3. Remove the "Showed" column (or the whole table) from the core deck; put the full table in a backup or as the closing summary before takeaways, where the answers have been earned.
   4. Define confirmatory/sensitivity/exploratory in one line if kept: "planned test / what-if on our guesses / extra look".
   5. Resolve the "normal nights only" vs busy-night result contradiction in the wording on both slides.

**Clarity 2/5. Fit 3/5.**

---

## Slide 10: How we kept the comparison honest

1. **5 seconds:** Three method cards and a Gantt-style timeline of test codes over November. Wants me to trust that criteria were fixed before results.
2. **Slide/script fit:** Partial. The script explains diamond, bar and dot, but:
   - The **pink "paused (failed check)" bar on M5b** is the largest coloured element on the chart and the script never mentions it. A critical listener immediately asks "what failed, and did you change anything after?". Unaddressed, it undercuts the slide's own claim.
   - "10,000 resamples of whole evenings" is on the slide; the script says "paired intervals over whole evenings". Neither says "bootstrap" in plain words or what the interval is for.
   - "+-2 points = margin for 'no worse'": points of what measure? Still undefined (see cross-cutting).
   - The note "SHA-256 ... runner would not start without them (all 300 M5b runs carry it)" is in tiny type and not spoken.
3. **Jargon:** pass marks, criteria frozen, paired intervals, resamples, random draws, "no worse" margin, SHA-256, fingerprint, M5b, M5c, M5d, M7, M8, M9, "failed check".
4. **Charts:** Timeline is readable as a shape (freeze, then run, then analysis), but row labels are codes. M5d's analysis dot sits days after its runs, M5b's run was paused; both invite questions. Day columns 11 to 27 are fine. The caption below is too small to read.
5. **Transition:** "And each one was frozen before it ran." Logical after slide 9, but two process slides in a row stall the talk.
6. **Fixes:**
   1. Either explain the pink bar in one spoken sentence ("one run paused when a sanity check failed; we fixed the bug, not the criteria") or remove it from the core slide.
   2. Replace row codes with the plain question names from slide 9's fix (e.g., "Optimizer vs greedy", "Speed shortcuts", "Lyft rules", "Guesses changed").
   3. Consider cutting the timeline to backup and merging the three cards into slide 9 as a footer strip; that saves about 45 s for results.
   4. Card 3: "Paired intervals" to "Same-evening comparisons, with 95% ranges from resampling evenings. Within +-2 points counts as no worse."
   5. Drop "SHA-256" from the core slide; "every run file records which frozen plan it used" is enough.

**Clarity 2/5. Fit 3/5.**

---

## Slide 11: Foundation: does the optimizer beat greedy?

1. **5 seconds:** Three dots left of zero; the optimizer is better, more so when vans are busier. Wants me to accept that the optimizer beats greedy in every tested condition.
2. **Slide/script fit:** Reasonable, with gaps:
   - The metric "Requests not reached within 20 min" appears here for the first time. The script says "left fewer people waiting more than twenty minutes", which is a different phrasing ("not reached" vs "waiting more than"). Does a cancellation count as not reached? Unclear.
   - No baseline: "6 points" out of what? If greedy leaves 30% unreached and the optimizer 24%, that is a big deal; if 8% vs 2%, also big but different. Neither slide nor script gives the level.
   - The grey "Agreed margin (+-2 pp)" band is never mentioned in the script for this slide. I do not know why a "no worse" margin matters for a "better" test.
   - "27 of 30 nights" is in the banner and script but not visualised.
   - "First hour, no Lyft" is said but not on the chart; it sits only in the tiny footer. This is a big restriction (the real question involves Lyft over a full evening) and it is nearly invisible.
   - "The bigger busy-night lead is descriptive" uses a word ("descriptive") the audience never had defined.
3. **Jargon:** pp, MILP (on the axis, while the title says optimizer), confirmatory, descriptive, "agreed margin", "requests not reached", "MILP minus greedy".
4. **Charts:** Forest plot is clean. Problems: (a) negative = better is counterintuitive; the arrow helps but "MILP better" is small. (b) Interval level not stated (95%?). (c) The axis label sits far below the plot in small type. (d) Condition labels look like clickable buttons; the highlighted dark one reads as "selected", not "pre-registered test". I would misread "-12 pp" as the main claim because it is the biggest number.
5. **Transition:** Handoff "[P3] will show what came out, starting with the foundation" is clear. But slide 9 already told me the answer, so the reveal is flat.
6. **Fixes:**
   1. Flip the metric to "requests reached within 20 min: optimizer minus greedy", so right = better and numbers are positive (+6 pp reads as a gain). If not flipped, enlarge "optimizer better" arrow text.
   2. Replace "MILP" with "optimizer" on axis and arrow labels.
   3. Add greedy's baseline level next to each row (e.g., "greedy: 22% not reached") so the gap has scale.
   4. Add a visible condition tag above the chart: "First hour only, no Lyft, 30 evenings per row".
   5. State "95% intervals" in the axis label. Remove or explain the +-2 margin band.
   6. Banner: replace "descriptive" with "Only the 5-van normal-night result was the planned test; the others are extra looks."

**Clarity 3/5. Fit 3/5.**

---

## The story of slides 1 to 11

**What works:** Slides 1 to 3 set up a clear decision (when to hand a rider to Lyft) and a clean design idea (lock the dispatcher, turn the Lyft rule). Slides 6 to 8 describe the two dispatchers and five rules in plain language in the script.

**Where I got lost:**
- **Slide 4:** the chart is about integer rounding, not about how evenings are built. I left not knowing what differs between the 30 evenings.
- **Slide 6:** the route example does not show the greedy vs optimizer difference the slide is about.
- **Slides 9 and 10:** two process slides full of codes (M5b to M9) back to back, after which I have spent about 8:45 and seen no result. Slide 9 also gives away the answers without evidence.
- **Slide 11:** the success measure appears for the first time, with no baseline level.

**Questions that went unanswered by slide 11:**
1. What is Night Ride, who uses it, and how are riders handed to Lyft today? (No status quo, so no baseline policy.)
2. What does "help riders" mean in numbers? Which measure decides which rule wins?
3. Does "47% canceled" include Lyft hand-offs? Does my model reproduce that?
4. What is random across the 30 evenings?
5. What does a Lyft trip cost, and how will you weigh riders helped against Lyft trips? (The question on slide 3 promises "how many Lyft trips do they cost".)
6. Why first hour only and no Lyft in the foundation test, and does it carry to full evenings with Lyft?
7. What failed on 12 to 15 November (pink bar)?

**Cut or merge candidates:**
- Slide 3's five-rule list duplicates slide 8: keep the dial, drop the list.
- Merge slides 9 and 10 into one "How we tested" slide: a 4-step question flow plus a one-line honesty strip (same evenings; criteria fixed first; paired intervals). Move the table and the timeline to backups. Saves about 1 minute.
- Slide 6's route-scoring example moves to slide 7 (where costs are defined) or is cut.
- Slide 4's chart replaced by a simpler visual.

## Top 5 fixes overall

1. **Define the outcome measure and the status quo early (slide 2 or 3).** Say what Night Ride is, how Lyft hand-offs are decided today, and that "help riders" means "fewer requests not reached within 20 minutes" (and whether Lyft pickups count as reached). Slide 11 currently introduces the metric cold.
2. **Rebuild slide 9 as a questions-only 4-step flow and merge slide 10 into it.** Remove all M-codes and dates from core slides, remove the "Showed" column (spoilers), move the table and timeline to backups, and resolve the "normal nights only" vs busy-night contradiction. If the timeline stays, explain the pink "failed check" bar aloud.
3. **Make slide 6 show what it claims.** Replace the route-scoring example with a two-step "new request arrives: greedy appends, optimizer reorders" picture. Remove (C), (G), and the unexpanded "MILP".
4. **Strip notation and internal identifiers from audience-facing visuals.** Slide 4 rho_h legend and rounding marks; slide 8 Greek symbols and "xfer_hold"; slide 10 SHA-256; slide 11 "MILP" and "pp" on axes; every slide's file-path source footer. Use one name, "the optimizer", throughout.
5. **Give slide 11 scale and context.** Add greedy's baseline level per row, state "first hour, no Lyft, 30 evenings" on the chart, label the interval level, and consider flipping the measure so right = better. Same pattern will be needed on every later result slide.

## Scores

| Slide | Title | Clarity | Slide/script fit |
|---|---|---|---|
| 1 | Title | 4 | 4 |
| 2 | Night riders wait, and many end up in Lyft | 4 | 4 |
| 3 | Two questions, two dials | 3 | 3 |
| 4 | We built evenings from April's totals | 2 | 2 |
| 5 | Some rider behaviour we had to assume | 3 | 3 |
| 6 | Two ways to dispatch the vans | 2 | 2 |
| 7 | The optimizer's core: one route per van | 3 | 3 |
| 8 | Five ways to hand a rider to Lyft | 3 | 4 |
| 9 | Our tests, in order | 2 | 3 |
| 10 | How we kept the comparison honest | 2 | 3 |
| 11 | Foundation: does the optimizer beat greedy? | 3 | 3 |
