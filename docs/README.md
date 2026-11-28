# Documentation index

Start with the project [README](../README.md). This index lists every document, grouped by purpose. **Status** says whether a document is current, a draft, or kept for the record. Updated 28 Nov 2026.

## Where we are
| Document | Status | What it is |
|---|---|---|
| [../final_package_2026-12-01/](../final_package_2026-12-01/README.md) | **Current (28 Nov)** | Copies of every final deliverable in one folder: deck v0.4, speaking script, Q&A handbook, report draft 4, figures A to H, supporting notes |
| [plans/README.md](plans/README.md) | Current | Every phase's plan, with archived versions and change logs. Phase 4 (v2) is done through M9; reporting under way |
| [plans/phase4/log.md](plans/phase4/log.md) | Current | Day-by-day history of the simulator, every run and every reporting round |

## Final presentation and report (1 Dec 2026)
| Document | Status | What it is |
|---|---|---|
| [presentations/final/deck/](presentations/final/deck/README.md) | Draft v0.4 (28 Nov) | Final deck (21 core slides, backups B1 to B20), speaking script, Q&A handbook, number check, review round 2 |
| [report/final/](report/final/README.md) | Draft 4 (28 Nov) | Final written report (21 pages, ICML style), sources map, reviews, earlier drafts |
| [presentations/final/tests_and_compute.md](presentations/final/tests_and_compute.md) | Current (28 Nov) | Each test (assumed, varied, showed), the assumptions we could not calibrate, compute per test, failed checks |
| [presentations/final/figure_notes.md](presentations/final/figure_notes.md) | Current (28 Nov) | What each result figure A to H shows, with its numbers; drawn by `make_result_figures.py` into `figures/` |
| [presentations/final/design_decisions.md](presentations/final/design_decisions.md) | Current | Why each design choice was made, for the talk and Q&A |
| [presentations/status/](presentations/status/) | 27 Nov is current | Status-update PDFs for the instructor (17, 26 and 27 Nov) and their builders (older builders archived by date) |

## Research and design
| Document | Status | What it is |
|---|---|---|
| [technical/scenario_methodology.md](technical/scenario_methodology.md) | **Current (v1.9, 27 Nov)** | **Start here for the design and results:** how the evenings were built from April aggregates, the objective, the build contract, every milestone M0 to M9 (§7 to §7i), what is still open. v1.0 to v1.8 in `technical/archive/` |
| [technical/methodology_pdf/](technical/methodology_pdf/README.md) | Current (for v1.9, 68 pages) | Explanatory companion PDF of the methodology; not authoritative |
| [technical/research_notes/](technical/research_notes/) | Working notes, dated | Every plan, preregistration, run record and result note for M4 to M9, plus the October literature, operations and design reviews |
| [technical/model_design.md](technical/model_design.md) | Draft (v0.6, 10 Nov) | The mathematics: dynamic dial-a-ride with rolling-horizon re-planning, the convex waiting penalty, the ride guardrail, the optimizer C and greedy G (§6.1), the Lyft module, metrics |
| [technical/scenario_spec.md](technical/scenario_spec.md) | Approved scope; v0.9 (10 Nov) is the build contract | Scenario inputs vs policies vs outcomes, Lyft rules, the L1 to L7 ladder, schemas, seeds, validation; §17 simulator build rules |
| [technical/preregistration_v2.md](technical/preregistration_v2.md) | **Frozen 24 Nov** (criteria approved 10 Nov) | Metrics, decision rules and hypotheses used by M7; later changes are dated amendments |
| [technical/research_review.md](technical/research_review.md) | Kept (v1.0, 12 Oct) | Critical review of the research direction: evidence, questions, Homewood scope, the assumption audit, calibration limits |
| [technical/transloc_operations.md](technical/transloc_operations.md) | Current (v1.1) | How TransLoc OnDemand, the Hopkins dispatchers and the Lyft overflow operate; peer campuses; assumptions register |
| [technical/compute_feasibility.md](technical/compute_feasibility.md) | Superseded (v0.1, 12 Oct) | Pre-benchmark estimates. Measured compute is in `research_notes/m5a_compute_2026-11-10.md`, `compute_constraints_2026-11-18.md` and `presentations/final/tests_and_compute.md` §3 |

## Decisions and configuration
| Document | Status | What it is |
|---|---|---|
| [technical/decision_log.md](technical/decision_log.md) | Current | Every decision that sets a number or rule (D-01 to D-67; D-51 confirmation and D-63 to D-67 approved 27 Nov), status changes, open proposals P-01 to P-13 |
| [technical/team_config.v2.json](technical/team_config.v2.json) | Current (v2.1) | Parameter values with evidence labels. Its `simultaneous_event_order` is superseded by `scenario_spec.md` §17.3 |
| [ai_use_log.md](ai_use_log.md) | Current | AI-use disclosure (tool, purpose, how used, how verified), as the syllabus requires. Codex use by a teammate is unconfirmed |

## Setup and infrastructure
| Document | Status | What it is |
|---|---|---|
| [onboarding/](onboarding/README.md) | Current (18 Nov) | Step-by-step setup for teammates: prerequisites, data, first simulation, optional OSRM |
| [technical/osrm_local.md](technical/osrm_local.md) | Current | How to build, run, validate and update the local OSRM routing server; portability limits |
| [plans/osrm/](plans/osrm/) | Complete | The OSRM workstream's plan, agent prompts and log |

## Team guide and diagrams
| Document | Status | What it is |
|---|---|---|
| Team Technical Guide (`technical/build_team_guide.py`, PDF in `output/pdf/`) | v2.2 (1 Oct), not updated | The early plan-of-record guide. It predates the 12 Oct review and the simulator; the methodology (v1.9) replaced it as the design record. Versioning rule in [technical/guide_changelog.md](technical/guide_changelog.md); snapshots in [technical/guide_history/](technical/guide_history/README.md) |
| [technical/architecture/](technical/architecture/README.md) | Outdated (kept) | The early draw.io simulator diagrams and project map. Not redrawn; the current architecture is in model_design.md §8 and the methodology |

## Midterm (Oct and Nov 2026)
- [presentations/midterm/](presentations/midterm/README.md): midterm deck drafts; **v0.4** (`v0.4/`) is the deck that was presented.
- [report/midterm/](report/midterm/README.md): mid-semester written report (2 Nov) and its review.

## Proposal stage (Sep 2026)
- [proposal/](proposal/): written proposal (.docx, .tex).
- [presentations/](presentations/): proposal deck, speaker notes and slide overlay. These describe the original plan (trip-level replay, a greedy-vs-MILP question), which was revised after the data arrived as aggregates only.

## Kept for the record (paused, not current)
| Document | Why it is kept |
|---|---|
| [technical/scenario_contract.md](technical/scenario_contract.md) | The Phase 3 v1 scenario contract (5 vans, 30 requests, no Lyft). Superseded by scenario_spec.md |
| [technical/preregistration.md](technical/preregistration.md) | The v1 pre-registration. Replaced by `preregistration_v2.md` |
| [plans/master/plan_v2_2026-09-29.md](plans/master/plan_v2_2026-09-29.md) | The master plan Phases 0 to 2 were executed from |

## Restricted (not in git)
`evidence/` holds the chart briefs, insight briefs, the reconciliation ledger, the data-quality scorecard and source snapshots. It derives from the restricted JHU PDF, so it is gitignored. Ask the team.
