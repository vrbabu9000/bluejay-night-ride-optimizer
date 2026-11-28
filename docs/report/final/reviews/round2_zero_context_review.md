# Round 2 review: a zero-context reader

Reader: someone from another team or an external examiner who has never seen this project.
Material: `BlueJayNightRide_Final.pdf`, 20 pages, read as text and as 90 dpi page renders.
Date: 28 Nov 2026.

## Verdict in one paragraph

The question is clear by page 2 and the answer is clear in the Conclusion. The science is careful
and honest. The problem is the reader's path between those two points: the report speaks in the
team's internal shorthand (M5b, D-51, H3, r26, "frozen reading", "strict version", code fingerprints,
git hashes) long before it explains it, and it tells the compute and failed-check story four times
in four places. A classmate can follow the results section only with Table 5 open beside it, and
Table 5 sits on page 10, after the first page that needs it. There are also three different sign
conventions across the figures and tables. Finally, page 18 still says "this report is an AI-drafted
first revision that the team has still to read and revise". That sentence must not be in a
submitted report.

## 1. Can a zero-context reader follow it?

### Page 1 (Abstract and Introduction)

- The abstract is about 350 words and carries nine numbers with intervals. It reads like a results
  table. A reader cannot tell which result is the headline. Cut to: the question, the setup in two
  sentences, the MILP-vs-greedy headline, the Lyft-rule headline, the sensitivity caveat. Leave
  the 11-bookings and threshold findings to one clause each.
- "greedy insertion" is used in the abstract with no gloss. Add "(inserting each new request into
  the cheapest spot in a van's current route, never re-planning)".
- "frozen plan" (abstract) is never explained until p7 to p8. Gloss it once: "written and locked
  before the runs".
- The Introduction's "The takeaway" paragraph jumps to "six vans with no Lyft rule (14.2%) did
  better than five vans with the best rule (15.6%)". At this point the reader does not know what
  "not reached" means or what the rules are. Move this sentence to Section 6.3, where it already
  appears.

### Page 2

- "Answers in brief" is good and is the best reading aid in the report. Keep it.
- "What is new since the midterm" lists six items in one run-on paragraph. Make it a short list or
  cut it to two sentences and point to Table 5.
- "a review of our midterm draft written by an AI agent playing the instructor's role" appears
  here, in Table 1, in Section 6.3 and in Appendix C. An examiner will find this odd. Mention it
  once (Appendix C) and drop the Table 1 row.

### Page 3 to 4 (Data and Synthetic Evenings)

- Clear and well labelled. The OBSERVED / DERIVED / ASSUMED tags work.
- Table 2 is never cited in the text. Cite it in "Why it matters" (p2) or "What we have" (p2).
- Figure 2 notation "5 rho_h" is not defined in the text; the text says "load per vehicle-hour".
  Define rho_h in the paragraph "How busy an evening is".
- Table 1 is printed on page 4 inside Section 3, but it belongs to Section 2. Float it to page 3
  or move it to an appendix.

### Page 4 to 7 (Simulator, dispatchers, rules)

- The model is clearly stated. Equation (1) and (2) are readable.
- Table 1 (p4) already says "C better in every tested condition"; "C" is first defined on p4,
  Section 4.1, after the table. Write "the MILP" in Table 1.
- "D-60" and "D-67" (p7) are decision-log codes. The reader has no decision log. Either add a
  one-line footnote at first use ("D-nn are entries in the project's decision log, available on
  request") or delete them from the main text. Same for D-45, D-46, D-50, D-51, D-61, D-62, D-63 to
  D-67, and "decision log P-13" (p16).
- "code fingerprint (1f318cef8ad4)" (p7) is noise for this reader. Cut the hash.
- Figure 5 shows "(xfer_hold)", a variable name. Remove.

### Page 7 to 9 (How the Results Were Judged)

This is where a zero-context reader gets lost.

- M5b, M7, M8, M9, M5c, M5d, M6 are all used on p8 to p9; Table 5, which defines them, is on p10.
  The sentence "Table 5 gives the chain of tests" comes at the bottom of p9. Put Table 5 (or a
  six-line version of it) at the start of Section 5, or at the start of Section 6.
- "second preregistration" (p8): which one is the first? Never explained.
- The paragraph "For the first benchmark (M5b), the hash, not git, proves the order: its runs began
  on 11 November at 02:41 ET ... (e84f73b) ... (ed2e7d71c937...)" is audit detail. An examiner cares
  that plans were locked before the runs; the clock times and hashes belong in Appendix D.
- "Decision status" paragraph (p8) is internal governance. Move to the AI-use disclosure or
  Appendix D.
- "H3" appears on p8 ("The one confirmatory hypothesis tested in the grid (H3)") but is defined only
  on p13. Define it here in one line: "H3: a sixth van shrinks the effect of the rules".
- "H1, H2 and H4" appear only on p15 and are never defined. Either name them in one line or say
  "three other planned hypotheses".
- "Bonferroni level kept from the three hypotheses originally planned" contradicts p15, which says
  four hypotheses were planned. Reconcile.
- "strict version" is defined on p8. Good. But "frozen reading" (p9, p13) is never defined; it
  means "the interpretation rule written in the plan". Say that.
- "Power and multiplicity" is clear but dense. Fine to keep.

### Page 9 to 15 (Results)

- 6.1 is readable. The replication on fresh evenings r30 to r59 ("It replicated on fresh evenings",
  p9) does not appear as a row in Table 5. Which test produced it? Add to the M5d row or name it.
- "r26", "r00", "r18" (replicate IDs) are used freely. A reader does not need the IDs. Say "one
  busy evening" instead.
- 6.2 mixes three things: where time goes, the two shortcuts, and "Compute and run integrity"
  (2,250 runs, 340 CPU-hours, 38 failed checks). The third duplicates Appendix D and Section 7.
- 6.3: the H3 statistic ("mean over the five transfer rules of |A - R0| at five vans minus the
  same at six") is hard to parse. Say it in words first: "the average size of a rule's effect
  shrank by 2.74 points when the sixth van was added".
- 6.3, "Second, at six vans the frozen dominance rule produced mutual dominance ..." is a
  methods footnote. Move to Section 7 (it is already there as "a rule without a tie clause").
- 6.5: two different "gain per booking" quantities appear. Table 8 "Gain" is the average (pp per
  booking from zero), the text uses the marginal (0.47 to 0.33 per extra booking). A reader will
  think the numbers disagree. Name them "average gain" and "extra gain per extra booking".
- "Re-planning priced in Lyft bookings" is the most quotable finding of the report and it is buried
  in the last third of p14. It deserves a figure (see Fig F below).

### Pages 15 to 17 (Section 7, 8, 9)

- Section 7 repeats C-F (already told twice in 6.2), busy full evenings (already in 6.2 and 8),
  and the failed check (already p8 and p11). Cut each to one sentence plus its lesson.
- Section 8 is good. "pc = 1" (p16) is undefined notation; write "every rider accepts".
- Conclusion is clear and answers both questions. Keep.

### Pages 17 to 18 (AI-use disclosure)

- "this report is an AI-drafted first revision that the team has still to read and revise"
  (Table 9, last row). Remove or update before submission. An examiner will read it as "nobody
  checked this report".

### Terms or codes used before they are defined (page of first use, page of definition)

| Term | First used | Defined |
|---|---|---|
| greedy insertion | p1 | p7 |
| frozen plan | p1 | p7 to p8 |
| C (the MILP dispatcher) | p4 (Table 1) | p4 to p5 (4.1) |
| rho_h | p5 (Fig 2) | never in text |
| D-xx decision codes | p7 | never |
| M5b, M7, M8, M9 | p8 | p10 (Table 5) |
| H3 | p8 | p13 |
| second preregistration | p8 | never |
| node limit | p8 | p17 (App. A) |
| frozen reading | p9 | never |
| first hour | p9 | p10 (Table 5 caption) |
| r26, r00, r18 IDs | p8 | p3 (r00 to r59, fine but not needed) |
| H1, H2, H4 | p15 | never |
| P-13 | p16 | never |
| pc | p16 | never |
| xfer_hold | p8 (Fig 5) | never |
| sim.m7 explain | p19 | tool name, cut |

## 2. Each test explained clearly?

| Test | Held fixed | Varied | Showed | Trust | Could I state all four? |
|---|---|---|---|---|---|
| M5a | 5 vans, first hour, no outcomes read | base vs busy | 3.6 min per base hour; busy ~35x slower | compute only | Yes, but "busy probe" needs one line |
| M5b | same evenings, vans only, 2 pp margin | fleet, load, timer, R1(10) | C better in every cell | confirmatory (5-van base), rest descriptive | Yes |
| M5b replication on r30 to r59 | as M5b | fresh evenings | -7.60 and -10.72 | unclear | No: not in Table 5, unclear whether it was preregistered or part of M5d |
| M5c (C-F) | as M5b, 15-min gate | drop order fixed | gate missed, riders inconclusive | preregistered | Yes |
| M5d (C-S6) | fresh evenings | order fixed in vans with 6+ parties | no worse, still slow | preregistered | Mostly; "15% of the value of exact re-ordering" is confusing next to "1 to 2 pp" |
| M6 | base, 5 vans, vans only, 5 evenings | first hour to full evening | 8.5 min median | compute; outcomes descriptive | Yes |
| M7 | C, base, assumptions at base | six rules, 5 or 6 vans | predicted-wait rules best at 5 vans; H3 supported | H3 confirmatory; per-rule pre-specified estimates | Yes, but H3 is hard to read |
| M8 | as M7, 5 vans | one assumption at a time | predicted-wait rules hold, elapsed rules weaken | sensitivity | Yes |
| M9-G | M7 evenings and rules | dispatcher G | rules help more under G; G+R2(15) beats C alone at ~11 bookings | exploratory | Yes |
| M9-J | C, 5 vans | all three assumptions worse | gain nearly vanishes | exploratory | Yes, but there is no figure or table; numbers are scattered in prose over two pages |
| M9-S | C, 5 vans, base | thresholds | diminishing returns, no best threshold | exploratory | Yes, but two "gain" definitions clash |
| K=3 vs K=4 check | 8 moments | cap | one plan changed | informal | Yes |
| Re-plan interval 60/120/300 s | as M5b | timer | barely matters | descriptive | Yes, good explanation of why |

## 3. Figures and tables

General: three sign conventions coexist. Fig 6, Fig 8, Tables 5, 7, 8, 12 use "negative is better"
(or "positive is worse"); Fig 10, Table 13 and the new Fig G use "positive is better". The report
flags the flip in Fig 10 and Table 12 captions, which is honest but makes the reader do work.
Best fix: pick "fewer requests not reached (pp), positive is better" for all figures, keep tables in
rule-minus-comparison, and say so once in Section 5.

| Item | Page | Readable at print? | Referenced near it? | Verdict | Specific fix |
|---|---|---|---|---|---|
| Fig 1 system diagram | 3 | Yes | Yes | Keep | Caption is long; drop the "hashed" explanation (put "fixed table" in the box) |
| Fig 2 hourly counts | 5 | Yes | Yes | Move to appendix or cut | Low information: three numbers already in text. Define rho_h if kept |
| Fig 3 input distributions | 5 | Yes; small axis text | Yes | Keep | Middle panel y label "share still willing to wait" is good; add "(min)" to the Lyft panel x label |
| Fig 4 waiting penalty | 6 | Yes | Yes | Keep | None |
| Fig 5 transfer timeline | 8 | Yes | Cited p7, sits p8 | Keep | Remove "(xfer_hold)" |
| Fig 6 MILP vs greedy by condition | 11 | Yes | Cited p9, sits p11 | Keep | Caption first sentence argues with the title ("Read this title descriptively"). Retitle "The MILP beat greedy in every tested condition" and drop the hedge sentence |
| Fig 7 per-night scatter | 11 | Yes, but tick labels small | Yes | Keep | Enlarge tick labels; fine otherwise |
| Fig 8 compute vs riders | 12 | Yes | Cited p10, sits p12 | Keep | Y axis is "shortcut minus MILP, positive worse", opposite of Fig 6 direction. Add an arrow "worse for riders" on the y axis. x label says "per busy-night hour"; caption says "per evening"; use "per busy first hour" in both |
| Fig 9 rule frontier 5 vs 6 vans | 12 | Labels in 6-van panel crowd | Yes | Keep | Caption: replace "(see text for six)" with the actual statement ("at six vans the rules tie; see Section 6.3"). Add a "better" arrow (down and left) |
| Fig 10 sensitivity | 14 | Yes; legend labels at right are clear | Cited p13 | Keep | Unify sign convention (see above) and the caption shortens by two lines |
| Table 1 professor's points | 4 | Yes | Cited p2, sits p4 in Section 3 | Fix or move to appendix | Replace "C" with "the MILP"; drop the AI-review row; or move whole table to an appendix and keep a three-line summary in Section 2 |
| Table 2 April aggregates | 6 | Yes | Never cited | Fix | Cite in Section 1 or 3 |
| Table 3 scenario blueprint | 6 | Yes | Cited p4 | Keep | None |
| Table 4 six rules | 8 | Yes | Yes | Keep | None; this is the most useful table for a newcomer. Consider placing it right after 4.3 heading |
| Table 5 chain of tests | 10 | Yes but dense | Cited p2 and p9 | Fix: move earlier | Put at start of Section 6 (or end of Section 5 before codes are used); add the fresh-evening replication; this is the reader's map |
| Table 6 Lyft rules levels | 13 | Yes | Yes | Keep | Columns "Not r." and "Book." abbreviations are explained in caption; fine |
| Table 7 rules under greedy | 14 | Yes | Yes | Shorten if Fig F is added | Keep only "Rule effect" and "vs C alone" with bookings; or move to appendix |
| Table 8 threshold sweep | 15 | Yes | Yes | Move to appendix if Fig H is added | Rename "Gain" to "Average gain per booking"; add a column for marginal gain since text uses it |
| Table 9 AI use | 18 | Yes | Yes | Fix | Remove "team has still to read and revise" |
| Table 10 compute per test | 19 | Yes | Yes | Keep in appendix | None |
| Table 11 failed checks | 19 | Yes | Yes | Keep in appendix | None |
| Table 12 M8 effects | 20 | Yes | Yes | Keep in appendix | None |
| Table 13 gain per booking | 20 | Yes | Only via "Tables 12 to 14" | Keep in appendix | None |
| Table 14 cancel share | 20 | Yes | Yes | Keep in appendix | None |

### The three new deck charts

- **Fig F, greedy vs optimizer** (`fig_f_greedy_vs_optimizer.png`). Put it in Section 6.5 next to
  "Re-planning priced in Lyft bookings". It turns the best single sentence in the report into one
  picture. With it, Table 7 can shrink to the two interval columns or move to an appendix.
  Fixes before use: (a) the title "Greedy needs about 11 Lyft bookings per 100 to beat the
  optimizer" overclaims; it beats the optimizer *with no Lyft*. Use "... to match the MILP without
  Lyft". (b) The report says "MILP" or "C"; the chart says "optimizer". Pick one. (c) Add the two
  elapsed-wait points under greedy (R1(10) at 10.7 bookings did not beat C alone); without them the
  claim "the fewest bookings of any rule that did" cannot be read off the chart. (d) Strip the
  slide title and right-hand prose into a report caption. (e) No intervals: add the -4.8 [-6.2,
  -3.5] interval as a bar on the greedy R2(15) point, or say "means only" in the caption.
- **Fig G, all three at once** (`fig_g_all_at_once.png`). Put it in Section 6.4 under "All three
  worse at once". M9-J currently has no figure and no table; its numbers are spread over the bottom
  of p13 and the top of p14. This is the chart that most needs to exist. Fixes: (a) "guesses" and
  "bad" are slide words; use "assumptions" and "worse". (b) The "Impatient riders only" square for
  After 15 min is hidden behind the diamond; nudge it or note it. (c) Positive is better here,
  as in Fig 10; fine if the report unifies on that. (d) Add the strict-version caveat for R3(2)
  (upper bound +0.02) to the caption. With it, the "Reading" paragraph in 6.4 can drop most numbers.
- **Fig H, thresholds** (`fig_h_thresholds.png`). Put it in Section 6.5, "The threshold is a dial".
  It shows the diminishing-returns shape far better than Table 8. Move Table 8 to Appendix E.
  Fixes: (a) It uses 29 evenings, so R2(15) and R3(2) are 17.6 and 15.7, not Table 6's 17.5 and
  15.6; say so in the caption. (b) No intervals; add the caption line "means; intervals in Table 8".
  (c) Label which family is which on the lines themselves, not only in the right-hand legend.

## 4. Flow and length

- Order of sections is right (question, data, model, judging rules, results, failures, limits,
  conclusion). The problem is placement inside sections.
- Table 5 must come before the first M-code. That one move fixes most of the "lost in codes" issue.
- Computing time is told in: 6.2 (p10 to p11), "Compute and run integrity" (p11), Section 7 "Busy
  full evenings" (p15), Section 8 bullet "Solve time is not simulated" (p16), Appendix D (p18 to p19)
  with Table 10. "23.3 hours" appears four times. Keep: one paragraph in 6.2 with Fig 8, one bullet
  in Section 8, details in Appendix D. Cut "Compute and run integrity" from 6.2 to one sentence
  pointing to Appendix D.
- Failed checks are told in: Section 5 "Stopping rules and failed checks" (p8), 6.2 (p11), Section 7
  "A run check that blamed the dispatcher" (p15), Appendix D (p19). Keep the Section 5 rule
  statement and Appendix D. In Section 7 keep two sentences and the lesson. Delete from 6.2.
  Placement in Appendix D is right and the explanation there is clear.
- Audit detail to move to Appendix D: git commit e84f73b, 02:41 ET, SHA-256 prefix, code
  fingerprint 1f318cef8ad4, "Decision status" paragraph, laptop sleep and hibernation.
- Appendix D item (1) "Busy nights" repeats 6.2 nearly word for word.
- Section 7 "Earlier lessons (midterm)" can be cut; Appendix C covers the midterm.
- Net: about one page can come out of the body with no loss, which pays for Figs G and H.

## 5. Top 10 fixes, ranked

1. **p18, Table 9 last row.** Delete "this report is an AI-drafted first revision that the team has
   still to read and revise". Replace with "AI drafted the text; the team read, revised and approved
   the final version" once that is true.
2. **Move Table 5 to the start of Section 6 (or end of Section 5 before p8's "For the first benchmark
   (M5b)").** Add a one-line lead: "We refer to each test by its code in Table 5." Add the fresh-
   evening replication (r30 to r59, -7.60 / -10.72) as a row or under M5d.
3. **Decision-log codes.** At first use (p7, "D-60") add a footnote: "D-nn and P-nn refer to entries
   in the project decision log." Then delete D-codes wherever the sentence reads the same without
   them (p7, p9, p14, p15, p18).
4. **Add Fig G to Section 6.4** under "All three worse at once", with caption "One assumption worse
   (impatient riders) and all three worse together, five vans, 30 evenings. Positive is better.
   Bars: 95% paired interval for the joint case. R3(2)'s interval excludes 0 only in the main
   version (strict upper bound +0.02). Exploratory." Then trim the paragraph's numbers.
5. **Unify sign conventions.** One sentence in Section 5: "In figures, positive means the rule (or
   MILP) reaches more riders; in tables, differences are A minus B and negative is better." Flip
   Fig 6 and Fig 8 to match Fig 10, or flip Fig 10 to match Figs 6 and 8. Then delete the
   per-caption sign warnings in Fig 10 and Table 12.
6. **Add Fig F to Section 6.5** at "Re-planning priced in Lyft bookings", retitled "Greedy needs about
   11 Lyft bookings per 100 to match the MILP without Lyft", with R1(10) and R1(15) points added.
   Reduce Table 7 to its two interval columns or move it to Appendix E.
7. **Add Fig H to Section 6.5** at "The threshold is a dial" and move Table 8 to Appendix E. Rename
   "Gain" to "Average gain per booking" and state in the text: "The extra gain per extra booking
   (the slope between neighbouring points) fell from 0.47 to 0.33."
8. **p8, define H3 at first use**: "the one confirmatory hypothesis (H3: adding a sixth van shrinks
   the rules' effects)". p15: replace "H1, H2 and H4 were not tested" with "the three hypotheses
   about burst nights, far trips and a second dispatcher were not tested". Reconcile "three
   hypotheses originally planned" (p8) with "four hypotheses" (p15).
9. **Cut the compute and failed-check repetition.** Delete "Compute and run integrity" from 6.2 except
   "All runs ran on one 16 GB laptop; Appendix D gives costs and the 38 runs that failed a
   self-check." Shorten Section 7 "Busy full evenings" and "A run check that blamed the dispatcher"
   to two sentences each. Move the git/SHA/time-stamp sentences and "Decision status" from p8 to
   Appendix D.
10. **Abstract and opening.** Cut the abstract to about 200 words: keep -6.35 [-8.65, -4.17], the
    -8.2 pp at 12.1 bookings, and the "nearly vanishes" sentence; reduce the greedy-with-Lyft and
    threshold results to one clause each. Gloss "greedy insertion" on first use. Move "In mean
    levels, six vans with no Lyft rule ..." out of the Introduction takeaway to Section 6.3 only.

Smaller fixes worth doing in the same pass: cite Table 2 (p2); write "the MILP" not "C" in Table 1;
drop the AI-review row from Table 1; remove "(xfer_hold)" from Fig 5; replace "pc = 1" (p16) with
"every rider accepts"; retitle Fig 6 so the caption does not have to argue with its own title;
replace "(see text for six)" in the Fig 9 caption; define "frozen reading" on p9.
