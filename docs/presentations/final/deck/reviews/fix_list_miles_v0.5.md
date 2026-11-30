# Fix list for the Lyft-cap slides (deck v0.5), 30 Nov 2026

**For:** Miles. **From:** Vignesh, with a review of `build_deck_v0.5_lyft_addendum.js` against `research_notes/miles_lyft_budget_results.md`, `miles_dispatcher_lyft_budget_design.md`, `src/sim/lyft.py` and the rest of the deck.

**Why.** The work is good and the story fits: slide 18 ends with "the threshold is a cost dial; choosing one needs a price", and a cap on bookings is the natural next question when nobody can price a Lyft trip. The result (predicting the wait still beats waiting under the same cap) backs up the talk's main message. But as written, slides 19 and 20 break several of the deck's conventions and leave out assumptions a listener needs. Your design doc and results note already state those assumptions; the slides just need to carry them.

**Decision for the team (proposed):** keep slide 19 in the core talk as a follow-up, and move slide 20 to the backups. Slide 20's honest result is "shaping the cap costs nothing here", which is not worth a minute of a talk that already runs about 21 minutes against an 18 to 20 minute target.

**How to apply.** Edit the builder, build it as **v0.6** (keep the v0.5 files), render a preview PDF and check text fit on every slide you touch. Line numbers below refer to `build_deck_v0.5_lyft_addendum.js` as committed in `9363c29`. Once the deck changes, I'll update the speaking script, the handbook and the team pack to match.

---

## A. Must fix: slide 19 ("Same Lyft cap, which rule should spend it?", line 599 onward)

1. **Wrong rule definition (line ~612).** The slide says the predictive rule sends a Lyft "once the van's predicted pickup is already more than θ away". In the code (`lyft.py:69`, `pred - t_request > theta`) and on slide 8, the rule is the rider's **total predicted wait from the request**. Also, θ stands for two different numbers (10 and 15 min). Replace the three definition lines with:
   - **Look back (after 10 min):** hand over once the request has waited 10 minutes.
   - **Look ahead (predicted wait over 15 min):** hand over when the van plan's predicted pickup is more than 15 minutes after the request.
   - **Paced:** the same 15-minute threshold, loosened or tightened by how much of the cap is left against the demand still expected (settings tuned on these evenings).

2. **Setting not stated where people will read it (lines ~603 and ~617).** The scope sits in a grey footnote, and the subtitle calls it "a follow-up to slide 13", which invites a comparison with slide 13's 24% and 16%. Our spec (§8) calls this pilot a dress rehearsal "too small for conclusions". Replace the subtitle with:
   > If the number of Lyft bookings is capped instead of priced, which rule should spend the cap? Every rule gets the same cap: 5 a night.

   and put this as a visible scope line (same size as the subtitle, not grey) under the table:
   > Small pilot setting: 2 vans, 28 requests in one hour with a burst of 11 or more in ten minutes, 30 evenings, the optimizer. Same rider assumptions as slides 13 to 18 (patience median 18 min, Lyft median 8 min, everyone accepts). Levels are not comparable with slide 13.

3. **Codes on the slide face (table, line ~605).** Round 2 removed codes from every core slide. Drop the "Rule, capped at 5/night" column and use plain names as row labels: "After 10 min, capped at 5", "Predicted wait over 15 min, capped at 5", "Predicted wait, paced, capped at 5". Codes go in the notes and in backup B1 (item E2).

4. **Units (table).** The deck counts Lyft use as **bookings per 100 requests**. Each pilot evening has exactly 28 requests, so: 4.6 a night = **16.4 per 100**; 4.8 a night = **17.1 per 100**. Header: "Lyft bookings per 100 requests".

5. **Undefined measure (table).** The core slides never use "P90 wait". Either drop the column or head it "Slowest 10% of waits (P90)".

6. **Tag line (line ~617).** Make the status explicit and drop "personal":
   > EXPLORATORY · means only · one assumption setting · planned after the other tests, not frozen in advance · the paced version was tuned on these evenings · not yet reviewed by the team

7. **Takeaway (line ~619).** Use "requests", as the rest of the deck does, and keep the scope:
   > Under the same cap, predicting the wait still beats waiting for it: about 9 points fewer requests missed, on the pilot setting.

8. **Notes (line ~621).** Add: "Pilot = L5, the dress-rehearsal level (spec §8: too small for conclusions). One assumption setting only: slides 16 and 17 show the size of a Lyft gain depends on patience. Paced f_max was changed from 3.0 to 1.5 after the first run on these same 30 evenings, so the paced row is not an independent test." Keep "dominates under D-50 amendment 1" in the notes only.

## B. Must fix: slide 20 ("Dynamic allocation", line 626 onward); then move it to the backups

1. **Overclaim (takeaway line ~652 and the right-hand note line ~646).** "Statistically dominates" describes a **0.1-point** gain (42.4% to 42.3%). Only the 4 Fridays (cap 4) and 4 Sundays (cap 2) differ from the flat cap; the other 22 evenings are identical. The pilot evenings have no weekday pattern, so the weekday is a label, and the typical wait is 0.1 min longer. Replace the takeaway with:
   > Same monthly total, shaped by weekday: no extra bookings and no clear gain on the pilot evenings, which have no weekday pattern. Testing it needs evenings with real weekday demand.

   and the right-hand note with:
   > Ahead under our comparison rule, but by 0.1 point, from the 8 evenings whose cap differs (4 Fridays, 4 Sundays). The typical wait is 0.1 min longer.

2. **Title (line 627).** The cap is fixed in advance by weekday, not dynamic. Use: "Shaping a monthly Lyft cap by weekday (pilot setting)".

3. **Unstated assumptions (formula box, line ~630).** Say what the "weekday rate" is and how nights get weekdays. Add one line under the formula:
   > Rate = April's Lyft riders per day on that weekday (Mon 393 to Fri 496, Sun 229). Evening 1 = Wednesday 1 April 2026; 90 a month = the flat 3 a night × 30.

4. **Codes and units (table, line ~640).** "Flat cap (B3)" to "Flat: 3 every night"; "Shaped (Month90)" to "Shaped by weekday". Bookings: 2.7 a night = **9.6 per 100 requests** in both columns.

5. **Tag line:** same wording as A6, without the tuning clause.

6. **Move it to the backups** as **B21**, after B20 (line ~1091 onward), using `backup("B21", ...)` instead of `content(...)`. The divider's slide number and the jump table are computed (`BK0`, line 724), so they update by themselves; check the divider text after the build.

## C. Must fix: the frame around the new slide

1. **Slide 10 banner (line 412) is contradicted.** "Every pass mark was written down before its test ran" is not true of the cap follow-up. Replace with:
   > Every pass mark for the planned tests was written down before its test ran.

2. **Backup B19 (line 1071) says everything is approved.** Change the title to "Decision status: what is approved, and what is not yet" and add a row:
   > Lyft-cap follow-up (slide 19, backup B21; MP-1) · **Not yet reviewed** (amber, not green)

   The table may then push into the sentence at y 5.5; move that sentence down or reduce the font by one point.

3. **Roadmap, slide 9 (line 382).** Add the follow-up so the slide doesn't arrive unannounced:
   > Questions 1 and 2: the van dispatcher. Questions 3 to 5: the Lyft rules. One follow-up: what if Lyft bookings are capped?

4. **Limits, slide 21 (line ~669).** Extend the third box rather than adding a seventh:
   > Rules tested on normal evenings only; the all-three and threshold tests at 5 vans only; the Lyft-cap follow-up on the small pilot only.

   Check that it still fits the box at 17 pt.

5. **Takeaway 3, slide 22 (line 696).** Add the cap, with its scope:
   > With 5 vans, rules that act on the predicted wait reach the most riders, under either dispatcher, with one guess moved at a time, and under a fixed Lyft cap (pilot setting).

   Check the fit; if it wraps badly, drop "With 5 vans," (the scope line at the bottom covers it).

## D. Should fix

1. **Builder header (lines 1 to 4)** says the two slides are "appended at the end"; they are inserted after slide 18. Update the comment.
2. **Wording:** "riders left waiting past 20 minutes" becomes "requests not reached within 20 minutes"; "wait-based / predictive" becomes "look back / look ahead" (slide 8's terms).
3. **Results note and design doc** cite `docs/technical/decision_log_miles.md`, which is not in the repository. Add it or remove the link.
4. **Results note, "Headline comparison"** calls R1(10) "real TransLoc's strategy". That is not verified: the shuttle office's stated practice (about 14 min without a van assignment, P-13) is a different rule and was not modelled. Reword as "a look-back rule".

## E. After the slides change

1. **`check_numbers.py`:** add the slide 19 and B21 numbers with `miles_lyft_budget_results.md` as their source, so the check covers v0.6 (it currently covers v0.4 only).
2. **Backup B1 (line 742):** add the new codes: R1(10)+B5, R2(15)+B5, Paced+B5 ("capped at 5"), R1(10)+B3 (flat 3), R1(10)+Month90 (shaped by weekday).
3. **Tell Vignesh** when v0.6 is built. Speaking script, handbook and team pack follow: B21 moves the backups' slide numbers (the core keeps 23 slides minus one = 22), and slide 20's narration goes into the handbook as a Q&A answer.

## Plan B: if M10 is not ready, keep the pilot numbers and state the assumptions on the slide

Slide 19 stays as in section A, with the definitions box (A1) replaced by an **assumptions box** of five short lines, so nothing is hidden:

> **What this rests on**
> - Setting: the small pilot, 2 vans, 28 requests in one hour with a burst of 11 or more in ten minutes; 30 evenings; the optimizer.
> - Riders: the same assumptions as slides 13 to 18 (patience median 18 min, Lyft median 8 min, everyone accepts).
> - Cap: 5 Lyft bookings a night for every rule (about 0.85 of what "after 10 min" books uncapped).
> - Rules: after 10 min of waiting, or a predicted wait over 15 min from the request; the paced version was tuned on these evenings.
> - Status: planned after the other tests, not frozen in advance; means only; not yet reviewed by the team.

Takeaway (as A7): "Under the same cap, predicting the wait still beats waiting for it: about 9 points fewer requests missed, on the pilot setting." Slide 20 goes to backup as in section B. If M10 finishes and passes its checks, only the numbers and the first bullet change.

## Re-run on full evenings (M10, decided 30 Nov)

The team is re-running your headline comparison under the M7 settings: full normal evenings, 5 vans, M7's 30 evenings, the optimizer, base assumptions, with R1(10) and R2(15) each capped at 11 bookings per evening (0.85 of R1(10)'s uncapped use, the same ratio as your pilot cap of 5). The plan was frozen before any run (`research_notes/m10_plan_2026-11.md`, D-68 proposed). Paced, the weekday split and demand flex are not re-run; the plan says why. If M10 finishes in time, slide 19 should show the full-evening numbers with the pilot as the origin of the idea; items A2 and A4 then change accordingly. Until then, the fixes above stand.

## Update after M10 (30 Nov, 12:42 ET): use the full-evening numbers on slide 19

M10 finished and passed its checks (`research_notes/m10_results_2026-11-30.md`). Your headline holds on full evenings, at about a third of the pilot's size. **Slide 19 should show M10's numbers; Plan B is no longer needed.** This replaces items A1 (paced line), A2, A4, A7 and A8, and changes C2, C4 and C5. Everything else above still applies.

- **Subtitle (replaces A2):**
  > If the number of Lyft bookings is capped instead of priced, which rule should spend the cap? Both rules get the same cap: 11 an evening.
- **Table (replaces A4):** two rows, no paced row (paced was tuned on the pilot and not re-run).

  | | Requests not reached within 20 min | Lyft bookings per 100 requests | Slowest 10% of waits (P90) |
  |---|---|---|---|
  | After 10 min, capped at 11 | 22.0% | 5.6 | 12.3 min |
  | Predicted wait over 15 min, capped at 11 | 19.0% | 6.0 | 11.9 min |
- **Definitions (A1):** keep the look-back and look-ahead lines; drop the paced line.
- **Scope line (replaces A2's scope line):**
  > Full normal evenings: 5 vans, 168 requests, 30 evenings, the optimizer. Same rider assumptions as slides 13 to 18. The cap of 11 is 0.85 of what "after 10 min" uses with no cap.
- **Tag line (replaces A6):**
  > EXPLORATORY · comparisons fixed before the runs, after the pilot was seen · one cap value, one assumption setting · not yet reviewed by the team
- **Takeaway (replaces A7):**
  > Under the same cap, predicting the wait still beats waiting for it: 3 points fewer requests missed (95% interval 2 to 4), for about the same bookings.
- **Notes (replaces A8):** "Idea first tested on the small pilot (L5, cap 5): about 9 points. Re-run on full evenings as M10 (D-68, proposed): −3.0 points [−4.0, −2.0], +0.5 bookings per 100 [+0.1, +0.9], dominates under D-50 amendment 1 at bookings margins 1 and 2; 27-evening strict version the same. Half of the riders the look-back rule hands to Lyft cancel before it arrives (49% against 32%). Codes: R1(10)+cap11, R2(15)+cap11."
- **C2 (B19 row):** "Lyft-cap follow-up (slide 19, M10, D-68; pilot origin and weekday split in B21) · Not yet reviewed".
- **C4 (limits):** "...; the Lyft cap at one value only, and the weekday split on the small pilot only."
- **C5 (takeaway 3):** drop "(pilot setting)"; the cap result is now on full evenings.
- **B (slide 20 to B21):** unchanged. Month90 was not re-run, so B21 stays a pilot-only result with its scope line.
- **E1 (`check_numbers.py`):** slide 19's source is now `m10_results_2026-11-30.md`; B21's is still `miles_lyft_budget_results.md`.
