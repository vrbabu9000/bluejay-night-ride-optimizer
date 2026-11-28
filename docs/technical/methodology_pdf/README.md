# Scenario methodology companion (PDF)

A readable explanation of how a simulated Night Ride evening is built, what the simulator must do, and how the van dispatcher scores plans. It is an **explanatory companion** to `scenario_methodology.md`, `scenario_spec.md` (§17), `model_design.md` and `decision_log.md`. It adds no rule, number or decision; where the sources disagree it lists the point in `CONFLICTS.md` instead of resolving it.

**Status:** companion for `scenario_methodology.md` **v1.9** (27 Nov 2026). Section 7 reports the verified M0–M3 status, the approved decision criteria and the L5 paired-interval rehearsal (tables re-derived from saved outputs), and the M4–M9 results (the L6 nights, C against greedy G and the C-F / C-S6 variants, one timed full evening, the Lyft-rule grid, the sensitivity analysis, and the exploratory M9 follow-ups: the rules under G, all three assumptions worse at once, and a threshold sweep), quoted from the dated result notes in `research_notes/` (`SOURCES.md`). It ends with where the study stands and the items still open; the D-51 confirmation and D-63 to D-67 are shown as approved on 27 Nov 2026.

**Archive:** superseded builds are kept in `archive/` as `BlueJay_Scenario_Methodology_methodology-v{X}_{date}.pdf`, named after the methodology version they reflect (the same convention as `docs/technical/archive/`).

## Files

| File | What it is |
|---|---|
| `BlueJay_Scenario_Methodology.pdf` | The built document |
| `methodology.tex` | LaTeX source (XeLaTeX) |
| `make_figures.py` | Draws the eight figures into `figures/` with matplotlib (no simulation output) |
| `figures/*.pdf` | Generated figures |
| `build.sh` | Rebuilds figures and PDF |
| `SOURCES.md` | Source documents, versions and SHA-256 fingerprints |
| `CONFLICTS.md` | Conflicts and gaps found between the sources, and where the authoritative documents settled them |
| `_build/` | Created by `build.sh` for LaTeX intermediates; not kept (delete after building) |

## Rebuild

```bash
docs/technical/methodology_pdf/build.sh
```

Requirements: XeLaTeX from TinyTeX (`~/Library/TinyTeX/bin/universal-darwin/xelatex`, or set `XELATEX=`), and the project Python (`.venv/bin/python`, or set `PY=`) with matplotlib. The build runs three LaTeX passes (for the contents and cross-references) and prints any overfull-box warnings. To rebuild only the PDF without redrawing the figures (they come out identical, with new timestamps), run the three `xelatex` passes from `build.sh` by hand; the v1.9 build was made that way.

Fonts: Charter, STIX Two Math, Helvetica Neue and Menlo (macOS system fonts); the source falls back to Latin Modern elsewhere. Figures use Arial.

## Conventions in the PDF

- Statement kinds: **ASSUMED** (input rule we chose), **DESIGNED CHECK** (L1–L4 hand-checks and the L6 build checks), **SIMULATED** (outcomes only the simulation produces), plus **APRIL EVIDENCE** and **DERIVED** for dashboard numbers and arithmetic on them.
- Approval status: accepted / provisional / proposed, not approved / open, following the decision log.
