# Final presentation speaking script (deck v0.7, 30 Nov 2026)

**Talk:** Monday 1 December 2026. **Deck:** [BlueJay_Final_v0.7.pptx](BlueJay_Final_v0.7.pptx) (48 slides: 4 opening slides, core slides 1 to 23 at positions 5 to 27, backup divider 28, backups B1 to B20 at 29 to 48). **v0.7 (30 Nov, the team's redesign):** the slides were restyled by a teammate from v0.5; v0.7 applies the v0.6 changes and the revalidation fixes to that redesign (`reviews/changes_v0.6_to_v0.7.md`). **Slide numbers in this script are the numbers printed on the slides (1 to 23).** The redesign opens with four slides (logo, team, artwork, cover title) before slide 1, so in PowerPoint each core slide sits 4 places later (slide 1 at position 5, slide 22 at 26, slide 23 at 27); the backup divider is position 28 and B1 to B20 are positions 29 to 48. **v0.6 (30 Nov):** slide 19 now shows the Lyft cap re-run on full evenings (M10); the narration of slides 19, 20 and 21 changed to match, nothing else (list: `reviews/changes_v0.5_to_v0.6.md`). Slide numbers are as in v0.5. **v0.5 (29 Nov, Miles):** the v0.4 deck unchanged, plus two exploratory slides on a Lyft budget, inserted as slides 19 and 20; every slide after 18 moves down two (limits 21, takeaways 22, closing 23). This script follows v0.5: slides 19 and 20 are new, the rest is renumbered, and the presenters are named. v0.4 applied the round-2 review fixes (`reviews/fix_list_round2.md`): the outcome is defined on slides 3 and 10, slide 9 is a roadmap of five questions, slide 10 says how we judge "better" (the freeze timeline is now backup B20), slides 4, 6 and 8 are native diagrams, and codes are off the core slides; see the README.

**How to read this file.**
- Each slide has a short **context** line, the **spoken** narration (quoted, `>`) and the spoken **transition**. Only quoted text is said aloud.
- Numbers, sources and likely questions are in [slide_explanations.md](slide_explanations.md) under the same anchor (`#s01` to `#s23`). Every number is traced in [numbers_check.md](numbers_check.md).
- Say "points" for percentage points. Say "the optimizer" and "greedy". Never read a code (R3(2), C-F, M7, R1(10)+B5, Month90) aloud on a core slide, even where slides 19 and 20 print one; the presenter reference below maps plain names to codes.
- Say "best among its candidate routes" (exact over the candidate set), never just "optimal". Say "±2 points is the margin for no worse", never "no real difference".
- The measure is about **requests**: the share of ride requests not reached within 20 minutes. A van or a Lyft at the curb counts as reached.
- Each test is told the same way: **what we assumed, what it showed, what we varied, what that showed.**

**Timing (an estimate, not a rehearsal).** About 2,414 spoken words (v0.6): 19.3 min at 125 words per minute (the midterm's planning rate). Adding about 3 s of visual pause per slide (23 slides, 1.15 min) and about 15 s for each of three handoffs (0.75 min) gives **about 21 min, about a minute over the 18 to 20 min target** (v0.4 was 19.1 min; slides 19 and 20 add about 2 min). To fit 20 min, cut in this order: (1) slide 15 to its first and last sentences (about 25 s); (2) slide 4 to its first and last two sentences (about 25 s); (3) on slide 19, drop the sentence on the paced version (about 8 s). If the slot is shorter still, the team should decide whether slides 19 and 20 stay in the core or move to backup; that is the team's call, not a script edit. Do not cut slides 7, 13, 16 or 17. A timed rehearsal should replace these estimates.

**Presenters (assigned 29 Nov).** P1 Irfan Setiadi, P2 Youzhi Zhang, P3 Vignesh Rajesh Babu, P4 Miles Zhou. Sections follow natural breaks. Times are the sums of the per-slide times in the headings below (they include visual pauses, not handoffs): 19:50 in all, about 20:35 with handoffs; the word count above gives about 21 min.

| Presenter | Slides | Section | Approx. time |
|---|---|---|---|
| P1 Irfan | 1 to 5 | Problem, two questions, evenings, assumptions | 4:00 |
| P2 Youzhi | 6 to 10 | The two dispatchers, the optimizer's core, the Lyft rules, the roadmap, how we judge "better" | 4:20 |
| P3 Vignesh | 11 to 14 | Optimizer vs greedy, the compute price, the Lyft rules, the greedy check | 4:35 |
| P4 Miles | 15 to 23 | Assumptions moved, one at a time, all at once, thresholds, the Lyft-budget follow-ups, limits, takeaways | 6:55 |

Handoffs are marked **⇄** after slides 5, 10 and 14. Miles's section is the longest (9 slides) because it includes his own follow-up (slides 19 and 20); if the team wants it shorter, Vignesh can take slide 15 (the handoff then moves to after slide 15). If the designer adds logo and team-introduction slides at the front (as at the midterm), Irfan introduces the team there (about 20 s extra).

## Presenter reference
| Say | Code in files |
|---|---|
| the optimizer | dispatcher C (route-selection model, solved as a mixed-integer linear program) |
| greedy | dispatcher G |
| Never (vans only) | R0 (Figure D says "Never", Figure F "no Lyft", Figures E, G, H "vans only") |
| After 10 min / After 15 min | R1(10) / R1(15) |
| After 10 min with no van assigned (never fired) | R1u(10) |
| Predicted wait over 15 min (or 10, 20) | R2(15) (R2(10), R2(20)) |
| Lyft sooner by 2 min (or 0, 5) | R3(2) (R3(0), R3(5)) |
| fixed drop order | C-F |
| fixed drop order only in vans carrying 6 or more parties | C-S6 |
| all three guesses bad at once | M9 part J, setting `joint_worst` |
| normal / busy evening | L6 base / high |
| after ten minutes, capped at eleven Lyfts an evening / predicted wait over fifteen, capped at eleven (slide 19) | R1(10)+cap11 / R2(15)+cap11 (M10) |
| the same on the small pilot, capped at five a night (slide 19 notes only) | R1(10)+B5 / R2(15)+B5 / Paced+B5 (MP-1) |
| a flat three a night / the same monthly total shaped by weekday (slide 20) | R1(10)+B3 / R1(10)+Month90 (MP-1) |
| our small pilot setting (slide 20; slide 19's origin) | L5: 2 vans, 28 requests, one hour, 30 nights |
| roadmap question 1; 2; 3; 4; 5 | M5b; M5c and M5d; M7; M9 part G; M8, M9 parts J and S |

## Q&A jump table
In PowerPoint slide show, type the number in brackets (the slide's position in the v0.7 file) and press Enter. Type **26** and press Enter to return to the takeaways (slide 22).

| Question is about | Go to |
|---|---|
| Weighted vs lexicographic, time windows, "exact" | slide 7 notes, then B2 (30) |
| A code in a file or note | B1 (29) |
| The optimizer's cost terms, the waiting penalty | B2 (30) |
| Any single test in detail (assumed, varied, showed, dates) | B3 (31), B4 (32) |
| When each test was frozen, run and analysed | B20 (48) |
| Other conditions, the re-plan timer | B5 (33) |
| Night by night, full evenings, waits, ride times | B6 (34), B7 (35) |
| The shortcut tests, the pass mark that failed | B8 (36), B9 (37) |
| Any Lyft-rule number at 5 or 6 vans; the pre-registered test | B10 (38), B11 (39) |
| Any one-at-a-time sensitivity number | B12 (40) |
| Lyft rules under greedy, 6 vans | B13 (41) |
| All three at once, threshold steps, strict versions | B14 (42) |
| Computing time per test; "why so slow?" | B15 (43), B16 (44) |
| Failed checks; the unexplained night | B17 (45) |
| The stopping rule, night r26 | B18 (46) |
| What is approved | B19 (47) |
| Cost of a van vs Lyft trips; which threshold to use | Out of scope: no money in the model (D-45) |

---

<a id="s01"></a>
## 1 · Title (P1 Irfan, 0:20)
**Context.** Opens with the decision, then the instructor's question.

> Good afternoon. We are Team FourSight. Our project asks when Hopkins' Night Ride should hand a waiting rider to Lyft. Along the way we also answer Professor Kearsley's question: when does an optimizer actually beat a simple dispatcher?

**Transition** > Let's start with what riders face.

<a id="s02"></a>
## 2 · Night riders wait, and many end up in Lyft (P1 Irfan, 0:55)
**Context.** What Night Ride is, and the problem in three observed April numbers.

> Night Ride is Hopkins' evening van service. When the vans fall behind, a dispatcher can send a Lyft instead. These numbers come from the April 2026 dashboards for the Homewood campus. On an average April day, one in ten riders who were picked up waited eighteen minutes or more. Forty-seven percent of all requests ended marked "Canceled". And about one rider in four rode in a Lyft instead of a van. Every Lyft trip is a ride Hopkins pays for, so when to hand a rider to Lyft is a real decision.

**Transition** > That gives us two questions, and two dials.

<a id="s03"></a>
## 3 · Two questions, two dials (P1 Irfan, 1:00)
**Context.** The research question (D-26), the instructor's question (D-60), the outcome, and the "two dials, one locked" diagram. The left needle points at the optimizer.

> Our question: which rules for handing a waiting rider to Lyft reach more riders, and how many Lyft trips do they cost? Professor Kearsley's question: when does an optimizer beat a simple greedy dispatcher? Throughout the talk, "better" means one thing: fewer ride requests not reached within twenty minutes. A van or a Lyft arriving at the curb in time both count. Think of two dials. The left dial is the van dispatcher. We set it first, using his question, and it ends up locked on the optimizer. The right dial is the Lyft rule, and that is the one we turn, through five rules. Near the end we unlock the first dial once, as a check.

**Transition** > First, where do our evenings come from?

<a id="s04"></a>
## 4 · We built evenings from April's totals (P1 Irfan, 0:55)
**Context.** Synthetic evenings from aggregates (design decision 1). The bars are drawn natively.

> We had no trip records. Following Professor Kearsley's advice, we built synthetic evenings that match April's totals. The bars show the requests in each hour: sixty-four between six and seven, then fifty, then fifty-four. That is a hundred sixty-eight requests for five vans. Those counts are the same in every evening. What changes from evening to evening is when each request comes, where it goes, and how many people ride together. A busy version has two hundred nineteen requests. We built thirty evenings of each, froze them, and ran every policy on exactly the same ones.

**Transition** > Some things April cannot tell us at all.

<a id="s05"></a>
## 5 · Some rider behaviour we had to assume (P1 Irfan, 0:50)
**Context.** The three panels, the acceptance assumption, and the promise to move them.

> April does not say how long a rider will wait, or how fast a Lyft arrives, so we assumed them. On the left, party size: most bookings are a single rider; a party of five rides in a large Lyft. In the middle, patience: half of riders are still willing to wait at eighteen minutes. When a rider's patience runs out before any vehicle arrives, the rider cancels. On the right, how long a Lyft takes after booking: a median of eight minutes, and one in ten takes more than fifteen; those are the two dashed lines. We also assume every rider accepts a Lyft offer. These are guesses, not Hopkins data, so we compare policies with each other, and later we move the guesses.

**Transition ⇄** > Youzhi will show the two ways we dispatch the vans.

<a id="s06"></a>
## 6 · Two ways to dispatch the vans (P2 Youzhi, 0:50)
**Context.** The native illustration: a new request arrives; greedy keeps earlier plans, the optimizer re-plans every van.

> Here is the difference in one picture. Van A was on its way to rider one. A new request, rider two, comes in near van A. Greedy puts rider two in its cheapest spot, here after rider one, and never touches rider one's plan again. The optimizer re-plans every van, every two minutes and whenever something changes. Here it lets van A take rider two first and moves rider one to van B. Same simulator, same costs, same evenings. The only difference is that the optimizer may revisit earlier choices.

**Transition** > Here is the optimizer's core in one line of math.

<a id="s07"></a>
## 7 · The optimizer's core: one route per van (P2 Youzhi, 1:00)
**Context.** The model, the graded centerpiece; the only slide that names it a mixed-integer linear program. The instructor's points on weighted vs lexicographic objectives and on time windows are in the notes and the handbook.

> At each re-plan, every van must take exactly one route from its candidates. A candidate adds up to three new pickups, in the best stop order, including drop-offs of riders already on board. Every waiting request is either on one chosen route, or it waits for the next re-plan, at a price. This is a mixed-integer linear program, a MILP. The open-source solver HiGHS finds the cheapest combination and proves it is the best among those candidates. That is what we mean by exact: exact over the candidates, not over every route, and not over the whole night. The cost is a weighted sum, and each minute of waiting counts more the longer someone has waited.

**Transition** > Now the second dial: the Lyft rule.

<a id="s08"></a>
## 8 · Five ways to hand a rider to Lyft (P2 Youzhi, 0:55)
**Context.** The native timeline and the five rules; "Never (vans only)" named once here.

> A rider requests and waits for a van. At some point the rule decides to hand over. The Lyft is booked two minutes later, and then takes a median of eight minutes to arrive. The patience clock runs the whole time; if it runs out first, the rider still cancels. So a transfer does not end the wait. Now the five rules. Never, which means vans only. Two rules look back: hand over after ten, or after fifteen minutes of waiting. Two rules look ahead: hand over if the van's own plan predicts a wait over fifteen minutes, or if a Lyft is expected at least two minutes sooner than the van.

**Transition** > Here are the questions we asked, in order.

<a id="s09"></a>
## 9 · Five questions, in the order we asked them (P2 Youzhi, 0:40)
**Context.** Roadmap only: no answers, no codes. The full chain of tests is in B3 and B4.

> We asked five questions, and each answer set up the next. One: does the optimizer reach more riders than greedy? Two: is it fast enough to simulate on busy nights? Then the Lyft rules. Three: which rule reaches the most riders, and for how many Lyft trips? Four: does that answer depend on the dispatcher? And five: what if our guesses about riders are wrong, or the threshold moves?

**Transition** > Before the answers, how we judge "better".

<a id="s10"></a>
## 10 · How we judge "better" (P2 Youzhi, 0:55)
**Context.** The measure, three rules for fair comparison, and the key to the evidence tags. The freeze timeline is in backup B20.

> The measure is the share of ride requests not reached within twenty minutes of asking. A rider who gives up counts as not reached. Lower is better, and differences are in percentage points, just "points". Three rules keep it fair. Every policy faces the same evenings and the same random draws. Each test's pass mark was frozen before its runs. And we compare policies evening by evening, with ninety-five percent ranges; within two points counts as "no worse". Each result slide carries a tag. Confirmatory: the pass mark was fixed before the run. Sensitivity: we moved our assumptions. Exploratory: planned after earlier results were seen.

**Transition ⇄** > Vignesh will show what came out, starting with question one.

<a id="s11"></a>
## 11 · Foundation: does the optimizer beat greedy? (P3 Vignesh, 1:00)
**Context.** Figure A, now positive = better. Assumed: first hour, no Lyft, same nights. Varied: fleet, load. The figure says "points".

> This is the first hour of service, no Lyft, and the same thirty evenings for both dispatchers. Right of zero means the optimizer reached more requests within twenty minutes. The grey band around zero is plus or minus two points, the margin we fixed in advance for "no worse"; every row is well clear of it. With five vans on a normal night, our planned test, the optimizer reaches about six more requests in every hundred. Then we varied the fleet and the load: about four more with a sixth van, about twelve on a busy night. Night by night, the optimizer won twenty-seven of thirty. So the answer to Professor Kearsley's question, in this range: better in every condition we tested.

**Transition** > But the optimizer is not free.

<a id="s12"></a>
## 12 · Exactness has a price (P3 Vignesh, 1:15)
**Context.** Figure C (positive = better, retitled) plus three tiles; one time unit: minutes of computing per hour of service.

> We measure computing in minutes per hour of service. On normal nights the optimizer fit easily: four to eight minutes. On a busy night it took about an hour, and one busy hour took twenty-three hours to simulate. With six riders in a van and fifteen requests waiting, the number of drop-off orders explodes. Before testing any speed-up, we set a pass mark of fifteen minutes: the budget that lets all our planned nights run on one laptop. Fixing the drop-off order came in at fifteen point two minutes and lost about two points of requests. Fixing it only in vans with six or more parties lost nothing we could measure, but took thirty-eight minutes. We did not move the mark. So the optimizer-versus-greedy result on busy nights stands, for the first hour, but the Lyft-rule results that follow are for normal nights only.

**Transition** > With the dispatcher settled and locked, we turn to our main question: the Lyft rules.

<a id="s13"></a>
## 13 · Main result: which Lyft rules help, and at what cost? (P3 Vignesh, 1:15)
**Context.** Figure D, footnote cropped. The 6-van comparison is the pre-registered test; the rule-by-rule numbers are estimates. Coins "predict, don't wait".

> We held the optimizer fixed, on full normal evenings, with our base guesses about riders. Each dot is one rule over the same thirty evenings. Down is fewer requests missed; right is more Lyft bookings. The line joins the best trade-offs so far. With five vans, the best rule, Lyft sooner by two minutes, cuts missed requests from twenty-four to sixteen percent, at about twelve Lyft bookings per hundred requests. After ten minutes is hollow: it sits off the line, with no more requests reached than after fifteen, but four times the bookings. In short: predict, don't wait. Rules that act on the predicted wait spend bookings better. With a sixth van, every rule is within about two points of Never; our pre-registered test confirms that rules matter less there.

**Transition** > Does that depend on the optimizer we locked in?

<a id="s14"></a>
## 14 · Does "predict, don't wait" need the optimizer? (P3 Vignesh, 1:05)
**Context.** Figure F, footnote cropped; the dispatcher dial unlocked once. Exploratory; means only. Never say "about 11" as a break-even.

> So we unlocked the first dial and re-ran the same rules under greedy. The finding holds, even more strongly: under greedy, the two predicted-wait rules miss eleven to fourteen points fewer requests than greedy alone. Now look at the dashed line: the optimizer with no Lyft. Greedy with no Lyft is well above it. With the predicted-wait rule, greedy drops below it. The cheapest rule we tested that does this needs eleven point four Lyft bookings per hundred requests. After ten minutes spends almost as much and stays above the line. This is not a cost comparison.

**Transition ⇄** > Miles turns to what we could not measure.

<a id="s15"></a>
## 15 · What we could not calibrate, and how far we moved it (P4 Miles, 0:40)
**Context.** Credit Prof. Kearsley's 25 Nov review on the slide; the table of assumptions and ranges.

> Professor Kearsley asked us exactly this: what if patience, Lyft arrival and acceptance are not what we assumed? No Hopkins data pin these down. So we moved them: patience from twelve to twenty-seven minutes, Lyft arrival from about five to twelve, acceptance down to sixty percent. We also moved the dispatcher, which you just saw, and the rule thresholds. First one at a time, then all three bad together.

**Transition** > One at a time first.

<a id="s16"></a>
## 16 · What if one guess is wrong? (P4 Miles, 0:55)
**Context.** Figure E (sensitivity), footnote cropped. True one assumption at a time only; go straight to slide 17.

> Each line is one rule; its height is how many more riders it reaches than vans alone. We moved each guess down and up, one at a time. The two blue rules, which act on the predicted wait, stay well above zero in the base and in all six changes. The grey rules, which wait for time to pass, lose their gain with impatient riders, and after ten minutes also with a slow Lyft or fewer accepting. Patience matters most: the best rule's gain runs from about five points to eleven. But this is one assumption at a time.

**Transition** > So what if all three are wrong together?

<a id="s17"></a>
## 17 · What if all three guesses are wrong together? (P4 Miles, 0:55)
**Context.** Figure G, exploratory. Positive = better. The reason is on screen.

> Here we made riders impatient, the Lyft slow, and only sixty percent accept, all at once. Blue is our base guesses; red is all three together. The best rule's gain falls from about eight points to one, and its range just clears zero. Predicted wait over fifteen is within the margin of vans only, and the grey rules are slightly worse. Why? About two in three riders handed to Lyft now give up before it arrives. So the order of the rules survives, but the size of the Lyft benefit depends on rider behaviour we could not measure.

**Transition** > Last, how much do the thresholds matter?

<a id="s18"></a>
## 18 · The threshold is a cost dial (P4 Miles, 0:50)
**Context.** Figure H, exploratory; 29 evenings. No best threshold; no recommendation.

> We moved the rule thresholds: predicted wait over twenty, fifteen or ten minutes; Lyft sooner by five, two or zero. This used twenty-nine evenings: one was dropped after it failed one of our self-checks. Every step down reaches more riders and books more Lyfts, but each step buys fewer extra riders per extra booking, from about one in two to one in three. No threshold is best on both counts. Choosing one means putting a price on a Lyft trip, and that is not in our model.

**Transition** > Two follow-ups on a fixed Lyft budget.

<a id="s19"></a>
## 19 · Same Lyft cap: which rule should spend it? (P4 Miles, 1:00)
**Context.** Lyft cap on full evenings (M10, D-68 proposed), exploratory, not yet reviewed by the team. Same setting as slide 13: 5 vans, full normal evenings, the optimizer, base rider assumptions (slides 16 and 17 moved those assumptions; slide 19 does not). The cap counts handovers to Lyft; if asked why bookings (9 to 10 an evening) are below 11, a rider who gives up during the 2-minute ordering lag is never booked. Comparisons were frozen before the runs, after Miles's small pilot was seen. Say the plain names; codes are in the notes.

> One follow-up, which I first tried on our small pilot: if only a fixed number of Lyfts can be booked each evening, which rule should use them? We re-ran it on the full evenings from slide thirteen, with both rules capped at eleven Lyft handovers an evening. Waiting ten minutes, then sending a Lyft, leaves twenty-two percent of requests not reached within twenty minutes. Acting on the predicted wait, with the same cap and about the same bookings, leaves nineteen: three points fewer, with a range of two to four. On the pilot the gap looked like nine points; on full evenings it is three. So predict, don't wait holds under a fixed cap too.

**Transition** > And if the budget is set for the whole month?

<a id="s20"></a>
## 20 · Dynamic allocation: shape the budget, don't flatten it (P4 Miles, 0:55)
**Context.** Exploratory, on the small pilot (2 vans, 28 requests, one hour, 30 nights); unlike slide 19, not re-run on full evenings. The weekday shape follows April's Lyft use, but the pilot evenings carry no real weekday pattern, and the gain is a tenth of a point. Say it plainly; do not call it "statistically dominates" (v0.6's wording, removed in v0.7).

> Second, back on the small pilot: if the month's total is fixed, should every night get the same share? Here ninety Lyfts a month are split by weekday, following April's Lyft use: Fridays four, Sundays two, other nights three, against a flat three. Bookings are the same. The shaped split comes out ahead under our comparison rule, but only on the slowest waits, about fifteen seconds shorter. The share not reached is the same within noise, forty-two point four against forty-two point three percent, and the typical wait is slightly longer. Our pilot evenings have no real weekday pattern, so the fair reading is: shaping costs nothing here, and real weekday demand would show whether it helps.

**Transition** > It is just as important to say what this does not show.

<a id="s21"></a>
## 21 · What this does not show (P4 Miles, 0:50)
**Context.** Limits, stated plainly. TransLoc is defined here. The sentence on the budget follow-ups is spoken only; the slide is unchanged from v0.4.

> Our evenings are synthetic, built from April's totals. Patience, Lyft delay and acceptance are assumptions, and with all three bad, the Lyft gain nearly vanished. We tested the Lyft rules on normal evenings only. We did not simulate the optimizer's own computing time, so busy-night results are a best case for the optimizer. Night Ride's real dispatch runs on TransLoc, a vendor's software; we did not model it, and greedy is a simple baseline. The Lyft-cap follow-up used one cap value, and the weekday split only our small pilot; both are exploratory. And there are no costs in our model, so nothing here is a recommendation.

**Transition** > So, four takeaways.

<a id="s22"></a>
## 22 · Takeaways (P4 Miles, 0:45)
**Context.** One sentence per finding. Takeaway 3 keeps "one assumption at a time".

> One: re-planning beats greedy, by about six points at five vans. Greedy needs a predicted-wait rule and eleven point four Lyft bookings per hundred to overtake it. Two: exactness has a price; we kept our pass marks, and the Lyft-rule results are for normal nights. Three: predict, don't wait. Rules that act on the predicted wait reach the most riders, under either dispatcher, with one assumption moved at a time. Four: with all three assumptions bad, the gain nearly vanishes, so how much Lyft helps depends on riders, and the threshold is a cost choice. All within our model.

**Transition** > Thank you.

<a id="s23"></a>
## 23 · Thank you (P4 Miles, 0:05)
> Thank you. We are happy to take questions.

---

## Word and time check
| Slides | Presenter | Spoken words |
|---|---|---|
| 1 to 5 | P1 Irfan | 507 |
| 6 to 10 | P2 Youzhi | 534 |
| 11 to 14 | P3 Vignesh | 531 |
| 15 to 23 | P4 Miles | 842 |
| Total | | 2,414 (19.3 min at 125 wpm) |

Counts are made on the quoted narration, including transitions (v0.5, 29 Nov). v0.4 had 2,157 words over 21 slides; v0.5 adds slides 19 and 20 (237 words), a sentence on slide 21 and a shorter transition on slide 18. v0.6 (30 Nov) rewrites slide 19 for the full-evening numbers and adjusts one sentence each on slides 20 and 21: +13 words, all P4.
