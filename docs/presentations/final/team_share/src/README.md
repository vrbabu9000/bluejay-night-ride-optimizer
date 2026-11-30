# Final-presentation team pack: authoring source

This folder holds the source of the team-facing pack in `../v1.1/` (30 Nov: deck v0.6, script and handbook v0.6, report draft 5, plus a `scripts/` folder with the Markdown script, handbook and the v0.5-to-v0.6 change list; `../v1.0/`, 29 Nov, is kept). It uses the same scheme as the midterm pack (`docs/presentations/midterm/team_share/`). Teammates use only the files in `../v1.1/`; nothing here needs to be shared.

## What is in `../v1.0/`
| File | What it is |
|---|---|
| `00_Start_Here.pdf` | Story, team and slides, open team actions, folder contents, study order |
| `01_Team_Presentation_Guide.pdf` | Presenters and handoffs, Q&A navigation, plain-language reference, key numbers, what everyone must explain, the verification activities, notes for restyling, and every slide's narration and preparation notes |
| `02_Final_Presentation.pdf` | The deck v0.5 rendered by LibreOffice (fonts may differ slightly from PowerPoint) |
| `03_Scenario_Methodology_v1.9.pdf` | Methodology companion v1.9, unchanged copy |
| `04_Final_Report.pdf` | Final report draft 4, unchanged copy |
| `05_Tests_and_Compute.pdf` | `../../tests_and_compute.md` rendered to PDF (landscape) |
| `presenter_briefs/` | One brief per presenter: Irfan Setiadi (P1), Youzhi Zhang (P2), Vignesh Rajesh Babu (P3), Miles Zhou (P4) |
| `designer_copy/` | The editable v0.5 PowerPoint, unchanged copy |

## Rebuild (from the repository root)
```
.venv/bin/python docs/presentations/final/team_share/src/build_pack.py
```
Requirements:
- XeLaTeX from TinyTeX (`~/Library/TinyTeX/bin/universal-darwin/xelatex`, or set `XELATEX=`);
- LibreOffice (`soffice`, or set `SOFFICE=`) to render the deck PDF;
- the macOS fonts Arial, Helvetica Neue and Menlo.

The deck is read from `../../deck/BlueJay_Final_draft_v0.5_lyft_addendum.pptx`. Before that file is pulled, set `DECK_PPTX=<path>` to a byte-identical copy (the 29 Nov build used the copy in Downloads; MD5 `f2a7c84340863d1c6db0fd28174e1580`, the same as the file in Miles's commit `9363c29`).

LaTeX intermediates and the rendered deck go to `../_build/`; delete it after a build (not for git).

## Single content source
`build_pack.py` generates the guide, the four briefs and *Start here* from the same inputs, so the narration never diverges between documents:
- **Narration, context and transitions:** `../../deck/speaking_script.md` (v0.5, presenters named).
- **Preparation notes and likely questions:** `../../deck/slide_explanations.md` (v0.5). Its repository links are dropped; each slide gets page references into the methodology PDF (none for slides 19 and 20, which postdate methodology v1.9).
- **Pack-specific content:** `content.py`: presenter assignments and handoffs, methodology page map, Q&A ownership and backup list, shared-understanding points, terms and key numbers, the four verification activities with reference answers, open team actions, notes for restyling.

## Verification activities (reference answers checked against the project files)
| Presenter | Activity | Checked against |
|---|---|---|
| Irfan Setiadi | Hourly counts 64 / 50 / 54 and 83 / 66 / 70 by largest remainder | `research_notes/m4_l6_build_2026-11-10.md`, Checks 1 |
| Youzhi Zhang | Which of the five rules fires, at a recorded and a designed moment | the midterm's verified L4 R011 example (`outputs/sim/L4_R3-2/`); rule definitions in methodology §4.5 |
| Vignesh Rajesh Babu | Reading the greedy check (sign flip, bookings per evening, not a break-even) | `research_notes/m9_results_2026-11-27.md` §2a, §2c |
| Miles Zhou | Weekday caps of the month split (denominator 10,821, caps 2 / 3 / 4, 8 nights differ) | `src/sim/miles_lyft_budget.py` (`month_budget_for_night`), `research_notes/miles_lyft_budget_results.md` Phase 5 |

## Conventions
- **Methodology pages:** references use printed page numbers; links open the physical page (printed + 1).
- **Verification records:** every record starts as "Awaiting human completion". Never pre-fill names, dates or results.
- **Build warnings (29 Nov):** no missing glyphs. One small overflow in the guide (the long file name in the restyling section); slide 9's chain table is printed small so it fits its page. The tests PDF has slight overflows where long file names sit in its Sources column.
