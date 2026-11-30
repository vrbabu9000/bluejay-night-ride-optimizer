# Final presentation materials (talk Mon 1 Dec 2026)

Working folder for the final talk. **Team prep pack (30 Nov, same scheme as the midterm): [`team_share/v1.1/`](team_share/v1.1/)** (deck v0.6, scripts, report draft 5; v1.0 of 29 Nov kept), built from the script and handbook by [`team_share/src/`](team_share/src/README.md); start with `00_Start_Here.pdf`. An earlier copy of the deliverables (deck v0.4) is in [`final_package_2026-12-01/`](../../../final_package_2026-12-01/README.md).

| Path | What it is |
|---|---|
| [`deck/`](deck/README.md) | The deck (v0.6, 30 Nov: v0.5 with slide 19 on full evenings from M10; 23 core slides, backups B1 to B20 on 25 to 44), speaking script and Q&A handbook (v0.6, presenters named), number check (v0.4), reviews (including the v0.5-to-v0.6 change list), earlier drafts |
| [`team_share/`](team_share/src/README.md) | Team preparation pack: start-here, guide, deck PDF, methodology, report, tests and compute, four presenter briefs with verification activities, designer copy |
| [`tests_and_compute.md`](tests_and_compute.md) | Single source for the talk and report: each test (assumed, varied, showed, kind), the assumptions we could not calibrate, compute per test, what was painful, failed checks |
| [`figure_notes.md`](figure_notes.md) | What each result figure shows, with its numbers and sign convention |
| [`design_decisions.md`](design_decisions.md) | Why each design choice was made |
| [`figures/`](figures/) | Result figures A to H (PNG and SVG) |
| [`make_result_figures.py`](make_result_figures.py) | Draws the figures from saved outputs (`outputs/sim/m5`, `m7`, `m8`, `m9`); asserts every plotted value against the result notes |

## The figures
| Figure | Shows | Used on slide |
|---|---|---|
| A `fig_a_gap_by_condition` | Optimizer minus greedy, by fleet and load (positive = optimizer reaches more) | 11 |
| B `fig_b_every_night` | The same comparison night by night | B6 |
| C `fig_c_speed_vs_riders` | Computing time against riders reached for the optimizer and its two speed-ups | 12 |
| D `fig_d_lyft_rules` | Lyft rules: requests not reached against Lyft bookings, 5 and 6 vans (lower is better) | 13 |
| E `fig_e_sensitivity` | Each rule's gain over vans only, one assumption moved at a time | 16 |
| F `fig_f_greedy_vs_optimizer` | Lyft rules under greedy vs the optimizer alone | 14 |
| G `fig_g_all_at_once` | Each rule's gain at base, impatient riders only, and all three assumptions worse | 17 |
| H `fig_h_thresholds` | Threshold sweep of the predicted-wait rules (29 evenings) | 18 |

**One sign convention.** Differences are drawn as "more requests reached" (positive = better); levels carry a "lower is better" cue.

## Rebuild (from the repository root)
```bash
.venv/bin/python docs/presentations/final/make_result_figures.py
```
Pass figure letters (for example `F G H`) to redraw only those. Then rebuild the deck as in [`deck/README.md`](deck/README.md).
