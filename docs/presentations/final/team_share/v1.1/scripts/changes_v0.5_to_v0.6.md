# What changed from deck v0.5 to v0.6 (30 Nov 2026)

**For whoever is re-editing the slides.** v0.6 changes only what the full-evening Lyft-cap re-run (M10) required. **Three slides changed; every other slide, and every slide number, is exactly as in v0.5** (44 slides: 23 core, divider 24, backups B1 to B20 on 25 to 44). If you are editing your own copy of v0.5, copy these three changes across and leave the rest of your edits alone.

Files: `BlueJay_Final_draft_v0.6.pptx`, preview `BlueJay_Final_draft_v0.6_preview.pdf`, builder `build_deck_v0.6.js` (v0.5's file and builder are kept unchanged). Numbers: `docs/technical/research_notes/m10_results_2026-11-30.md`.

## 1. Slide 19: rebuilt with the full-evening numbers
Old title "Same Lyft cap, which rule should spend it?" with the pilot table (cap 5, 2 vans). The whole slide is replaced:

- **Title:** Same Lyft cap: which rule should spend it?
- **Subtitle:** If the number of Lyft bookings is capped instead of priced, which rule should spend the cap? Both rules get the same cap: 11 an evening.
- **Table** (codes removed, one unit per column; the paced row is dropped because it was not re-run):

  | Rule, capped at 11 Lyft bookings an evening | Requests not reached within 20 min | Lyft bookings per 100 requests | Slowest 10% of waits (P90) |
  |---|---|---|---|
  | After 10 min of waiting | 22.0% | 5.6 | 12.3 min |
  | Predicted wait over 15 min | **19.0%** | 6.0 | 11.9 min |
  | Difference, same evenings (95% range) | 3.0 points fewer missed (2.0 to 4.0) | 0.5 more (0.1 to 0.9) | about the same |
- **Definitions box** (replaces the "θ" lines, which stated the predictive rule wrongly):
  - Look back (after 10 min): hand over once the request has waited 10 minutes.
  - Look ahead (predicted wait over 15 min): hand over when the van plan's predicted pickup is more than 15 minutes after the request.
- **Scope line** (new, same size as body text): Full normal evenings: 5 vans, 168 requests, 30 evenings, the optimizer. Same rider assumptions as slides 13 to 18. The cap of 11 is 0.85 of what "after 10 min" uses with no cap.
- **Tag line** (next to the EXPLORATORY pill): Comparisons fixed before the runs, after a small pilot was seen · one cap value, one assumption setting · not yet reviewed by the team
- **Takeaway bar:** Under the same cap, predicting the wait still beats waiting for it: 3 points fewer requests missed, for about the same bookings.
- **Source line:** research_notes/m10_results_2026-11-30.md; plan m10_plan_2026-11.md (frozen 30 Nov before any run); idea and cap code: miles_lyft_budget_results.md (MP-1).
- **Speaker notes:** rewritten (codes, intervals, the pilot's 9 points as the origin, cancellation shares, checks, status).

## 2. Slide 20: one line changed
- Grey scope line next to the EXPLORATORY pill: "Addendum (MP-1): personal follow-up, same L5 scale. Not yet reviewed by the team." became "Addendum (MP-1): personal follow-up, small pilot (L5: 2 vans, 28 requests/night, 30 nights). Not yet reviewed by the team." ("Same" no longer holds: slide 19 is now on full evenings.)
- Nothing else on slide 20 changed. The fix-list items for it (the "statistically dominates" overclaim, the title, the codes, moving it to backup) are **not** applied; see `fix_list_miles_v0.5.md` §B if the team wants them.

## 3. Backup B19 (slide 43): decision status
- Title: "Decision status: everything the deck relies on is approved" became "Decision status: what is approved, and what is not yet".
- New last row: "Lyft cap on full evenings (slide 19; D-68) and the weekday-shaped cap on the pilot (slide 20; MP-1)", status **Not yet reviewed** (amber).
- Table font 16 to 15 pt so the new row fits; the sentence below moved down slightly and now ends "…frozen before its runs, except the pilot cap study (slide 20)."
- Notes: one sentence added on D-68 and MP-1.

## Not changed (on purpose)
Slides 1 to 18, 21 to 23, the backup divider and B1 to B18, B20. The fix-list frame items (slide 9 roadmap line, slide 10 banner, slide 21 limits, takeaway 3, B1 codes) are left for the team to decide; the speaking script covers the limits point aloud.

## Script and handbook (same slide numbers)
- `speaking_script.md`: slide 19 narration rewritten for the full-evening numbers; slide 20 opens "Second, back on the small pilot"; one sentence on slide 21 adjusted; presenter reference updated; **Q&A jump table backup numbers corrected** (they still had v0.4's numbers, two too low; B1 is slide 25). About 2,414 words, about 21 min with pauses.
- `slide_explanations.md`: slide 19 section rewritten (setting, table, checks, wording guards, likely questions); slide 20 and 21 status lines and the B19 row adjusted.
- `numbers_check.md` / `check_numbers.py` were not extended to slide 19's new numbers; each number above was copied from `m10_results_2026-11-30.md` and `outputs/sim/m10/comparison_m10.md`.

## Found after v0.6 was built (revalidation, 30 Nov): suggested, not applied
The full check of v0.6 (`revalidation_v0.6_2026-11-30.md`) found no number errors. It found five wording points; they are **not** in the PPTX, so apply them in your copy if the team agrees:
1. **Slide 1:** drop "· draft v0.4" from the date line (stale label).
2. **Slide 19, subtitle and table header:** the cap counts **handovers**, not bookings. Say "capped at 11 Lyft handovers an evening" (subtitle: "If the number of Lyft handovers is capped instead of priced…"). The table shows 9.3 and 10.1 bookings under a cap of 11; riders who give up during the 2-minute ordering lag use a handover without a booking.
3. **Slide 19, scope line:** "Same rider assumptions as slides 13 to 18" → "Same base rider assumptions as slide 13" (slides 16 and 17 move them).
4. **B19 (slide 43), source line:** add D-68 and `miles_lyft_budget_results.md` (MP-1), since the table now has that row.
5. **Slide 20, conclusion line and takeaway bar:** a re-run with paired intervals shows that the shaped cap is **not** better on the main measure (−0.12 points [−0.60, +0.36]). It "dominates" only through a shorter P90 wait (−0.27 min [−0.56, −0.03]). Suggested: "Same bookings and the same share reached; the slowest waits slightly shorter. Pilot only." Drop "statistically dominates" (fix list §B).
