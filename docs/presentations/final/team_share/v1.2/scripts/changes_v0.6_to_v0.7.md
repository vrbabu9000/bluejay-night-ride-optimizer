# What changed from v0.6 to v0.7 (30 Nov 2026)

**In one paragraph.** v0.7 is the team's redesigned deck (restyled by a teammate from v0.5) with two sets of fixes applied: the v0.6 changes, which the redesign did not have yet because it started from v0.5, and the five wording fixes from the v0.6 revalidation. The redesign's look, layout and slide order are kept. Every number on every slide was compared with v0.6. The only differences are the intended edits below, page labels, and items the redesign draws as pictures or equations (for example the optimizer formula on slide 7 and the roadmap icons on slide 9). Text was edited inside the teammate's own text boxes and tables, so their fonts and colours are unchanged.

Files: `BlueJay_Final_v0.7.pptx`, preview `BlueJay_Final_v0.7_preview.pdf` (rendered with LibreOffice), edit script `make_deck_v0.7.py` (input: the teammate's file, SHA-256 `378448528bc2cb59…`, not kept in the repo).

## Slide numbers in v0.7
The redesign opens with four slides (logo, team, artwork, cover title) before slide 1. Positions in PowerPoint are therefore:

| What | Number printed on the slide | Position in PowerPoint |
|---|---|---|
| Opening (logo, team, artwork, cover) | none | 1 to 4 |
| Slide 1 ("When…", the two questions) | none | 5 |
| Core slides 2 to 23 | 2 to 23 | 6 to 27 |
| Backup divider | none | 28 |
| Backups B1 to B20 | B1 to B20 | 29 to 48 |

The script and handbook use the printed numbers (1 to 23). The Q&A jump table and the divider use positions, because that is what you type in slide show.

## 1. Changes carried over from v0.6 (the redesign did not have them)
- **Slide 19 (position 23), Lyft cap.** Pilot numbers replaced by the full-evening re-run (M10), keeping the redesign's table:

  | Strategy | Rule, capped at 11 | Lyft bookings per 100 | Not reached in 20 min | P90 wait |
  |---|---|---|---|---|
  | Wait, then send | After 10 min of waiting | 5.6 | 22.0% | 12.3 min |
  | Predict, then send | Predicted wait over 15 min | 6.0 | 19.0% | 11.9 min |
  | Difference (95% range) | Same evenings, paired | +0.5 (0.1 to 0.9) | 3.0 points fewer (2.0 to 4.0) | about the same |

  - The old third row ("Predict, pace the threshold") was not re-run. It is now the difference row, and its pacing icon was removed.
  - The definitions box no longer uses θ. It now reads: Look back (after 10 min of waiting), Look ahead (predicted pickup over 15 min after the request), Setting (5 vans, 30 full normal evenings; base rider assumptions, as on slide 13).
  - Changed the subtitle, the grey line by the EXPLORATORY pill, the takeaway and the source line (§2 gives the exact wording).
- **Slide 20 (position 24):** the pill line says "small pilot (L5: 2 vans, 28 requests/night, 30 nights)", not "same L5 scale".
- **B19 (position 47):**
  - New title: "Decision status: what is approved, and what is not yet".
  - New last row: D-68 and MP-1, "Not yet reviewed", in amber.
  - The sentence ends "…except the pilot cap study (slide 20)".

## 2. The five revalidation fixes (`revalidation_v0.6_2026-11-30.md` §4)
1. **Title "draft v0.4":** not present in the redesign; nothing to do.
2. **Slide 19, handovers not bookings:**
   - Subtitle: "If the number of Lyft handovers is capped instead of priced, which rule should spend the cap? Both rules get the same cap: 11 an evening, 0.85 of what "after 10 min" uses with no cap."
   - Column header: "Rule, capped at 11". "Handovers" did not fit, and the subtitle carries it.
3. **Slide 19, setting:** "base rider assumptions, as on slide 13" (in the definitions box).
4. **B19, source line:** "…D-60 to D-68; miles_lyft_budget_results.md (MP-1)."
5. **Slide 20, overclaim removed:**
   - Line under the table: "Same bookings and share reached; only the slowest waits are shorter (P90 −0.27 min). Typical wait about the same."
   - Takeaway: "Same total Lyft, shaped by weekday: same bookings and share reached, slightly shorter slowest waits."

Slide 19's takeaway now reads: "Same cap: predicting the wait still beats waiting for it, 3 points fewer requests missed, about the same bookings."

## 3. Navigation and page labels
- **Backup divider (position 28):**
  - "Type 20 to return to the takeaways" became "Type 26".
  - The positions next to B1 to B20 were 23 to 42 (the v0.4 numbers). They are now 29 to 48.
- **Printed page labels fixed:**
  - Slide 6 (two ways to dispatch) said 4.
  - The limits, takeaways and closing slides said 19, 20 and 21 (v0.4 numbers). They now say 21, 22 and 23.
- Slides 2 and 10 have no printed number in the redesign. Left as designed.

## 4. Speaker notes
- The redesign's notes were from v0.4: they pointed to the wrong script sections, and 7 slides had none. Every slide from position 5 on now carries v0.6's notes, matched by slide.
- These notes have extra fixes:
  - **Slide 19:** "handovers"; why 11 handovers gives 9.3 and 10.1 bookings.
  - **Slide 20:** the paired re-run intervals, and "do not say statistically dominates".
  - **Slide 1:** the "draft title" line dropped.
  - **Divider:** how to type positions.
  - **B19:** D-68.

## 5. Script and handbook
- **`speaking_script.md`:**
  - Header updated for v0.7, with the numbering above.
  - Q&A jump table positions are +4 (B1 = 29 … B20 = 48), and "Type 26" returns to the takeaways.
  - Slide 19 says "Lyft handovers".
  - Slide 20 no longer quotes the removed "statistically dominates".
- **`slide_explanations.md`:**
  - Header updated for v0.7.
  - Slide 19's purpose says "handovers", and its setting line notes the v0.7 wording.
  - Slide 20's wording guard and its "primary measure" question now match the new slide text.
  - Slide 23 points to the divider at position 28.

## Left for the team (not changed)
- **Team slide (position 2):** the course reads "En.553.602". v0.6 and the reports say "EN.553.402/602" (Miles is an undergraduate, so 402 applies). Your call.
- **Slide 20 title** "Shape the budget, don't flatten it" is stronger than the result (same share reached). The fix list (`fix_list_miles_v0.5.md` §B) also suggests moving slide 20 to backup. Your call.
- **Slide 20 header** "Shaped (Month90)" is cut off in the LibreOffice preview. Check it in PowerPoint.
- **Slide 7 (position 11):** two shapes share one internal id (present in the teammate's file). PowerPoint opens it; no action unless PowerPoint offers a repair.
