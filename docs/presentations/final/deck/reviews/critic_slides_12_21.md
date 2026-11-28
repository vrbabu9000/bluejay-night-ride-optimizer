# Critic review: slides 12 to 21 (draft v0.3 preview)

Reviewer stance: first-time audience member, zero context. Slides 1 to 11 skimmed as images only (about 10 s each); slides 12 to 21 read closely against `speaking_script.md`. Nothing else in the repo was read. Rendered at 80 dpi, so "small text" judgements assume a projected 16:9 screen in a classroom.

## What I took away from slides 1 to 11 (the skim)

- Night Ride riders wait long; many requests are cancelled; about 1 in 4 ride in Lyft.
- Two dials: van dispatcher (optimizer vs greedy, locked) and the Lyft rule (turned).
- Synthetic evenings built from April totals; patience and Lyft delay are guesses.
- Five Lyft rules; grey look back, blue look ahead.
- Slide 11: optimizer beats greedy. Chart reads "MILP minus greedy", **negative = optimizer better**. Remember that sign; it matters below.
- Words I picked up but could not define from images alone: MILP, HiGHS, pp, M5b/M7/M8/M9, confirmatory/sensitivity/exploratory, "pass mark", "paired intervals".

---

## Slide 12: Exactness has a price: computing time

**5 seconds.** "Being exact is slow; there is a big red 23.3 hours." I did not get from the chart alone what the shortcuts were or why 15 minutes is the line.
**Wants me to understand.** Exact re-planning is too slow on busy nights; two shortcuts failed their frozen pass marks; so claims are limited to normal nights.

**Slide vs script.**
- Said, not shown: "about eight and a half minutes of computing per evening" on normal nights. This is the "it fits" half of the story and it is invisible.
- Said, not shown: the reason (six riders, fifteen waiting, drop-off orders explode). Fine as speech, but there is no visual hook.
- Shown, never explained: the "15-min budget" dashed line. Script says "speed bar" / "pass mark", slide says "budget"; neither says 15 minutes of computing per what, or why 15.
- Shown, never explained: "61 min per hour" on the MILP label. Tile says "median about 1 hour" and "23.3 hours on the worst night". Three different time numbers (8.5 min/evening spoken, 61 min/hour on chart, 23.3 h worst night on tile) in three different units. I cannot reconcile them in real time.
- Script: "Fixing the drop-off order was about fast enough but cost riders." Chart: 15 min, +2.1 pp, sitting exactly on the budget line. "About fast enough" plus "+2.1 vs a 2-point margin" is a fail by 0.1 point. A skeptic will ask if the result is that thin; say it plainly or show the interval.
- Script names "six or more parties"; chart says "Fixed with 6+ parties". OK. Context note says Figure C says "when van is full"; this render says "6+ parties", so that context note is stale.

**Jargon.** MILP (on the chart, twice), "exact", pp, "log scale", "first hour", "CONFIRMATORY", "speed-up tests", "pass marks", "busy-night hour", "parties" (vs riders vs requests).

**Chart.**
- Duplicated title: slide title "Exactness has a price: computing time" and chart title "Exact re-planning costs computing time; the shortcuts cost riders". Two headlines, plus a bottom banner = three headlines on one slide.
- **Sign flip vs slide 11.** Here y = "Extra requests not reached vs MILP", positive = worse, greedy at +12.5. On slide 11 the same comparison was drawn as negative = optimizer better (-12 busy). Same number, opposite sign, two slides apart. I would misread one of them.
- No "better" arrow on either axis. Down is better and left is faster; the good corner is bottom-left, and nothing on the slide says so.
- Axis label and annotation text are about 7 to 8 pt at projection; "within ±2 pp" band label is unreadable.
- Log x-axis ticks "0.6 s, 6 s, 1 min, 10 min, 1 h" are uneven and "0.6 s" looks like an artifact. Greedy label says "< 1 s"; dot sits at ~0.3 s.
- Vertical bars on Fixed drop order and Fixed 6+ are intervals, unlabelled.
- Caption "Busy night, 5 vans, first hour" is grey and small; it is the single most important qualifier (this is a busy-night chart).

**Transition from 11.** "But the optimizer is not free." Works.

**Fixes (ranked).**
1. Flip the y-axis sign to match slide 11 (or vice versa) and add "better ↓" (or "better ↑") at the axis end. One convention for "optimizer vs greedy" across 11 and 12.
2. Delete the chart title; keep one headline. Put the qualifier where the chart title was: "Busy night, 5 vans, first hour of service".
3. Label the dashed line "Pass mark: 15 min of computing per simulated hour" and say in the script why 15 (what it would take to run 30 nights).
4. Replace the 23.3 h tile with one comparison in one unit: "Normal night: ~8.5 min per evening. Busy night: ~1 h per simulated hour, 23 h on the worst night."
5. On the "Fixed drop order" label write "fast enough, but +2.1 pts (margin 2)" so the fail reason is on the slide.

**Scores.** Clarity 2/5. Slide/script fit 3/5.

---

## Slide 13: Main result: which Lyft rules help, and at what cost?

**5 seconds.** "Rules move riders missed down from ~24% toward ~16% as Lyft bookings go up; with 6 vans nothing much happens." This is the strongest slide in the second half.
**Wants me to understand.** Look-ahead rules buy more riders per booking; After 10 is wasteful; with a sixth van rules barely matter.

**Slide vs script.**
- Script: "assumed eighteen minutes of patience, an eight-minute Lyft, and that every rider accepts." Nothing on the slide states these assumptions. And "every rider accepts" is a brand-new assumption: slide 5 listed only patience and Lyft delay.
- Script: "Down is fewer riders missed; right is more Lyft bookings." Slide says neither; y-axis says "Not reached within 20 min".
- Wording drift: slide says "Not reached within 20 min" (requests), banner says "riders missed", script says "riders missed". Requests or riders? Parties of several riders were mentioned on slide 12. Pick one.
- Script: "After ten minutes sits off the line: no more riders than after fifteen, but four times the bookings." Chart: After 10 at ~7.5 bookings, ~22.3%; After 15 at ~2, ~22.4%. Matches, but the hollow marker is never explained (hollow = "off the line"? = "dominated"? = "not pre-specified"?).
- Script: "our one formal test confirms that rules matter less there." Slide sidebar: "One formal test: rules matter less with 6 vans. Per-rule effects: pre-specified estimates." To a lay audience "pre-specified estimates, not tests" is meaningless, and it undercuts the big banner number (24% to 16%) without saying how.
- Footnote "After 10 min with no van assigned made no transfers on these evenings" introduces a sixth rule nobody mentioned (slide 8 said five). Remove or move to backup.

**Jargon.** CONFIRMATORY, formal test, pre-specified estimates, "not reached within 20 min" (why 20 when patience is 18?), "Lyft bookings per 100 requests".

**Chart.**
- No "lower is better" cue. A newcomer reads "up = more" as good.
- The blue connecting line is unexplained. It looks like a fitted trend or a frontier; it is neither said nor labelled.
- 6-van panel: "Never" and "After 15 min" overlap and their labels collide; the hollow After 10 marker sits on top of them.
- Y-axis starts at 10%, which is fine, but both panels repeat the full axis; the right panel's label is missing, which is fine.
- Chart title "Lyft rules matter with 5 vans, barely with 6" is a better headline than the slide title. Again two titles plus banner.
- No intervals at all on the one slide that carries the main result, while slides 16 and 17 show bands. Inconsistent rigour signal.

**Transition from 12.** "With the dispatcher settled and locked, we turn to our main question." Good; it recalls the two dials.

**Fixes (ranked).**
1. Add one held-fixed strip under the title: "Held: optimizer, 5 or 6 vans, patience 18 min, Lyft in 8 min, everyone accepts." Same strip format on 14, 16, 17, 18.
2. Add "↓ better" on the y-axis and rename it "Requests not reached within 20 min (lower is better)". Use the same noun in the banner.
3. Replace the sidebar with "6 vans: our one pre-set test confirms rules matter less." Drop "pre-specified estimates" from the slide.
4. Explain the hollow marker in a legend line ("hollow: costs more, gains nothing") or make it filled grey.
5. Coin the phrase here: banner "Predict, don't wait: the look-ahead rules reach the most riders per booking." Slide 14's title currently uses that phrase before it was ever introduced.
6. Delete the footnote about the no-van-assigned rule.

**Scores.** Clarity 4/5. Slide/script fit 3/5.

---

## Slide 14: Does "predict, don't wait" need the optimizer?

**5 seconds.** "Grey (greedy) line is above the blue (optimizer) line; greedy needs about 11 Lyft bookings to catch up." I got the gist quickly.
**Wants me to understand.** The look-ahead rules help under greedy too; and re-planning is worth about 11 Lyft bookings per 100 requests.

**Slide vs script.**
- Title quotes "predict, don't wait" as if I have heard it. I have not (see slide 13).
- **Number collision.** Script: "the predicted-wait rules reach eleven and a half and almost fourteen more riders in a hundred." The chart's x-positions of those same two greedy dots are about 11.5 and 14 Lyft bookings. So "11.5 and 14" are riders in the script, and the audience sees 11.5 and 14 on the bookings axis. Then the next sentence says "about eleven Lyft bookings". I would be certain the speaker mixed up riders and bookings. Rephrase in points of riders and say "from 30.5% to 19% and 17%".
- **The headline claim overreaches what the chart shows.** The greedy line crosses the dashed "optimizer, no Lyft" line at about 6 to 7 bookings, not 11. The 11 comes from "the cheapest rule we tested", i.e. the first greedy dot that is below the line, and that dot is ~5 points below it. Read honestly, the chart says "between about 6 and 11 bookings; the cheapest tested rule needs 11". The banner and takeaway 1 say "worth about 11". A sharp audience member will point at the crossing.
- Script: "That is not a cost comparison, and greedy is not TransLoc." TransLoc is not defined anywhere I could see (it appears in tiny type on slide 2). Slide 19 then says TransLoc "also re-plans", which makes me ask why greedy was the comparison at all. Raise this once, clearly, or not at all.
- Naming drift: "no Lyft" here, "Never" on slide 13, "vans only" on 16 to 18. Three names for one rule.

**Jargon.** EXPLORATORY, M9 (in the caption), TransLoc (spoken), "re-plans every van", "not a cost comparison".

**Chart.**
- Clean, readable, one panel. Best chart design in the section.
- Legend on the right is good; the right-column note is long, about 9 pt.
- Again no "lower is better".
- Caption "Exploratory test (M9), run after the main results" is small and coded.

**Transition from 13.** "Does that depend on the optimizer we locked in?" Good, and it pays off the "unlock once" promise from slide 3.

**Fixes (ranked).**
1. Change the claim to match the chart: banner "Predict, don't wait holds under greedy too. Greedy needs 7 to 11 Lyft bookings per 100 to match re-planning." Or keep "about 11" but say "the cheapest rule we tested", and mark the crossing point on the chart.
2. Rewrite the script sentence: "Under greedy, the predicted-wait rules cut riders missed from thirty and a half percent to nineteen and seventeen." No "eleven and a half" spoken anywhere near the bookings axis.
3. Use one name for the no-Lyft rule across 13 to 18 ("Vans only").
4. Either define TransLoc once ("the system Hopkins uses, which also re-plans") on this slide, or drop it from the script and leave it for Q&A.

**Scores.** Clarity 4/5. Slide/script fit 2/5.

---

## Slide 15: What we could not calibrate, and how far we moved it

**5 seconds.** "A table of assumptions and the ranges they tested." Readable.
**Wants me to understand.** These inputs are guesses, here is how far we pushed them, and which slide shows what.

**Slide vs script.**
- Script: "Lyft arrival from five to twelve." Table: "5.3 to 12 min". Minor, but the odd 5.3 invites a question; round it on the slide or say "about five".
- Fleet row is greyed and never spoken. Either say it or cut it.
- "Busy full evenings unaffordable": "unaffordable" reads as money. It means computing time.
- "Where: slides 12, 13" for busy: slide 13 has no busy results.
- Acceptance base guess 100% is first stated here as a table row; slide 13's script was the first time I heard it, and slide 5 never listed it. Belongs in the slide 5 list.

**Jargon.** "Calibrate", "Base guess", "ASSUMED" badge.

**Table.** Large enough, six rows, five columns; readable when projected. "Why it matters" column is useful. The "Where" column is helpful for the speaker, noise for the audience.

**Transition from 14.** "[P4] turns to what we could not measure." Handoff is fine, but slide 14 already varied the dispatcher, so this slide partly looks back. That is OK because the script says "which you just saw".

**Fixes (ranked).**
1. "Busy full evenings unaffordable" -> "Busy full evenings: too slow to compute".
2. Round 5.3 to "5 to 12 min" or say "five point three" aloud.
3. Delete the "Where" column; replace with the two words that matter: "one at a time" / "all three together" as row tags.
4. Fix "slides 12, 13" -> "slides 11, 12".

**Scores.** Clarity 4/5. Slide/script fit 4/5.

---

## Slide 16: One guess at a time: the predicted-wait rules hold

**5 seconds.** "Two blue lines stay high, two grey lines hug zero, across three panels." Good.
**Wants me to understand.** The look-ahead rules keep their advantage whichever single guess you move; patience matters most.

**Slide vs script.**
- Script: "stay well above zero in all seven settings." Slide counts three panels with three points each = nine points. "7 settings" works only if you know the base point is shared. Say "the base plus six moves".
- Script: "after ten minutes also with a slow Lyft or fewer accepting" loses its gain. Chart: After 10 at 60% acceptance is still ~0.6 above zero with a band near zero; "lose their gain" is roughly right but the two grey lines are nearly the same grey and I cannot tell which is After 10.
- Script: "Patience matters most: the best rule's gain runs from about five points to eleven." Chart: ~4.6 to ~11. OK.
- Subtitle "Prof. Kearsley's question, part 1 ... (M8)" and sidebar "Planned after M7 was seen" are internal bookkeeping. To me "planned after M7 was seen" sounds like a confession that it was not pre-planned, with no explanation.

**Jargon.** SENSITIVITY, M8, M7, pp, "paired 95% interval", "base = M7", "median" under tick labels.

**Chart.**
- **Y-axis label is a double negative:** "Fewer riders not reached in 20 min vs vans only (pp)". Slide 17's x-axis says the same thing as "More riders reached within 20 min than vans only". Use slide 17's wording here.
- **Sign convention changes again.** 11: negative = better. 12: positive = worse. 13/14/18: lower = better (levels). 16/17: positive = better. Four conventions in seven slides. On 16 it is at least the intuitive one, but there is no "better ↑".
- Line labels exist only on the right panel; the left two panels rely on the eye carrying colours across. Fine for blue vs light blue; fails for the two greys.
- Chart title "Predicted-wait rules hold up when the assumptions move" overclaims, as the script context itself admits ("true one assumption at a time only"). Slide title has the qualifier, chart title does not. Delete the chart title.
- Base settings are bold on the x-axis (18 min, 8 min, 100%). Good, but not explained; add "bold = our base guess".
- Bands overlap heavily in grey and are hard to separate when projected.

**Transition from 15.** "One at a time first." Clean.

**Fixes (ranked).**
1. Delete the chart title (it contradicts slide 17). Keep slide title.
2. Y-axis: "More riders reached within 20 min than vans only (points), better ↑".
3. Replace subtitle and sidebar with one held-fixed strip: "Held: optimizer, 5 vans, 30 evenings. Moved: one guess at a time. Bold = base."
4. Make After 10 and After 15 visibly different (dashed vs solid) and label them in every panel, or drop After 15 since it tracks After 10.
5. Script: "in the base and all six moves" instead of "all seven settings".

**Scores.** Clarity 3/5. Slide/script fit 4/5.

---

## Slide 17: All three guesses bad at once: the Lyft gain nearly vanishes

**5 seconds.** "Red diamonds slide to near zero." Got it immediately.
**Wants me to understand.** If all three guesses are bad, the Lyft benefit almost disappears, though the order of rules survives.

**Slide vs script.**
- Shown, never spoken: the grey square "Impatient riders only" series. It is a nice bridge from slide 16 but the speaker never mentions it, so it is clutter.
- Spoken, never shown: "About two thirds of transferred riders now give up before the Lyft arrives." This is the *why*, the most memorable sentence on the slide, and it is not on screen.
- Script: "the best rule's gain falls from about eight points to one, and that one is borderline." Chart: 8.2 to ~1.0, red interval touches zero. Matches. "Borderline" is fine but say "its interval touches zero".
- Script: "Predicted wait over fifteen becomes a tie." "Tie" is undefined; earlier the margin for "no worse" was ±2 points; here everything is within ±2, so by the deck's own rule all four are "no worse". Say which yardstick.
- Footer source line reads "sign flipped; positive = better": internal note leaking to the slide.

**Jargon.** EXPLORATORY, "base guesses", "95% interval", "vans only".

**Chart.**
- Title duplicated verbatim: slide title and chart title are identical. Remove one.
- Intervals are drawn only for the red diamonds; blue and grey have none. Fine for focus, but say "interval shown for the all-bad case only".
- The interval line sits below the marker, offset, and reads like an underline rather than an interval. Legend explains it in 7 pt text.
- X-axis wording is the clearest of the section; make 16 match it.

**Transition from 16.** "So what if all three are wrong together?" Strong, and the banner on 16 sets it up.

**Fixes (ranked).**
1. Delete the duplicated chart title; put the *why* in its place: "With all three bad, about 2 in 3 transferred riders give up before the Lyft arrives."
2. Either say one sentence about the grey squares ("impatience alone does half the damage") or remove them.
3. Remove "sign flipped" from the source line.
4. Replace "a tie" with "within our two-point margin".

**Scores.** Clarity 4/5. Slide/script fit 3/5.

---

## Slide 18: The threshold is a cost dial, not a right answer

**5 seconds.** "Two curves bending: more bookings, fewer missed, with diminishing returns." Good.
**Wants me to understand.** Lowering thresholds trades bookings for riders at a falling rate; picking one needs a price on a Lyft trip.

**Slide vs script.**
- Script: "each step buys fewer extra riders per extra booking, from about one in two to one in three." Neither ratio is on the slide; I have to estimate slopes from the curve. Put the two numbers on the first and last segment.
- Caption "29 evenings (one dropped after a failed check)": every other slide says 30. Unspoken; an alert audience member will ask what failed.
- Script names thresholds "five, two or zero"; "Lyft sooner by 0 min" is never explained (Lyft expected no later than the van).

**Jargon.** EXPLORATORY, "Lyft sooner by ...", "failed check", "not a cost comparison".

**Chart.**
- Legend items "Lyft sooner by ..." and "Predicted wait over ..." with ellipses look unfinished.
- Starting point "vans only" hollow circle is good.
- Again no "lower is better" on y.
- Right-hand explanatory text repeats the banner. Remove one.
- Slide title, chart title, sidebar and banner all say the same idea in four phrasings.

**Transition from 17.** "Last, how much do the thresholds matter?" Fine.

**Fixes (ranked).**
1. Annotate two segments: "first step: ~1 rider per 2 bookings", "last step: ~1 rider per 3 bookings".
2. Remove the right-hand paragraph and the sidebar; keep chart title or banner, not both.
3. Spell out "Lyft sooner by 0 min = Lyft expected no later than the van".
4. Footnote the 29 evenings in the script ("one evening failed a data check and was dropped"), or move it to backup and say "30 evenings" only if true.

**Scores.** Clarity 4/5. Slide/script fit 3/5.

---

## Slide 19: What this does not show

**5 seconds.** "Six limitations." Easy to read.
**Wants me to understand.** Synthetic, assumed, normal-only, not real dispatcher, no costs.

**Slide vs script.** Close match; every card is spoken.
- Script and card: "Solve time is not simulated, so busy results are an upper bound." Upper bound on what? A listener hears "the numbers are at most this", which could mean results are pessimistic. Say "best case for the optimizer".
- "Greedy is a baseline, not TransLoc, which also re-plans." This is a significant admission delivered in the limits slide: it means the 6-point and 11-booking findings are against a dispatcher Hopkins does not use. Fine to say, but it reopens slide 14's claim. Phrase it so it does not sound like an afterthought: "Our comparison is optimizer vs a simple baseline. Hopkins' real system also re-plans; we did not model it."
- Card "Busy evenings for Lyft rules ... joint and threshold tests at 5 vans only": "joint" is new vocabulary; the talk said "all three at once".
- Slide 11 showed and discussed a busy-night result (-12 points); this slide says busy results are an upper bound and slide 12 said claims are limited to normal nights. Taken together I am unsure whether a busy-night claim is being made. Make the three statements line up.

**Jargon.** TransLoc, "upper bound", "solve time", "joint", "normal pattern".

**Layout.** Six cards, all red bars, equal weight. Fine. Text is readable.

**Transition from 18.** "It is just as important to say what this does not show." Fine.

**Fixes (ranked).**
1. "Busy results are an upper bound" -> "Busy-night results are a best case for the optimizer."
2. "joint and threshold tests" -> "the all-three and threshold tests".
3. Rewrite the dispatcher card as above.

**Scores.** Clarity 4/5. Slide/script fit 4/5.

---

## Slide 20: Takeaways

**5 seconds.** Four numbered findings. Clean.
**Wants me to understand.** Re-planning wins; exactness costs; predict don't wait; Lyft's value depends on riders.

**Slide vs script.**
- Takeaway 1 combines two different tests: "about 6 more requests in 100" is slide 11 (first hour); "worth about 11 bookings" is slide 14 (full evenings, cheapest tested rule). Fine for a summary, but see slide 14: "about 11" is an upper end, not a crossing point.
- Takeaway 3 slide text: "under either dispatcher and with one guess moved at a time". Script: "under either dispatcher." The spoken version drops the qualifier that the whole of slide 17 was about. Say it.
- Script: "Re-planning beats greedy ... worth about eleven Lyft bookings per hundred requests." The audience hears two numbers with "hundred" in quick succession (6 in 100, 11 per 100). Pause between them.
- Takeaway 2 says nothing about what it means for the decision ("we limited claims"); it is a method takeaway, not a finding. Acceptable given the instructor's question, but it is the weakest of the four.

**Jargon.** "Exactness", "pass marks", "greedy" (defined earlier, OK).

**Transition from 19.** "So, four takeaways." Fine.

**Fixes (ranked).**
1. Takeaway 1: "worth up to about 11 Lyft bookings per 100 requests" (or "7 to 11").
2. Script takeaway 3: add "with one guess moved at a time; with all three bad, the gain nearly vanishes."
3. Takeaway 2: "Exact re-planning was too slow on busy nights; we kept our pass marks and claim normal nights only."

**Scores.** Clarity 5/5. Slide/script fit 4/5.

---

## Slide 21: Thank you

**5 seconds.** Thank you, questions.
**Slide vs script.** Matches.
**Fix.** Q&A will run on this image for several minutes. Either leave slide 20 up during questions (the jump table already returns to 20) or put the four takeaway headlines in small text on this slide. Also remove the "Questions" label in the corner if you leave the slide; it adds nothing.

**Scores.** Clarity 5/5. Slide/script fit 5/5.

---

## Overall judgement

**Does the second half land?** Mostly. The story arc 12 -> 13 -> 14 -> 15 -> 16 -> 17 -> 18 is logical and the transitions are good; each slide answers the question the previous one raised. The two places where I lost the thread were slide 12 (too many time numbers in different units, unexplained 15-minute line) and slide 14 (the spoken "eleven and a half and fourteen" riders collide with bookings on the x-axis, and the "11 bookings" headline does not match where the lines cross).

**Do the takeaways follow from what was shown?**
- 1: yes for "6 points"; "about 11 bookings" is stated more firmly than slide 14's chart supports.
- 2: yes.
- 3: yes, with the qualifier on the slide; the script drops it.
- 4: yes; slide 17 and 18 support it cleanly.

**Is each test told as assumed / showed / varied / showed?** In the script, yes, consistently, and that is a real strength. On the slides, no: only some slides state what was held fixed, each in a different place (sidebar on 13, caption on 14 and 16, subtitle on 16, footnote on 17). A late-joining or distracted listener cannot recover the "assumed" part from the slide. A uniform one-line "Held: ... Varied: ..." strip under each result title would fix this for 12 to 18.

**Computing-time story.** It earns its place: it explains why busy nights are excluded and shows the team kept frozen pass marks after failing, which is the integrity point of the talk. But it is told badly on slide 12: three time figures in three units, a 15-minute line with no reason, a fail by 0.1 point not shown on the slide, and a sign convention opposite to slide 11. Then slide 19 adds "upper bound" and slide 11 still shows a busy-night number, so I end unsure whether any busy-night claim stands. Fix the units and the one-sentence rule ("we claim normal nights only; busy numbers on slide 11 are descriptive") and it becomes one of the strongest slides.

**Signs and "better" direction across charts.**
| Slide | Quantity | Better is |
|---|---|---|
| 11 | MILP minus greedy | negative (left) |
| 12 | extra missed vs MILP | lower (down), greedy positive |
| 13, 14, 18 | % not reached (level) | lower |
| 16, 17 | more reached than vans only | higher / right |

Four conventions, no "better" arrow on 12, 13, 14, 16, 18. This is the single most fixable source of misreading.

## Top 5 fixes overall

1. **One sign convention and a "better" arrow on every chart.** Make 11 and 12 agree (both "optimizer vs greedy", same sign), add "lower is better" to the y-axis of 13, 14, 18 and "better ↑" to 16; reword slide 16's y-axis to slide 17's "More riders reached within 20 min than vans only (points)".
2. **Fix the slide 14 claim and script.** The greedy line crosses the optimizer line at about 6 to 7 bookings; "about 11" is the cheapest tested rule. Say "7 to 11" or "the cheapest rule we tested needs about 11", and carry that into takeaway 1. Never say "eleven and a half and almost fourteen" (riders) next to a bookings axis that shows 11.5 and 14.
3. **Rebuild slide 12's numbers.** One unit, two numbers: normal ~8.5 min per evening vs busy ~1 h per simulated hour (23 h worst). Label the dashed line "pass mark: 15 min per simulated hour" and why; print "+2.1 vs 2-point margin" on the failed shortcut. Remove the duplicate chart title.
4. **A uniform "Held / Varied" strip on slides 12 to 18**, replacing the scattered sidebars, subtitles, captions and M-codes. Put "everyone accepts" in it on slide 13 and add acceptance to slide 5's assumption list.
5. **Remove duplicated and contradicting headlines.** Slide 17 title is repeated verbatim; slide 16's chart title overclaims and is contradicted by 17; slide 18 states the same idea four times. One headline plus one banner per slide. Use the freed space for the missing evidence: the "2 in 3 give up before the Lyft arrives" line on 17 and the "1 in 2 to 1 in 3" rates on 18. Also unify "Never" / "no Lyft" / "vans only" and "riders" / "requests" across 13 to 18, and coin "Predict, don't wait" on slide 13 before slide 14's title uses it.

## Scores

| Slide | Clarity | Slide/script fit |
|---|---|---|
| 12 Exactness has a price | 2 | 3 |
| 13 Main result | 4 | 3 |
| 14 Predict, don't wait under greedy | 4 | 2 |
| 15 What we could not calibrate | 4 | 4 |
| 16 One guess at a time | 3 | 4 |
| 17 All three bad at once | 4 | 3 |
| 18 Threshold is a cost dial | 4 | 3 |
| 19 What this does not show | 4 | 4 |
| 20 Takeaways | 5 | 4 |
| 21 Thank you | 5 | 5 |
