"""Team-pack content for the final presentation that is not already in the v0.7 script and handbook.

Everything here is LaTeX (XeLaTeX). The slide narration, transitions, context and preparation notes are read from
docs/presentations/final/deck/speaking_script.md and slide_explanations.md by build_pack.py, so the shared guide
and the four presenter briefs always use the same words. Same scheme as the midterm pack
(docs/presentations/midterm/team_share/src/content.py).
"""

PACK_VERSION = "v1.2"
PACK_DATE = "30 November 2026"
TALK_DATE = "Monday 1 December 2026"
DECK_VERSION = "v0.7 (the team's redesign, with slide 19 on full evenings and the revalidation fixes)"
DECK_PPTX = "BlueJay_Final_v0.7.pptx"
NCORE = 23                      # core slides, numbered 1 to 23 as printed on the slides
NDIVIDER = 24                   # v0.6 numbering of the divider; backups B1 to B20 are 25 to 44 in v0.6 numbering
OPENING = 4                     # v0.7: logo, team, artwork and cover slides come before slide 1


def pos(n):
    """Position in the v0.7 PowerPoint (= page of its PDF) of slide n in v0.6 numbering (core 1-23, divider 24, backups 25-44)."""
    return OPENING + 1 if n == 1 else n + OPENING


POSITIONS = "48 slides: 4 opening slides, core slides 1 to 23 at positions 5 to 27, backup divider at 28, backups B1 to B20 at 29 to 48"
TARGET = "18 to 20 minutes"

METH_VERSION = "v1.9"
METH_FILE = "03_Scenario_Methodology_v1.9.pdf"
GUIDE_FILE = "01_Team_Presentation_Guide.pdf"
DECK_FILE = "02_Final_Presentation.pdf"
REPORT_FILE = "04_Final_Report.pdf"
TESTS_FILE = "05_Tests_and_Compute.pdf"

STORY = (r"Night Ride's dispatcher can hand a waiting rider to Lyft, and we asked which rule for doing so reaches the "
         r"most requests within 20 minutes, and for how many Lyft bookings. April's data are totals only, so we built "
         r"synthetic evenings that match them and assumed what they cannot tell us (patience, Lyft delay, acceptance). "
         r"First we settled the van dispatcher: an exact re-planning optimizer reached more requests than greedy "
         r"insertion, but was too slow for busy evenings. Holding it fixed, rules that act on the predicted wait beat "
         r"rules that wait for time to pass, also under greedy. The finding holds one assumption at a time; with all "
         r"three assumptions worse at once, the Lyft gain nearly vanishes. Everything is a statement about our model.")

# name, file stem, first slide, last slide, responsibility, role note
PRESENTERS = [
    ("Irfan Setiadi", "Irfan_Setiadi", 1, 5,
     "The problem, the two questions and the measure, how the evenings were built, the behaviour we assumed",
     "P1, opening presenter"),
    ("Youzhi Zhang", "Youzhi_Zhang", 6, 10,
     "The two dispatchers, the optimizer's core, the five Lyft rules, the roadmap, how we judge better",
     "P2, presenter"),
    ("Vignesh Rajesh Babu", "Vignesh_Rajesh_Babu", 11, 14,
     "Optimizer vs greedy, the computing price, the main Lyft-rule result, the greedy check",
     "P3, presenter"),
    ("Miles Zhou", "Miles_Zhou", 15, 23,
     "The assumptions moved (one at a time, all at once, thresholds), the Lyft-budget follow-up, limits, takeaways",
     "P4, closing presenter"),
]

# Handoff sentences: the script's own handoff transitions (the incoming presenter's name is already in them).
HANDOFFS = {
    5: ("Irfan Setiadi", "Youzhi Zhang", "Youzhi will show the two ways we dispatch the vans."),
    10: ("Youzhi Zhang", "Vignesh Rajesh Babu", "Vignesh will show what came out, starting with question one."),
    14: ("Vignesh Rajesh Babu", "Miles Zhou", "Miles turns to what we could not measure."),
}

# Methodology PDF (v1.9) references per slide: (section, title, printed page). Physical page = printed page + 1.
METH = {
    1: [("1.1", "The question", 7)],
    2: [("1.3", "System boundaries", 7), ("4.6", "Transfers and the Lyft service", 24)],
    3: [("1.1", "The question", 7), ("1.5", "How results will be judged", 10), ("5.6", "The dispatchers and the held-fixed choice", 33)],
    4: [("3.1", "Volume: how many requests", 13), ("3.2", "Hourly timing", 15), ("3.10", "Patterns, seeds and pairing", 21), ("7.10", "M4: the L6 nights", 46)],
    5: [("3.5", "Parties", 17), ("3.7", "Patience", 18), ("3.9", "Lyft: what happens after a transfer", 20)],
    6: [("5.1", "The idea in words", 27), ("5.6", "The dispatchers and the held-fixed choice", 33)],
    7: [("5.2", "What a ``good'' plan means", 28), ("5.3", "The route-selection model", 30), ("5.5", "What ``optimal'' means here", 32)],
    8: [("4.5", "The Lyft rule pass", 23), ("4.6", "Transfers and the Lyft service", 24), ("6.2", "The transfer path", 35)],
    9: [("7.11", "M5", 46), ("7.13", "M7", 48), ("7.15", "M9", 50)],
    10: [("1.5", "How results will be judged", 10), ("3.10", "Patterns, seeds and pairing", 21), ("7.9", "Decision criteria and the paired-interval rehearsal", 44)],
    11: [("7.11", "M5: C against a greedy baseline", 46)],
    12: [("7.11", "M5: two faster versions of C", 46), ("7.12", "M6: one full base evening, timed", 48)],
    13: [("7.13", "M7: the Lyft-rule grid", 48)],
    14: [("7.15", "M9: three exploratory follow-ups", 50)],
    15: [("3.7", "Patience", 18), ("3.9", "Lyft", 20), ("7.14", "M8: sensitivity", 49)],
    16: [("7.14", "M8: sensitivity", 49)],
    17: [("7.15", "M9: three exploratory follow-ups", 50)],
    18: [("7.15", "M9: three exploratory follow-ups", 50)],
    19: [],
    20: [],
    21: [("7.18", "Limitations to keep in view", 54)],
    22: [("7.19", "Where the study stands", 55)],
    23: [],
}
METH_NONE = {19: "not in the methodology (M10, after v1.9; results note m10\\_results\\_2026-11-30.md); see the handbook notes above",
             20: "not in the methodology (Miles's follow-up, after v1.9); see the handbook notes above"}

BACKUPS = [
    (25, "B1", "Plain names and the codes in our files"), (26, "B2", "How the optimizer chooses (route-selection MILP)"),
    (27, "B3", "The chain of tests in full (1 of 2): the dispatcher"), (28, "B4", "The chain of tests in full (2 of 2): the Lyft rules"),
    (29, "B5", "Optimizer vs greedy: every condition (first hour)"), (30, "B6", "Not carried by a few lucky nights"),
    (31, "B7", "Other measures, and five full evenings"), (32, "B8", "A shortcut we liked failed the bar we set in advance"),
    (33, "B9", "The two shortcut tests (busy first hour, 5 vans)"), (34, "B10", "Lyft rules with 5 vans (30 full evenings)"),
    (35, "B11", "Lyft rules with 6 vans, and the one confirmatory test"), (36, "B12", "Sensitivity: more riders reached than vans only"),
    (37, "B13", "Lyft rules under greedy, 5 and 6 vans"), (38, "B14", "All three at once, and the threshold steps"),
    (39, "B15", "What each test cost in computing (one laptop)"), (40, "B16", "What was painful, and why"),
    (41, "B17", "Why some nights failed a self-check"), (42, "B18", "The stopping rule, and the night that failed a check"),
    (43, "B19", "Decision status"), (44, "B20", "When each test was frozen, run and analysed"),
]

# Q&A ownership: topic, owner, guide slides, backup slides (deck page numbers)
QA = [
    ("What Night Ride is; the April numbers; what 'Canceled' means", "Irfan Setiadi", [2], []),
    ("The two questions; what 'better' means; does a Lyft count as reached", "Irfan Setiadi", [3], []),
    ("How the evenings were built; 64 / 50 / 54; the busy version", "Irfan Setiadi", [4], [27]),
    ("Party size, patience, Lyft delay, acceptance", "Irfan Setiadi", [5], [36]),
    ("Greedy vs the optimizer: what differs", "Youzhi Zhang", [6], [26]),
    ("The MILP: weighted vs lexicographic, time windows, 'exact', K = 3", "Youzhi Zhang", [7], [26]),
    ("The five Lyft rules; look back vs look ahead; why a transfer does not end the wait", "Youzhi Zhang", [8], [25]),
    ("The order of the tests; why each test led to the next", "Youzhi Zhang", [9], [27, 28]),
    ("Fair comparison: same evenings, frozen pass marks, the 2-point margin, the tags", "Youzhi Zhang", [10], [44, 42]),
    ("Optimizer vs greedy results; night by night; other measures", "Vignesh Rajesh Babu", [11], [29, 30, 31]),
    ("Computing time; the shortcuts and the 15-minute pass mark", "Vignesh Rajesh Babu", [12], [32, 33, 39, 40]),
    ("Failed self-checks; the unexplained night", "Vignesh Rajesh Babu", [12], [41, 42]),
    ("Which Lyft rules help at 5 and 6 vans; the confirmatory test", "Vignesh Rajesh Babu", [13], [34, 35]),
    ("Lyft rules under greedy; 11.4 bookings per 100 is not a break-even", "Vignesh Rajesh Babu", [14], [37]),
    ("The assumptions we moved, and how far", "Miles Zhou", [15, 16], [36]),
    ("All three assumptions worse at once", "Miles Zhou", [17], [38]),
    ("Which threshold to use", "Miles Zhou", [18], [38]),
    ("A Lyft budget or cap; pacing; the weekday split", "Miles Zhou", [19, 20], []),
    ("Limits; what is approved; so what is the use", "Miles Zhou", [21, 22], [43]),
]

SHARED = [
    ("What ``better'' means",
     r"The share of ride requests not reached within 20 minutes of the request. A van or a Lyft arriving at the curb in time counts as reached; a rider who gives up counts as not reached; a transfer does not restart the clock. Lower is better; differences are in points, drawn as ``more requests reached''. (Slides 3, 10.)"),
    ("What is observed, assumed and simulated",
     r"April's dashboards give totals only. The evenings are synthetic and match those totals; patience, Lyft delay and acceptance are our assumptions. Every result is a statement about our model, not a Hopkins fact. (Slides 4, 5, 21.)"),
    ("Why the optimizer, and what ``exact'' means",
     r"Greedy places each new request and never revisits it; the optimizer re-plans every van. It is exact among its candidate routes, not over every route or the whole night. With five vans on a normal first hour it reached about 6 more requests in every 100, and it was better in every condition we tested. (Slides 6, 7, 11.)"),
    ("Why the Lyft-rule results are for normal evenings only",
     r"Busy evenings took hours of computing. We fixed a 15-minute pass mark before testing two speed-ups; both missed it, and we did not move the mark. (Slide 12.)"),
    ("Predict, don't wait",
     r"Rules that act on the predicted wait reach more requests per Lyft booking than rules that wait for time to pass, with the optimizer and under greedy. With a sixth van every rule matters less: the one confirmatory Lyft test. (Slides 13, 14.)"),
    ("How far the finding holds",
     r"One assumption at a time, the predicted-wait rules keep their gain. With all three assumptions worse together, the gain nearly vanishes. The threshold trades requests for bookings; choosing one needs a price, which our model does not have, so nothing is a recommendation. (Slides 16 to 18.)"),
    ("What the tags mean, and where slides 19 and 20 sit",
     r"Confirmatory: pass mark fixed before the run. Sensitivity: assumptions moved. Exploratory: planned after earlier results were seen. Slide 19 is exploratory: full evenings, comparisons frozen before its runs but after the pilot was seen, not yet reviewed by the team. Slide 20 is exploratory on the small pilot setting (2 vans, 28 requests, one hour), not frozen in advance, not yet reviewed. (Slides 10, 19, 20.)"),
]

HUMAN_VERIFICATION = (r"A program can generate and check an answer. Human verification means a teammate independently "
                      r"works through a defined example, records their calculation and compares it with the project's files.")

ACTIVITY_INTRO = (r"This is a guided preparation activity, not a quiz or an exam. Work through the procedure on your own "
                  r"first and write down your result. Only then turn to the reference answer, which is on a separate page. "
                  r"If your result differs, record the difference rather than adjusting your working to match: a disagreement "
                  r"is useful information. The reference answer was produced with AI assistance from the project files; it "
                  r"does not count as a teammate's verification.")

# Terms, rules, key numbers and references for the guide's plain-language section (LaTeX table rows).
TERMS = [
    ("Request", "One Night Ride booking, possibly with several riders. The measure counts requests."),
    ("Reached within 20 min", "A van or a Lyft reaches the curb within 20 minutes of the original request. Cancelled requests count as not reached."),
    ("Synthetic evening", "One simulated evening built to match April's totals: 64 / 50 / 54 requests in the three hours (168) for five vans; the busy version has 219."),
    ("Greedy", "Inserts each new request into its cheapest spot and never revisits earlier choices (dispatcher G)."),
    ("The optimizer", "Re-plans every van every 2 minutes and at each event; each van takes one route from its candidates (up to three new pickups); solved exactly as a mixed-integer linear program (dispatcher C)."),
    ("Paired comparison", "Every policy runs on the same evenings and random draws; results are evening-by-evening differences with 95\\% bootstrap ranges."),
    ("2-point margin", "Agreed in advance: within 2 points counts as ``no worse''. Never say ``no real difference''."),
    ("Pass mark", "A criterion written down before a test ran (for example: median computing time at most 15 minutes)."),
    ("Pilot setting (slide 20; slide 19's origin)", "The small L5 setting: 2 vans, 28 requests, one hour, 30 evenings. Not comparable with the full evenings."),
]
RULES = [
    ("Never (vans only)", "never", "R0"),
    ("After 10 / 15 min", "the request has waited at least 10 / 15 minutes", "R1(10) / R1(15)"),
    ("After 10 min with no van assigned", "it has been outside every van plan for 10 minutes in a row (never fired on full evenings)", "R1u(10)"),
    ("Predicted wait over 15 min", "predicted van pickup $-$ request time $>$ 15 min (also 10, 20 in the sweep)", "R2(15)"),
    ("Lyft sooner by 2 min", "the predicted van pickup is later than now + 2 (lag) + 8 (typical Lyft delay) + 2 (margin) minutes (also 0, 5)", "R3(2)"),
]
KEYNUM = [
    ("April (observed)", "1 in 10 picked-up riders waited 18 min or more; 47\\% of requests marked ``Canceled''; about 1 rider in 4 rode a Lyft"),
    ("Optimizer vs greedy, first hour, no Lyft", "about 6 more requests reached per 100 at 5 vans (6.35, range 4.17 to 8.65); about 4 at 6 vans; about 12 on busy evenings; 27 of 30 evenings better"),
    ("Computing", "normal hour 4 to 8 min; busy hour about an hour (one took 23 hours); pass mark 15 min; shortcuts 15.2 min and 38 min"),
    ("Lyft rules, 5 vans, full evenings", "vans only 24\\% not reached; Lyft sooner by 2 min 16\\% at about 12 bookings per 100"),
    ("Under greedy", "greedy + predicted wait over 15 min beats the optimizer alone at 11.4 bookings per 100 (cheapest tested rule, not a break-even)"),
    ("All three assumptions worse", "best rule's gain falls from about 8 points to 1; about 2 in 3 riders handed to Lyft give up"),
    ("Threshold sweep", "extra riders per extra booking fall from about 0.47 to 0.33"),
    ("Lyft cap (full evenings, slide 19)", "capped at 11 an evening: after 10 min 22.0\\% vs predicted wait 19.0\\% not reached, 3.0 points [2.0, 4.0]; pilot gap was about 9"),
    ("Weekday split (pilot, slide 20)", "42.3\\% vs flat 42.4\\% not reached; same bookings"),
]
REFS = [
    ("D-xx, P-xx", "Rows of the project decision log (repository). The methodology summarizes the history in Appendix~A (p.~58)."),
    ("M5a to M9", "The tests in order; B1 and B3--B4 in the deck map each code to a plain question."),
    ("MP-1", "Miles's own proposal number for the Lyft-budget follow-up; not a decision-log entry."),
    ("tests\\_and\\_compute", "The one-table summary of every test and the computing story (file 05 in this folder)."),
    ("File paths (docs/\\dots, outputs/\\dots, src/\\dots)", "Repository files, for teammates with access only."),
]

# ---------------------------------------------------------------- activities (LaTeX)
ACTIVITIES = {}

ACTIVITIES["Irfan Setiadi"] = dict(
    title="The hourly request counts on slide 4",
    slides="Slide 4; also slide 3",
    goal=r"Reproduce the 64 / 50 / 54 requests per hour of a normal evening (and 83 / 66 / 70 of a busy one) from the derived per-van rates, using the project's rounding rule, and say what the counts do and do not establish.",
    inputs=r"""
\begin{tabularx}{\textwidth}{@{}P{6.2cm}P{3.2cm}X@{}}
\toprule
\textbf{Input} & \textbf{Value} & \textbf{Kind}\\
\midrule
Requests per van-hour, 18:00 / 19:00 / 20:00 ($\rho$) & 12.85 / 10.10 / 10.71 & Derived from April totals (methodology §3.1, p.~13)\\
Vans on a normal evening & 5 & Design choice\\
Busy evening & every hour $\times$ 1.3 & Design choice\\
Rounding rule & total = round(sum of the three hours); each hour gets its floor; leftover units go to the largest fractions & Scenario specification §3.2 (largest remainder; methodology Fig.~2, p.~14)\\
\bottomrule
\end{tabularx}""",
    procedure=[
        r"Multiply each hour's rate by 5 vans. Keep two decimals.",
        r"Add the three hours and round the sum to get the evening's total.",
        r"Take the floor of each hour, add them, and count how many units are left over.",
        r"Give the leftover units to the hours with the largest fractional parts, one each. Write the three counts and check they add to the total.",
        r"Repeat steps 1 to 4 for the busy evening (multiply the five-van values by 1.3).",
        r"In two sentences: what is the same in every synthetic evening, and what changes from one evening to the next?",
    ],
    reference=r"""
\textbf{Normal evening.} 5 $\times$ (12.85, 10.10, 10.71) = 64.25, 50.50, 53.55; sum 168.30, total \textbf{168}. Floors 64 + 50 + 53 = 167, one unit left; the largest fraction is .55 (20:00), so \textbf{64 / 50 / 54}.

\textbf{Busy evening.} 64.25, 50.50, 53.55 $\times$ 1.3 = 83.525, 65.65, 69.615; sum 218.79, total \textbf{219}. Floors 83 + 65 + 69 = 217, two units left; they go to .65 and .615, so \textbf{83 / 66 / 70}.

\textbf{Comparison with the project files.} The L6 build note (\texttt{research\_notes/m4\_l6\_build\_2026-11-10.md}, Checks~1) gives the same arithmetic and states that every one of the 90 stored evenings has exactly these counts. The first-hour slices used for the optimizer-vs-greedy test are 64 (normal) and 83 (busy) requests.

\textbf{Same in every evening:} the hourly counts. \textbf{Changes per evening:} when each request arrives within its hour, where it starts and ends, the party size, and the hidden traits (patience, presence, Lyft delay), drawn with fixed seeds so every policy sees the same evening.

\textbf{What this does not establish.} The rates are derived from April's totals with stated assumptions (methodology §3.1), so 168 is a plausible evening, not a measured one; and a fixed count per hour means no evening is quieter or busier than designed.""",
    checklist=[
        r"Did I round the total first, then share out the leftover units by largest fraction?",
        r"Do I get 64 / 50 / 54 (168) and 83 / 66 / 70 (219)?",
        r"Did I apply the 1.3 to the unrounded five-van values?",
        r"Did I separate what is fixed (counts) from what is random (timing, places, parties, hidden traits)?",
        r"Did I say the rates are derived with assumptions, not observed?",
    ],
)

ACTIVITIES["Youzhi Zhang"] = dict(
    title="Which of the five rules fires?",
    slides="Slide 8; also slides 3 and 10",
    goal=r"Apply the five Lyft rules by hand to one request at two decision moments, and see why ``predict, don't wait'' matters for the 20-minute measure.",
    inputs=r"""
\textbf{Request R011} (small designed evening L4, from the verified midterm example): requested at \textbf{18:16:30}. Assume it is eligible at both moments (still waiting, no van committed to it).

\begin{tabularx}{\textwidth}{@{}P{3.0cm}P{3.2cm}P{4.0cm}X@{}}
\toprule
\textbf{Moment} & \textbf{Clock time} & \textbf{Van plan's predicted pickup} & \textbf{In a van plan?}\\
\midrule
A (recorded) & 18:17:00 & 18:30:08 & yes\\
B (designed for this exercise) & 18:27:00 & 18:33:00 & yes\\
\bottomrule
\end{tabularx}

\medskip
\textbf{Settings:} ordering lag 2~min (decision to Lyft order); typical Lyft delay 8~min; transfer margin 2~min.

\textbf{Rules} (fire when):
\begin{itemize}
\item After 10 / 15 min: the request has waited at least 10 / 15 minutes.
\item After 10 min with no van assigned: it has been outside every van plan for 10 minutes in a row.
\item Predicted wait over 15 min: predicted pickup $-$ request time $>$ 15 minutes.
\item Lyft sooner by 2 min: predicted van pickup later than now + 2 + 8 + 2 minutes.
\end{itemize}
{\raggedright\textbf{Sources} (with repository access): \texttt{outputs/sim/L4\_R3-2/epochs.jsonl} (decision at 1,020~s) for moment A; methodology §4.5 (p.~23) for the rule pass.\par}""",
    procedure=[
        r"For moment A, compute how long R011 has waited and its predicted wait (predicted pickup $-$ request time).",
        r"For moment A, decide for each of the five rules whether it fires. Show the comparison you made.",
        r"Repeat steps 1 and 2 for moment B.",
        r"For moment B, suppose the rule ``after 10 min'' hands R011 to Lyft at 18:27:00. When is the Lyft expected at the curb? Would R011 count as reached within 20 minutes? Compare with the van's predicted pickup.",
        r"In two sentences: why do the look-ahead rules act differently from the look-back rules?",
    ],
    reference=r"""
\textbf{Moment A (18:17:00).} Waited 0:30; predicted wait 18:30:08 $-$ 18:16:30 = 13:38.
\begin{itemize}
\item After 10 / 15 min: \textbf{no} (0:30).
\item After 10 min with no van assigned: \textbf{no} (it is in a plan, and only 30~s old).
\item Predicted wait over 15 min: \textbf{no} (13:38 is not more than 15:00).
\item Lyft sooner by 2 min: now + 12 = 18:29:00; 18:30:08 is later, so it \textbf{fires} (the Lyft is expected at 18:27:00, 3~min 8~s before the van). This matches the recorded run: R011 was moved to Lyft at this moment.
\end{itemize}

\textbf{Moment B (18:27:00).} Waited 10:30; predicted wait 18:33:00 $-$ 18:16:30 = 16:30.
\begin{itemize}
\item After 10 min: \textbf{fires} (10:30). After 15 min: \textbf{no}.
\item After 10 min with no van assigned: \textbf{no} (it is in a plan).
\item Predicted wait over 15 min: \textbf{fires} (16:30 $>$ 15:00).
\item Lyft sooner by 2 min: now + 12 = 18:39:00; 18:33:00 is earlier, so \textbf{no}.
\end{itemize}

\textbf{The late hand-over.} Ordered at 18:29:00, expected at the curb at 18:37:00: 20:30 after the request, so \textbf{not reached within 20 minutes} if the Lyft takes its typical time, while the van was predicted at 18:33:00 (16:30, reached). Handing over late can turn a reached request into a missed one; a transfer does not end the wait (slide 8).

\textbf{Why the families differ.} The look-back rules see only time already waited, so they act late and cannot tell whether a van is about to arrive. The look-ahead rules use the van plan's prediction, so they can act early (moment A) and hold back when the van is the faster option (moment B, Lyft sooner).

\textbf{What this does not verify.} Moment B is a designed state, not a run; predictions can change at the next re-plan; and the Lyft's actual delay is random around 8 minutes.""",
    checklist=[
        r"At moment A, does only ``Lyft sooner by 2 min'' fire?",
        r"At moment B, do ``after 10 min'' and ``predicted wait over 15 min'' fire, and ``Lyft sooner'' not?",
        r"Did I use ``more than'' for the predicted-wait and Lyft-sooner rules, and ``at least'' for the waiting rules?",
        r"Did I include the 2-minute ordering lag in the Lyft's expected arrival (18:37:00)?",
        r"Did I say that moment B is designed, not recorded?",
    ],
)

ACTIVITIES["Vignesh Rajesh Babu"] = dict(
    title="Reading the greedy check (slide 14)",
    slides="Slide 14; also slides 11 and 13",
    goal=r"From the M9 means and intervals, rebuild the comparisons behind slide 14 in the slides' sign convention, convert bookings per 100 requests to bookings per evening, and say why 11.4 is not a break-even.",
    inputs=r"""
\textbf{Five vans, normal full evenings, 30 evenings} (\texttt{research\_notes/m9\_results\_2026-11-27.md}, §2a and §2c). Shares are ``not reached within 20 min'' (lower is better). Paired differences are in the notes' convention: negative = fewer requests missed = better.

\begin{tabularx}{\textwidth}{@{}XP{2.4cm}P{2.6cm}P{4.4cm}@{}}
\toprule
\textbf{Dispatcher + rule} & \textbf{Not reached} & \textbf{Bookings per 100 requests} & \textbf{Paired: this minus optimizer alone (95\%)}\\
\midrule
Optimizer, no Lyft & 23.8\% & 0 & ---\\
Greedy, no Lyft & 30.5\% & 0 & +6.7 [+4.8, +8.6]\\
Greedy + after 10 min & 26.8\% & 10.7 & +2.9 [+1.5, +4.4]\\
Greedy + predicted wait over 15 min & 19.0\% & 11.4 & $-$4.8 [$-$6.2, $-$3.5]\\
Greedy + Lyft sooner by 2 min & 16.8\% & 14.1 & $-$7.0 [$-$8.3, $-$5.9]\\
\bottomrule
\end{tabularx}

Requests per full evening: 168. Cancel before the Lyft arrives, of riders handed over: 44.7\% (after 10 min) and 30.8\% (predicted wait).""",
    procedure=[
        r"Which greedy rows have a mean below the optimizer alone? Which paired ranges lie entirely below 0?",
        r"Rewrite the paired result for ``greedy + predicted wait over 15 min'' in the slides' convention (positive = more requests reached), with its range.",
        r"Convert 11.4 and 10.7 bookings per 100 requests into bookings per evening.",
        r"Explain why ``after 10 min'' spends almost as much as the predicted-wait rule but does not overtake the optimizer.",
        r"Explain why the slide says ``the cheapest tested rule needs 11.4'' and never ``the break-even is 11.4''.",
    ],
    reference=r"""
\textbf{Below the optimizer alone.} Greedy + predicted wait (19.0\%) and greedy + Lyft sooner (16.8\%) are below 23.8\%, and their paired ranges lie entirely below 0. Greedy alone and greedy + after 10 min are above it (ranges entirely above 0).

\textbf{Slide convention.} $-$4.8 [$-$6.2, $-$3.5] becomes \textbf{+4.8 points more requests reached, range +3.5 to +6.2}. The means agree: 23.8 $-$ 19.0 = 4.8.

\textbf{Bookings per evening.} 11.4 $\times$ 1.68 = \textbf{19.2}; 10.7 $\times$ 1.68 = \textbf{18.0}. About 19 and 18 Lyft bookings per 168-request evening.

\textbf{Why after 10 min falls short.} It hands over riders who have already waited 10 minutes, so many give up before the Lyft arrives (44.7\% against 30.8\%), and its gain per booking is 0.35 against 1.01 (M9 §2a). Same spending, fewer requests reached.

\textbf{Why not a break-even.} Only these rules were tested. A rule booking fewer than 11.4 per 100 that still overtakes the optimizer might exist; we did not test one, so we only know the cheapest \emph{tested} rule. It is exploratory, and it prices re-planning in bookings on one measure, not in dollars (D-45).""",
    checklist=[
        r"Did I flip the sign and the order of the range (+3.5 to +6.2)?",
        r"Do my bookings per evening come to about 19.2 and 18.0?",
        r"Did I use the cancel-after-transfer shares or gain per booking to explain after 10 min?",
        r"Did I avoid calling 11.4 a break-even or a cost comparison?",
        r"Did I say this result is exploratory?",
    ],
)

ACTIVITIES["Miles Zhou"] = dict(
    title="The weekday caps on slide 20",
    slides="Slide 20; also slide 19",
    goal=r"Recompute every night's Lyft cap under the weekday split from April's weekday Lyft use, check the month total, find how many pilot nights differ from the flat cap, and state what the 0.1-point result can and cannot show.",
    inputs=r"""
\begin{tabularx}{\textwidth}{@{}P{6.0cm}X@{}}
\toprule
\textbf{Input} & \textbf{Value and provenance}\\
\midrule
April Lyft riders per day, by weekday & Mon 393, Tue 309, Wed 378, Thu 315, Fri 496, Sat 412, Sun 229 (insight T07; restricted source, numbers only)\\
Mapping of the 30 pilot nights & night r00 = Wednesday 1 April 2026, then one day per night\\
Monthly total & 90 bookings (= 3 a night $\times$ 30, the flat cap)\\
Cap rule & a night's cap = round(90 $\times$ that weekday's rate / sum of the rates over the 30 nights)\\
Results (means, 30 nights) & flat 42.4\% not reached, P90 wait 18.8 min, median 8.85 min; weekday split 42.3\%, 18.5 min, 8.95 min; both 2.7 bookings a night\\
\bottomrule
\end{tabularx}

{\raggedright\textbf{Sources} (with repository access): \texttt{src/sim/miles\_lyft\_budget.py} (\texttt{month\_budget\_for\_night}); \texttt{research\_notes/miles\_lyft\_budget\_results.md} (Phase 5).\par}""",
    procedure=[
        r"Count how many of each weekday the 30 nights contain (1 to 30 April 2026).",
        r"Compute the denominator: the sum of the rate over the 30 nights.",
        r"Compute each weekday's unrounded and rounded cap.",
        r"Add the caps over the 30 nights and compare with 90.",
        r"How many nights have a cap different from the flat 3? Which?",
        r"In two or three sentences: what does a 0.1-point difference on these nights show, and what would be needed to show more?",
    ],
    reference=r"""
\textbf{Counts.} 1 April 2026 is a Wednesday, so Wednesday and Thursday occur 5 times, every other weekday 4 times.

\textbf{Denominator.} 4 $\times$ 229 + 4 $\times$ 393 + 4 $\times$ 309 + 5 $\times$ 378 + 5 $\times$ 315 + 4 $\times$ 496 + 4 $\times$ 412 = 916 + 1,572 + 1,236 + 1,890 + 1,575 + 1,984 + 1,648 = \textbf{10,821} (the T07 April total).

\textbf{Caps.} 90 $\times$ rate / 10,821: Sun 1.905 $\to$ \textbf{2}; Mon 3.269 $\to$ 3; Tue 2.570 $\to$ 3; Wed 3.144 $\to$ 3; Thu 2.620 $\to$ 3; Fri 4.125 $\to$ \textbf{4}; Sat 3.427 $\to$ 3.

\textbf{Month total.} 4 $\times$ 2 + 4 $\times$ 3 + 4 $\times$ 3 + 5 $\times$ 3 + 5 $\times$ 3 + 4 $\times$ 4 + 4 $\times$ 3 = \textbf{90}, the same as the flat cap (rounding happens to lose nothing here; that is not guaranteed).

\textbf{Nights that differ.} 8: the 4 Sundays (2 instead of 3) and the 4 Fridays (4 instead of 3). The other 22 nights have the same cap in both versions.

\textbf{Reading.} The pilot nights are independent draws with no weekday pattern, so ``Friday'' is a label. The 0.1-point gain comes from moving one booking from 4 nights to 4 others, not from following demand. The fair summary is that shaping costs nothing here; showing that it helps needs evenings whose demand really varies by weekday, which the project has not built. It is exploratory, among eight budget variants, with no multiplicity control.""",
    checklist=[
        r"Did I get 5 Wednesdays and 5 Thursdays?",
        r"Is my denominator 10,821 and my month total 90?",
        r"Are my caps Sunday 2, Friday 4, all others 3?",
        r"Did I find that only 8 nights differ from the flat cap?",
        r"Did I avoid claiming the weekday split helps on Night Ride?",
    ],
)

CONCEPTS = {
    "Irfan Setiadi": ["what Night Ride is, and the three April numbers (and that ``Canceled'' also hides transfers to Lyft)",
                      "the two questions, and the measure: a van or a Lyft at the curb within 20 minutes counts as reached",
                      "the two dials: the dispatcher is set first and locked; the Lyft rule is turned",
                      "how the synthetic evenings are built: fixed hourly counts, random timing, places, parties and hidden traits",
                      "which behaviour we assumed, and that every rider accepts a Lyft in the base case"],
    "Youzhi Zhang": ["the one difference between greedy and the optimizer: revisiting earlier choices",
                     "the route-selection model in words; ``exact over the candidates'', never just ``optimal''",
                     "the five rules, look back vs look ahead, and why a transfer does not end the wait",
                     "the order of the five questions and why each led to the next",
                     "the three fairness rules, the 2-point margin and the three evidence tags"],
    "Vignesh Rajesh Babu": ["the optimizer-vs-greedy result and its scope (first hour, no Lyft, 5 and 6 vans, normal and busy)",
                            "why busy evenings were dropped for the Lyft rules: the frozen 15-minute pass mark and the two failed shortcuts",
                            "how to read Figure D: the line of best trade-offs, the hollow markers, the 6-van confirmatory test",
                            "the greedy check: what 11.4 bookings per 100 means and why it is not a break-even",
                            "failed self-checks: the no-show pattern, the diagnosis tool, the one unexplained night"],
    "Miles Zhou": ["the three assumptions we could not calibrate and how far each was moved",
                   "one at a time vs all at once, and why the gain nearly vanishes (about 2 in 3 riders handed to Lyft give up)",
                   "the threshold as a cost dial: diminishing extra riders per extra booking, no best value",
                   "the Lyft-cap follow-up: 3 points on full evenings, the pilot (9 points) as its origin, why look back loses, and the weekday split's 0.1 point",
                   "the limits and the four takeaways, word for word"],
}

OPEN_ACTIONS = [
    r"\textbf{Whole team, before the talk:} review slides 19 and 20. Slide 19 now shows the full-evening re-run (M10; exploratory, frozen before its runs, D-68 proposed). Slide 20 is still Miles's pilot result, not frozen in advance. Backup B19 (position 47) marks both as not yet reviewed. v0.7 removes slide 20's overclaim; decide whether slide 20 stays in the core.",
    r"\textbf{Slide editor:} v0.7 is your redesign with the v0.6 changes and five wording fixes applied; every change is listed in this pack's scripts folder (changes\_v0.6\_to\_v0.7.md). Edit v0.7 from now on, not an older copy. Two points are left for the team: the course number on the team slide and slide 20's title.",
    r"\textbf{Timing:} the script is about 21 minutes against an " + "18 to 20 minute" + r" target. The cut order is in the guide (Presenters section). A timed full rehearsal replaces the estimate.",
    r"\textbf{Vignesh:} confirm with the team the reason given for the 15-minute speed pass mark on slide 12.",
    r"\textbf{Miles:} confirm whether Codex was used anywhere in the project (report AI disclosure; nothing claims it now).",
]

DESIGNER_NOTES = [
    r"The presentation content is frozen. Restyling must not change meaning, numbers, rule names or slide order.",
    r"\textbf{The slide count and order are frozen} (48 slides: 4 opening slides, core slides 1--23 at positions 5--27, the divider at 28, backups at 29--48): every slide number in the guide, the briefs and the Q\&A table depends on them.",
    r"Keep the evidence tags (CONFIRMATORY, SENSITIVITY, EXPLORATORY) and the not-yet-reviewed caveat on slides 19 and 20. Do not rely on colour alone.",
    r"Keep the sign cues: differences drawn as ``more requests reached'' (higher is better); levels with ``lower is better''.",
    r"Keep sources and scope lines readable (for example ``first hour of service, no Lyft, 30 evenings'' on slide 11 the full-evening scope line on slide 19 and the pilot-setting line on slide 20).",
    r"Check slides 7, 12, 13, 19 and 20 for text fit after any font change; the preview was rendered with LibreOffice.",
]
