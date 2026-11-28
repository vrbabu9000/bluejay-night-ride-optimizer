# BlueJay Night Ride Optimizer

A simulation study of Johns Hopkins University's **Homewood Blue Jay Night Ride**, an on-demand, shared, curb-to-curb van service dispatched with TransLoc OnDemand, with Lyft as overflow. The study asks which **Lyft transfer rules** serve riders best, and at what cost, under a realistic re-planning dispatcher.

> **Project status (28 Nov 2026): compute done, final reporting.** Final talk Mon 1 Dec 2026.
> - Simulator, dispatchers and Lyft-rule module are built and tested (Phase 4, milestones M0 to M9 done).
> - Every test ran under a plan frozen before its runs; about 2,250 simulation runs in all.
> - The team approved the held-fixed dispatcher (D-51) and the M5 to M9 decisions (D-63 to D-67) on 27 Nov 2026.
> - Final deck (draft v0.4) and final report (draft 4) are written; the talk is not yet rehearsed.
>
> **Everything for the final is in one folder: [final_package_2026-12-01/](final_package_2026-12-01/README.md).** Plans and history: [docs/plans/](docs/plans/README.md).

## What we found (simulated, synthetic evenings built from April 2026 totals)
- **Re-planning beats greedy.** The exact optimizer reaches more ride requests within 20 min than greedy insertion in every tested condition (first hour, 5 vans: 6.35 points more, 95% interval 4.17 to 8.65).
- **Exactness has a computing price.** Normal evenings take minutes; busy evenings take hours, and two speed-ups failed their pre-set bars. Lyft-rule results are for normal evenings only.
- **Predict, don't wait.** Lyft rules that act on the *predicted* wait beat rules that wait for the clock, at 5 vans; with a sixth van every rule matters less (the one confirmatory Lyft test).
- **Robust one assumption at a time, not all at once.** The predicted-wait rules still help when patience, Lyft delay or acceptance is moved alone; with all three worse together the gain nearly vanishes (exploratory).
- **The threshold is a cost dial.** Lower thresholds reach more riders for more Lyft bookings, with diminishing returns; there is no single best value.

Full results: the [final report](docs/report/final/BlueJayNightRide_Final.pdf) and [tests_and_compute.md](docs/presentations/final/tests_and_compute.md).

## Research question
> **Which dispatcher-initiated Lyft transfer rules improve Homewood rider outcomes, under which demand and fleet conditions, and at what resource cost, with the van dispatcher held fixed at a TransLoc-like re-planning baseline?**

**Supporting questions:**
- Does the ranking of rules hold under other dispatchers: no reassignment, greedy, small-instance exact?
- How do demand bursts and vehicle availability over the night change it?
- How do waiting-vs-riding priorities interact with the rule?
- Is it robust to dispatcher lag, Lyft pickup time and rider patience?

This is a question about an **operating policy** Hopkins controls. It is not a claim to beat TransLoc's algorithm. Why the question changed from the original "rolling-horizon MILP vs heuristics" is explained in [research_review.md](docs/technical/research_review.md).

## Approach
1. **Evidence.** JHU shared only **aggregate** April 2026 TransLoc dashboards: daily and hourly counts, wait and ride percentiles, origin/destination heat maps. No trip records. We digitized every chart with error intervals and reconciled the charts against each other: completed rides agree within 0.4% across charts.
2. **Insights.** Ten analysis tasks showed:
   - the service is supply-limited;
   - ~47% of requests are cancelled;
   - the long ride-time tail comes from routing;
   - Lyft carries ~25% of riders and tracks cancellations day by day.
3. **Operations research.** How TransLoc OnDemand, the Hopkins dispatchers and the Lyft overflow work, with every claim graded by source ([transloc_operations.md](docs/technical/transloc_operations.md)).
4. **Synthetic world.** Demand is fitted to the April origin/destination totals (gravity × IPF). Road times come from a pinned local OSRM. Latent rider traits (patience, no-show) are drawn per request, so every policy sees identical riders.
5. **Simulation.** An event-driven referee simulates the night:
   - a TransLoc-like dispatcher (an exact route-selection MILP, solved with HiGHS) re-plans van routes on every event and every 2 minutes, with a convex waiting penalty and a ride-time guardrail; a greedy-insertion dispatcher is the comparison;
   - a separate Lyft-rule module transfers waiting riders;
   - results are compared on paired nights (95% paired bootstrap intervals) as trade-offs of rider outcome against Lyft use ([model_design.md](docs/technical/model_design.md)).
6. **Experiments (M5 to M9).** Optimizer vs greedy, compute limits, the Lyft-rule grid, a sensitivity analysis and exploratory follow-ups, each frozen before it ran ([scenario_methodology.md](docs/technical/scenario_methodology.md) §7, [research_notes/](docs/technical/research_notes/)).

**Every value is labelled** OBSERVED / DERIVED / ASSUMED / SIMULATED, and assumptions are varied rather than hidden ([decision_log.md](docs/technical/decision_log.md)).

## Repository layout
```text
.
├── README.md
├── final_package_2026-12-01/  copies of every final deliverable (deck, report, figures, supporting notes)
├── docs/
│   ├── README.md              documentation index (start here)
│   ├── technical/             methodology, model design, scenario spec, decision log, research notes (M0-M9 results)
│   ├── plans/                 every phase's plan, with versions and change logs
│   ├── presentations/         proposal, midterm and final decks; result figures; status updates
│   ├── report/                midterm and final written reports (LaTeX, ICML style)
│   ├── onboarding/            step-by-step setup for teammates
│   ├── proposal/              written proposal (.docx, .tex)
│   ├── ai_use_log.md          AI-use disclosure log (course policy)
│   └── evidence/              digitized-chart briefs (gitignored: restricted)
├── src/
│   ├── evidence/              chart and map digitizers, georeferencing
│   ├── insights/              analysis tasks T1-T10
│   ├── scenario/              locations, demand model, scenario generators (L1-L6), travel-time client
│   ├── sim/                   event engine, optimizer and greedy dispatchers, Lyft rules, experiment runners m5-m9
│   └── demo/                  early folium routing demo
├── infra/osrm/                local OSRM build script, docker-compose, validation
├── tests/                     scenario, engine, dispatcher and experiment tests
└── data/, outputs/            local data and results (gitignored)
```

## Getting started
Requirements: Python 3.10+, plus Docker Desktop if you need the local router.

Create a virtual environment and install the dependencies:
```bash
python3 -m venv .venv
```
```bash
.venv/bin/pip install -r requirements.txt
```
Run the tests (322 passed on 26 Nov 2026):
```bash
.venv/bin/python -m pytest tests -q
```

**Data is not in the repository.** `data/` and `docs/evidence/` are gitignored, because they derive from a restricted JHU PDF. Ask the team for the data folder.
- The tests and the scenario code need `data/processed/`.
- **Simulations need only the travel-time matrix file**, not the routing server.
- Step-by-step setup, including a first simulation: [docs/onboarding/](docs/onboarding/README.md).

**Local routing server (optional):** only for computing new travel times. Build and run instructions, portability limits and validation are in [osrm_local.md](docs/technical/osrm_local.md). It is tested on Apple Silicon only; copy map data only between machines of the same architecture.

## Documentation
The full index is [docs/README.md](docs/README.md). Key documents:

| Document | What it is |
|---|---|
| [final_package_2026-12-01/](final_package_2026-12-01/README.md) | Final deck, report, figures and supporting notes in one place |
| [scenario_methodology.md](docs/technical/scenario_methodology.md) | **Start here for the design and results:** how evenings are built, the simulator contract, M0 to M9 (v1.9); PDF companion in `methodology_pdf/` |
| [tests_and_compute.md](docs/presentations/final/tests_and_compute.md) | Each test (assumed, varied, showed) and the computing-time story |
| [model_design.md](docs/technical/model_design.md) | Mathematical formulation, algorithms, Lyft rules, architecture |
| [scenario_spec.md](docs/technical/scenario_spec.md) | Scenario specification and simulator build contract (§17) |
| [decision_log.md](docs/technical/decision_log.md) | Every decision (D-01 to D-67), status changes, open proposals |
| [research_review.md](docs/technical/research_review.md) | Critical review: framing, research questions, scope, assumption audit, calibration limits |
| [transloc_operations.md](docs/technical/transloc_operations.md) | How TransLoc and the Hopkins Night Ride operate (graded evidence) |

## Data, privacy and boundaries
This repository must not contain:
- rider names or university identifiers;
- phone numbers or email addresses from trip records;
- driver identities;
- exact residential addresses;
- raw restricted operational data;
- credentials, API keys, or private TransLoc endpoints.

**What may appear publicly:** aggregate statistics and de-identified maps only.

**What the project is not:** this is a retrospective decision-support study. It does not control live vehicles, does not modify TransLoc, and makes no deployment claims.

## Roadmap
- [x] Select the Homewood Blue Jay Night Ride use case; submit the proposal
- [x] Digitize and reconcile the April 2026 dashboards (gate G1 passed)
- [x] Insight tasks T1-T10
- [x] Research TransLoc and Hopkins operations; critical review of the research direction
- [x] Local OSRM travel-time matrix and road routes
- [x] Agree the scenario specification (20 Oct); generate L1-L5 (20 Oct) and L6 (10 Nov)
- [x] Build the event simulator, dispatchers and Lyft module; pass hand-checked validation (M0-M3, 22 Oct)
- [x] Mid-semester presentation and written report
- [x] Optimizer vs greedy and compute limits (M5, 10-21 Nov); full evenings (M6, 21 Nov)
- [x] Lyft-rule experiments (M7, 24 Nov), sensitivity (M8, 26 Nov), follow-ups (M9, 27 Nov)
- [x] Team approval of D-51 and D-63 to D-67 (27 Nov)
- [ ] Final presentation (1 Dec): rehearse; team read-through of the deck and report
- [ ] Not done, and stated as limits: calibration to April, busy full evenings, a cost comparison of vans against Lyft

## Team
**Team FourSight:** Irfan Setiadi, Miles Zhou, Youzhi Zhang, Vignesh Rajesh Babu.

EN.553.602 Research and Design in Mathematics: Data Mining, Johns Hopkins University, Fall 2026. Instructor: Prof. Anthony J. Kearsley.

## Relationship to prior work
[VehiPathOptimizer](https://github.com/vrbabu9000/VehiPathOptimizer) is an earlier static capacitated vehicle-routing project by Vignesh Rajesh Babu (OR-Tools, OSRM, Folium). This project adds:
- paired pickups and drop-offs;
- dynamic requests;
- vehicles with riders on board;
- a re-planning dispatcher;
- outsourced overflow.

## Selected references
- Cordeau, J.-F. (2006). [A branch-and-cut algorithm for the dial-a-ride problem](https://doi.org/10.1287/opre.1060.0283). *Operations Research* 54(3), 573–586.
- Cordeau, J.-F., & Laporte, G. (2007). [The dial-a-ride problem: models and algorithms](https://doi.org/10.1007/s10479-007-0170-8). *Annals of Operations Research* 153, 29–46.
- Alonso-Mora, J., Samaranayake, S., Wallar, A., Frazzoli, E., & Rus, D. (2017). [On-demand high-capacity ride-sharing via dynamic trip-vehicle assignment](https://doi.org/10.1073/pnas.1611675114). *PNAS* 114(3), 462–467.
- Gaul, D., Klamroth, K., & Stiglmayr, M. (2021). [Solving the dynamic dial-a-ride problem using a rolling-horizon event-based graph](https://doi.org/10.4230/OASIcs.ATMOS.2021.8). *ATMOS 2021*.
- Johns Hopkins Facilities & Real Estate, [Shuttle Services](https://jhfre.jhu.edu/ts/transportation/shuttle-services/).

The full source lists, with access levels, are in [docs/technical/research_notes/](docs/technical/research_notes/).

## AI-use disclosure
Anthropic Claude Code has been used since September 2026 to:
- organise materials;
- digitize charts;
- research sources;
- draft code, documentation, figures, the decks and the reports.

Every Claude Code use is logged with its purpose, how the output was used, and how it was verified, in [docs/ai_use_log.md](docs/ai_use_log.md), as the course syllabus requires. Whether another tool (OpenAI Codex) was used by a team member is not yet confirmed and is not claimed here. The team is responsible for verifying all citations, equations, assumptions, code and conclusions.

## License
**Code:** MIT, see [LICENSE](LICENSE).

**Data and derived data:** not covered by the license. The JHU operational data and anything derived from it may not be redistributed; they stay outside the repository. Map data is © OpenStreetMap contributors (ODbL).
