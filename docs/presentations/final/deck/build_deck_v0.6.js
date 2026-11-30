// Final presentation deck builder, draft v0.6 (30 Nov 2026). Team FourSight, talk on Mon 1 Dec 2026.
// v0.6: fork of v0.5 (build_deck_v0.5_lyft_addendum.js, kept) with only the edits M10 requires
// (list: reviews/changes_v0.5_to_v0.6.md): slide 19 shows the Lyft cap on full evenings
// (research_notes/m10_results_2026-11-30.md, D-68 proposed); slide 20's scope line no longer says "same" scale;
// backup B19 marks the cap work as not yet reviewed. Everything else, and every slide number, is as in v0.5.
// v0.5 (Miles, 29 Nov): two Lyft-budget slides inserted after slide 18 (MP-1).
// v0.4: round-2 review fixes (reviews/fix_list_round2.md): outcome defined early, roadmap slide 9, "how we judge
// better" slide 10 (freeze timeline moved to backup B20), native diagrams on slides 4, 6 and 8, codes off core slides.
// v0.3: rebalanced around the Lyft-rule findings (M7, M8, M9), a chain-of-tests slide, the assumptions we moved,
// the compute story, and two native diagrams approved 27 Nov (two dials, one locked; freeze-runs-analysis timeline).
// Self-contained: every number is typed here from the results notes (see numbers_check.md for each one's source,
// and research_notes/miles_lyft_budget_results.md for the two addendum slides).
// No simulation is run and no new chart image is drawn: the visuals are the five approved result figures
// (../figures/fig_a … fig_e), approved midterm figures, and native shapes, tables and tiles.
//   NODE_PATH=<dir with pptxgenjs> node docs/presentations/final/deck/build_deck_v0.5_lyft_addendum.js
// Style follows the midterm BlueJayStyle deck (designer assets in ./assets, copied from that deck).
const path = require("path");
const pptxgen = require("pptxgenjs");

const HERE = __dirname;
const REPO = path.join(HERE, "..", "..", "..", "..");
const ASSET = (f) => path.join(HERE, "assets", f);
const RFIG = (f) => path.join(HERE, "..", "figures", f);                       // final result figures
const MFIG = (f) => path.join(REPO, "docs", "presentations", "midterm", "figures", f); // midterm method figures
const OUT = path.join(HERE, "BlueJay_Final_draft_v0.6.pptx");

// BlueJayStyle palette (measured from the restyled midterm deck)
const C = { navy: "1B2540", blue: "2681AC", deep: "002D72", band: "BBDDEA", coral: "ED5D62", green: "82B134",
  yellow: "EDBE43", ink: "1E2933", muted: "5B6670", faint: "8A939B", line: "D5DADF", tint: "EEF1F4",
  paleBlue: "E6F2F8", paleCoral: "FDF0F0", paleLilac: "EEE8F6", white: "FFFFFF", grey: "6B7280" };
const FONT = "Calibri";
// Evidence labels, as in the midterm (soft pill, dark text). v0.3 adds the three result kinds.
const EVID = { OBSERVED: ["E3E8EE", "1E2933"], DERIVED: ["DCEBFA", "1B4F8A"], ASSUMED: ["FDE3D3", "8E3A0E"],
  SIMULATED: ["DDF3EA", "0F6B4B"], DESIGNED: ["E8E4FA", "3F2F9E"],
  CONFIRMATORY: ["D6EAF5", "124A75"], SENSITIVITY: ["FCEFC7", "7A5A00"], EXPLORATORY: ["EDE7F6", "4B2E83"] };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5 in
pres.title = "When should Night Ride hand a waiting rider to Lyft? Final presentation, draft v0.6";
pres.author = "Team FourSight";
pres.company = "Johns Hopkins University";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

pres.defineSlideMaster({ title: "CONTENT", background: { path: ASSET("bg_content.png") }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.4, y: 0.08, w: 10.9, h: 0.84, fontSize: 28, bold: true,
    color: C.navy, valign: "middle", align: "center", fontFace: FONT }, text: "" } }] });
pres.defineSlideMaster({ title: "SECTION", background: { path: ASSET("bg_plain.png") }, objects: [
  { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 0.9, w: 11.7, h: 1.0, fontSize: 36, bold: true,
    color: C.navy, fontFace: FONT }, text: "" } }] });

// ---------- helpers ----------
let n = 0;
const SCRIPT_ANCHOR = () => "s" + String(n).padStart(2, "0");
function txt(s, text, o) {
  s.addText(text, Object.assign({ isTextBox: true, fontFace: FONT, fontSize: 18, color: C.ink, margin: 0.05, valign: "top" }, o));
}
function notes(s, keyPoints, sources) {
  s.addNotes(`Script: speaking_script.md#${SCRIPT_ANCHOR()}. Handbook: slide_explanations.md#${SCRIPT_ANCHOR()}.\n\n` +
    `KEY POINTS\n${keyPoints.map((k) => "- " + k).join("\n")}\n\nSOURCES\n${sources.map((k) => "- " + k).join("\n")}`);
}
function footer(s, src, label) {
  if (src) txt(s, "Source: " + src, { x: 0.4, y: 7.08, w: 11.3, h: 0.3, fontSize: 9.5, color: C.faint, valign: "middle" });
  txt(s, label || String(n), { x: 12.1, y: 7.08, w: 0.85, h: 0.3, fontSize: 10, color: C.faint, align: "right", valign: "middle", margin: 0 });
}
function content(title) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  n++;
  s.addText(title, { placeholder: "title" });
  return s;
}
function takeaway(s, text, o) {
  const b = Object.assign({ x: 0.9, y: 6.38, w: 11.53, h: 0.62 }, o || {});
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: b.x, y: b.y, w: b.w, h: b.h, rectRadius: 0.08, fill: { color: C.navy }, line: { color: C.navy } });
  txt(s, text, { x: b.x + 0.15, y: b.y, w: b.w - 0.3, h: b.h, fontSize: b.fontSize || 19, bold: true, color: C.white, align: "center", valign: "middle" });
}
function figure(s, file, y, h, x, keep) { // result figures are 16:9 (2666 x 1500)
  // keep < 1 crops the figure's bottom footnote line (it carries internal test codes); the slide states the scope instead
  const w = h * 2666 / 1500;
  const o = { path: RFIG(file), x: x === undefined ? (13.333 - w) / 2 : x, y, w, h };
  if (keep) o.sizing = { type: "crop", x: 0, y: 0, w, h: h * keep };
  s.addImage(o);
}
function box(s, x, y, w, h, fill, lineColor, dash) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill },
    line: { color: lineColor || fill, width: lineColor ? 1.5 : 0.75, dashType: dash || "solid" } });
}
function evid(s, kind, x, y, w) {
  const [f, c] = EVID[kind]; w = w || 1.3;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.3, rectRadius: 0.15, fill: { color: f }, line: { color: f } });
  txt(s, kind, { x, y, w, h: 0.3, fontSize: 10.5, bold: true, color: c, align: "center", valign: "middle", margin: 0 });
}
// Evidence pill in the left margin of a figure slide, with a short scope line under it.
function kindNote(s, kind, line, y) {
  evid(s, kind, 0.45, y || 1.2, 1.55);
  if (line) txt(s, line, { x: 0.4, y: (y || 1.2) + 0.36, w: 1.65, h: 1.3, fontSize: 11, color: C.muted, align: "center" });
}
function tile(s, x, y, w, h, head, body, color, o) {
  box(s, x, y, w, h, C.white, color || C.blue);
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h: 0.12, fill: { color: color || C.blue }, line: { color: color || C.blue } });
  txt(s, [{ text: head, options: { bold: true, fontSize: (o && o.headSize) || 24, color: color === C.grey ? C.ink : (color || C.blue), breakLine: true } },
    { text: body, options: { fontSize: (o && o.bodySize) || 20, color: C.ink } }],
    { x: x + 0.15, y: y + 0.2, w: w - 0.3, h: h - 0.3, valign: "top", align: (o && o.align) || "left" });
}
function line(s, x1, y1, x2, y2, color, width, o) { // straight line between two points
  const flip = (x2 - x1) * (y2 - y1) < 0;
  s.addShape(pres.shapes.LINE, Object.assign({ x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1),
    flipH: flip, line: { color, width: width || 1.5 } }, o || {}));
}
const hdr = (t) => ({ text: t, options: { bold: true, color: C.white, fill: { color: C.navy } } });
const TB = { fontFace: FONT, color: C.ink, border: { type: "solid", pt: 0.75, color: C.line }, valign: "middle" };
const KIND = (k) => ({ text: k.toLowerCase(), options: { bold: true, color: EVID[k][1], fill: { color: EVID[k][0] } } });

// =====================================================================================================
// 1 TITLE
let s = pres.addSlide();
n++;
s.background = { path: ASSET("bg_plain.png") };
s.addImage({ path: ASSET("title_art.png"), x: 6.9, y: 0.35, w: 6.1, h: 6.1 * 938 / 1677 });
s.addImage({ path: ASSET("logo_4sight.png"), x: 0.2, y: 0.1, w: 4.2, h: 4.2 * 938 / 1677 });
txt(s, "When should Night Ride hand a waiting rider to Lyft?", { x: 0.6, y: 2.2, w: 6.4, h: 1.9, fontSize: 36, bold: true, color: C.navy, valign: "bottom" });
txt(s, "And when does an optimizer beat a simple dispatcher?", { x: 0.6, y: 4.15, w: 6.4, h: 0.9, fontSize: 20, color: C.blue });
txt(s, [{ text: "Team FourSight: Irfan Setiadi, Miles Zhou, Youzhi Zhang, Vignesh Rajesh Babu", options: { breakLine: true } },
  { text: "EN.553.402/602 Research and Design in Mathematics: Data Mining · Prof. Anthony J. Kearsley", options: { breakLine: true } },
  { text: "Final presentation · 1 December 2026 · draft v0.4", options: {} }],
  { x: 0.6, y: 5.55, w: 12.2, h: 1.2, fontSize: 14, color: C.ink });
notes(s, ["Opens with the decision the study is about, then the instructor's question.", "Draft title; the designer owns the final title slide (the midterm used three intro slides: logo, team, title)."],
  ["Research question: docs/technical/decision_log.md D-26.", "Instructor's question: decision_log.md D-60 (proposal feedback, point 2).", "Artwork and logo: midterm BlueJayStyle deck (designer assets)."]);

// 2 THE PROBLEM
s = content("Night riders wait, and many end up in Lyft");
txt(s, [{ text: "Night Ride: Hopkins' evening van service, booked on request. When vans fall behind, a dispatcher can send a Lyft.", options: { fontSize: 17, breakLine: true } },
  { text: "April 2026, Homewood campus (service dashboards)", options: { fontSize: 15, color: C.muted } }],
  { x: 0.9, y: 1.0, w: 11.5, h: 0.8, fontSize: 18, color: C.ink, align: "center", valign: "middle" });
const prob = [["18+ min", "waited by 1 in 10 riders who were picked up, on an average April day", C.coral],
  ["47%", "of all requests ended marked \"Canceled\"", C.yellow],
  ["1 in 4", "riders rode in a Lyft, not a Night Ride van (24.5%)", C.blue]];
prob.forEach(([big, small, col], i) => {
  const x = 0.9 + i * 3.93;
  box(s, x, 1.85, 3.6, 3.6, C.white, col);
  txt(s, big, { x, y: 2.05, w: 3.6, h: 1.3, fontSize: 54, bold: true, color: col === C.yellow ? "B8860B" : col, align: "center", valign: "middle" });
  txt(s, small, { x: x + 0.25, y: 3.45, w: 3.1, h: 1.6, fontSize: 18, align: "center" });
  evid(s, "OBSERVED", x + 1.15, 5.05, 1.3);
});
takeaway(s, "Each Lyft trip is a ride Hopkins pays for. So when to hand a rider to Lyft is a real decision.", { y: 5.95 });
footer(s, "April 2026 TransLoc dashboards: wait p11 (mean daily 90th percentile 18.2 min), status p07, ridership p10. docs/evidence/briefs/.");
notes(s, ["What Night Ride is: Hopkins' on-request evening van service. The JHU page says a dispatcher sends the Lyft when one is used (scenario_methodology.md §3 table; D-43). The dashboards are TransLoc's (the vendor dispatch software).",
  "Today's practice: the shuttle office's stated rule (about 14 min without a van assignment) is unverified and was not modelled (decision log P-13). If asked, say so.",
  "Three April facts, all observed from the dashboards (aggregates only; no trip records).",
  "18+ min: the daily 90th-percentile wait to pickup averages 18.2 min over April (range 16.9 to 21.2). It covers riders who were picked up only.",
  "47%: 23,843 of 50,297 requests ended 'Canceled' (the label also hides transfers to Lyft).",
  "1 in 4: Lyft carried 24.5% of the 44,374 riders.",
  "Hopkins' cost per Lyft trip is unknown to us, so we count bookings, not dollars (D-45)."],
  ["docs/evidence/briefs/p11_wait.md (summary numbers).", "docs/evidence/briefs/p07_status.md; docs/presentations/midterm/v0.4/derived/numbers.json (50,297 requests, 23,843 canceled).",
    "docs/evidence/briefs/p10_vanlyft.md (44,374 riders; Lyft 24.5%).", "decision_log.md D-45 (no money in the model)."]);

// 3 TWO QUESTIONS, TWO DIALS (native diagram approved 27 Nov)
s = content("Two questions, two dials");
tile(s, 0.9, 1.08, 5.6, 1.62, "Our question", "Which rules for handing a waiting rider to Lyft reach more riders, and how many Lyft trips do they cost?", C.blue, { bodySize: 17, headSize: 20 });
tile(s, 6.83, 1.08, 5.6, 1.62, "Prof. Kearsley's question", "When does an optimizer that re-plans every van beat a simple greedy dispatcher?", C.navy, { bodySize: 17, headSize: 20 });
box(s, 0.9, 2.8, 11.53, 0.52, C.paleBlue);
txt(s, [{ text: "“Better” in this talk: ", options: { bold: true, color: C.navy } },
  { text: "fewer ride requests not reached within 20 minutes. A van or a Lyft at the curb counts as reached.", options: {} }],
  { x: 1.0, y: 2.8, w: 11.33, h: 0.52, fontSize: 17, align: "center", valign: "middle" });
// left: the van dispatcher dial, locked on the optimizer
box(s, 0.9, 3.45, 5.6, 2.8, C.tint);
const LX = 2.05, LY = 5.05, LR = 0.72;
s.addShape(pres.shapes.OVAL, { x: LX - LR, y: LY - LR, w: 2 * LR, h: 2 * LR, fill: { color: C.white }, line: { color: C.navy, width: 3 } });
[[135, C.grey], [45, C.deep]].forEach(([a, col]) => {
  const tx = LX + (LR + 0.02) * Math.cos(a * Math.PI / 180), ty = LY - (LR + 0.02) * Math.sin(a * Math.PI / 180);
  s.addShape(pres.shapes.OVAL, { x: tx - 0.09, y: ty - 0.09, w: 0.18, h: 0.18, fill: { color: col }, line: { color: col } });
});
txt(s, "greedy", { x: 0.95, y: 3.62, w: 1.15, h: 0.36, fontSize: 15, color: C.grey, align: "center", valign: "middle" });
txt(s, "optimizer", { x: 2.05, y: 3.62, w: 1.3, h: 0.36, fontSize: 15, bold: true, color: C.deep, align: "center", valign: "middle" });
line(s, LX, LY, LX + 0.6 * Math.cos(45 * Math.PI / 180), LY - 0.6 * Math.sin(45 * Math.PI / 180), C.navy, 4);
s.addShape(pres.shapes.OVAL, { x: LX - 0.1, y: LY - 0.1, w: 0.2, h: 0.2, fill: { color: C.navy }, line: { color: C.navy } });
s.addShape(pres.shapes.OVAL, { x: 2.55, y: 5.4, w: 0.3, h: 0.36, fill: { type: "none" }, line: { color: C.coral, width: 3.5 } });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 2.46, y: 5.58, w: 0.48, h: 0.38, rectRadius: 0.05, fill: { color: C.coral }, line: { color: C.coral } });
txt(s, [{ text: "Van dispatcher", options: { bold: true, fontSize: 21, color: C.navy, breakLine: true } },
  { text: "Locked on the optimizer: we settle it first, then keep it fixed while the Lyft rule changes.", options: { fontSize: 16, breakLine: true } },
  { text: "Unlocked once near the end, as a check.", options: { fontSize: 14, color: C.muted, italic: true } }],
  { x: 3.3, y: 3.6, w: 3.1, h: 2.5, valign: "middle" });
// right: the Lyft rule dial, turning (no position is preferred before the results)
box(s, 6.83, 3.45, 5.6, 2.8, C.paleBlue);
const DX = 7.95, DY = 5.12;
s.addShape(pres.shapes.OVAL, { x: DX - 0.72, y: DY - 0.72, w: 1.44, h: 1.44, fill: { color: C.white }, line: { color: C.blue, width: 3 } });
const RULE5 = [["1", "Never (vans only)", C.grey], ["2", "After 10 min", C.grey], ["3", "After 15 min", C.grey],
  ["4", "Predicted wait over 15 min", C.blue], ["5", "Lyft sooner by 2 min", C.blue]];
[160, 125, 90, 55, 20].forEach((a, i) => {
  const r = 0.95, cx = DX + r * Math.cos(a * Math.PI / 180), cy = DY - r * Math.sin(a * Math.PI / 180);
  s.addShape(pres.shapes.OVAL, { x: cx - 0.15, y: cy - 0.15, w: 0.3, h: 0.3, fill: { color: RULE5[i][2] }, line: { color: RULE5[i][2] } });
  txt(s, RULE5[i][0], { x: cx - 0.15, y: cy - 0.15, w: 0.3, h: 0.3, fontSize: 12, bold: true, color: C.white, align: "center", valign: "middle", margin: 0 });
});
s.addShape(pres.shapes.CIRCULAR_ARROW, { x: DX - 0.45, y: DY - 0.45, w: 0.9, h: 0.9, fill: { color: C.blue }, line: { color: C.blue } });
txt(s, [{ text: "Lyft rule", options: { bold: true, fontSize: 21, color: C.navy, breakLine: true } },
  { text: "We turn it through five rules:", options: { fontSize: 14, color: C.muted, breakLine: true } },
  ...RULE5.map(([k, t], i) => ({ text: `${k}  ${t}`, options: { fontSize: 15, color: C.ink, breakLine: i < 4 } }))],
  { x: 9.05, y: 3.55, w: 3.3, h: 2.6, valign: "middle" });
takeaway(s, "First we settle the van dispatcher. Then we turn only the Lyft rule.", { y: 6.4 });
footer(s, "decision_log.md D-26 (research question), D-60 (instructor's proposal feedback, point 2), D-25, D-51; design_decisions.md §2.");
notes(s, ["Question 1 is the team's research question (D-26): Lyft transfer rules with the van dispatcher held fixed, judged on riders and on resource use (Lyft bookings).",
  "Question 2 is the instructor's open question from the proposal feedback (point 2): when does the optimizer beat greedy? D-60 widened M5 to answer it.",
  "The diagram (approved 27 Nov; needle fixed 28 Nov): two dials. The van dispatcher dial points at and is locked on the optimizer once M5b settles it (D-51 confirmation, approved 27 Nov). The Lyft rule dial turns through the five rules. Varying both at once would confound them (design decision 2).",
  "“Better” (on the slide): the primary measure, share of all requests not reached by a vehicle (van or Lyft, curb arrival) within 20 min; riders who cancel count as not reached (D-50; scenario_methodology.md §7c). So a Lyft that reaches the curb within 20 min of the request counts as reached; the clock is not reset by a transfer.",
  "Neither rule position is preferred on the slide: the right dial has no pointer, and rules 4 and 5 are not highlighted before any result.",
  "Unlocked once near the end: M9 part G re-ran the Lyft rules under greedy to ask whether the rule finding depends on the optimizer (exploratory, D-67).",
  "Order of the talk: question 2 first (it settles which dispatcher we hold fixed), then question 1."],
  ["decision_log.md D-25, D-26, D-51 (confirmation, approved 27 Nov), D-60, D-67.", "docs/presentations/final/design_decisions.md §2 (hold the dispatcher fixed) and §5 (greedy baseline)."]);

// 4 EVENINGS FROM AGGREGATES
s = content("We built evenings from April's totals");
// native bar chart: requests per clock hour, identical in every built evening
txt(s, "Requests per hour, the same in every evening", { x: 0.7, y: 1.25, w: 7.6, h: 0.4, fontSize: 17, bold: true, color: C.navy, align: "center" });
const BASE = 4.75;
line(s, 0.95, BASE, 8.05, BASE, C.muted, 1);
[["6 to 7 pm", 64], ["7 to 8 pm", 50], ["8 to 9 pm", 54]].forEach(([lab, v], i) => {
  const bx = 1.3 + i * 2.25, bh = v * 2.8 / 64;
  s.addShape(pres.shapes.RECTANGLE, { x: bx, y: BASE - bh, w: 1.6, h: bh, fill: { color: C.blue }, line: { color: C.blue } });
  txt(s, String(v), { x: bx, y: BASE - bh - 0.5, w: 1.6, h: 0.45, fontSize: 24, bold: true, color: C.navy, align: "center", valign: "bottom" });
  txt(s, lab, { x: bx - 0.2, y: BASE + 0.05, w: 2.0, h: 0.38, fontSize: 16, color: C.ink, align: "center" });
});
txt(s, "Random in each evening: when each request comes, where it goes, how many ride together.", { x: 0.7, y: 5.2, w: 7.6, h: 0.6, fontSize: 15, color: C.muted, align: "center" });
tile(s, 8.65, 1.3, 3.8, 1.55, "No trip records", "April gives monthly totals and charts only, so we cannot replay real nights.", C.grey, { bodySize: 17, headSize: 20 });
tile(s, 8.65, 3.0, 3.8, 2.25, "30 built evenings", "6 pm to 9 pm, 168 requests, 5 vans. A busy version has 219. Every policy runs on the same evenings.", C.blue, { bodySize: 17, headSize: 20 });
evid(s, "DERIVED", 8.65, 5.4, 1.3);
takeaway(s, "Synthetic evenings that match April's totals, not real nights.", { y: 5.95 });
footer(s, "research_notes/m4_l6_build_2026-11-10.md; decision_log.md D-02, D-36. Bars drawn natively from the M4 counts.");
notes(s, ["Following Prof. Kearsley's first note: gather sufficient statistics from the aggregates and build synthetic data consistent with them.",
  "The bars: requests in each clock hour of every built evening, 64 / 50 / 54 = 168. They are fixed counts; inside each hour the request times are uniform random, and origin-destination and party size are drawn per request (M4 'How a night is drawn').",
  "Volume per hour: 5 vans × requests per van-hour = 64.25, 50.50, 53.55, rounded to 64 / 50 / 54 = 168 (derived, provisional). The midterm chart showed this rounding; v0.4 draws plain bars instead.",
  "Busy pattern: load × 1.3 gives 83 / 66 / 70 = 219 requests.",
  "Each evening's requests, places and hidden rider draws are frozen with content hashes; the 6-van evenings reuse the 5-van requests exactly (D-37).",
  "The first-hour tests (optimizer vs greedy) use the first 64 requests (normal) or 83 (busy) of each evening."],
  ["research_notes/m4_l6_build_2026-11-10.md.", "decision_log.md D-02, D-36, D-37.", "design_decisions.md §1."]);

// 5 ASSUMPTIONS
s = content("Some rider behaviour we had to assume");
s.addImage({ path: MFIG("f4_assumed.png"), x: (13.333 - 9.3) / 2, y: 1.1, w: 9.3, h: 9.3 * 526 / 1241 });
txt(s, "Dashed lines: median patience 18 min; Lyft median 8 min, and 1 in 10 Lyfts take over 15 min. XL: a party of 5 rides in a large Lyft.",
  { x: 0.9, y: 5.08, w: 11.53, h: 0.4, fontSize: 14, color: C.muted, align: "center", valign: "middle" });
evid(s, "ASSUMED", 0.9, 5.66, 1.3);
txt(s, "Patience, Lyft delay, and that every rider accepts a Lyft offer: our guesses, not Hopkins data. Slides 15 to 17 move them.", { x: 2.35, y: 5.52, w: 10.1, h: 0.6, fontSize: 17, color: C.ink, valign: "middle" });
takeaway(s, "We compare policies with each other. The exact levels depend on these guesses.", { y: 6.32 });
footer(s, "decision_log.md D-38, D-39, D-43; research_notes/m4_l6_build_2026-11-10.md (patience median 18 min, Lyft delay median 8 min); midterm figure f4_assumed.");
notes(s, ["Left panel, party size: how many riders share one booking. Most bookings are one rider; the shape is assumed, its average comes from April (derived). XL: a party of 5 rides together in a large Lyft (D-33).",
  "Middle panel: the share of riders still willing to wait after a given time; half are gone by 18 min. When a rider's patience runs out before any vehicle reaches the curb, the rider cancels. That is how cancellations arise in the model.",
  "Right panel: time from booking a Lyft to its arrival. Dashed lines: the median, 8 min, and the 90th percentile, 15 min (1 in 10 Lyfts take longer).",
  "Patience: each rider gets a hidden deadline; median 18 min. This is a placeholder, not a measured behaviour.",
  "Lyft delay from booking to curb: median 8 min (P90 about 15 min). Ordering lag 2 min. Every rider accepts a Lyft offer in the base case.",
  "The dispatcher never sees the hidden draws; the simulator applies them only when events happen.",
  "Slide 15 lists every assumption we moved and how far; slides 16 and 17 show what happened."],
  ["decision_log.md D-38 (group sizes), D-39 (patience), D-43 (Lyft model).", "research_notes/m4_l6_build_2026-11-10.md check 2 (patience median 1,080 s; Lyft delay median 480 s, P90 900 s).",
    "Figure: docs/presentations/midterm/figures/f4_assumed.png (midterm)."]);

// 6 TWO DISPATCHERS
s = content("Two ways to dispatch the vans");
txt(s, [{ text: "Illustration: ", options: { bold: true, color: C.navy } }, { text: "van A was on its way to rider 1. A new request, rider 2, comes in near van A.", options: {} }],
  { x: 0.9, y: 1.08, w: 11.53, h: 0.45, fontSize: 18, align: "center", valign: "middle" });
function lane(y, van, stops, note) { // one van's planned pickups, left to right
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.55, y: y - 0.21, w: 1.0, h: 0.42, rectRadius: 0.06, fill: { color: C.navy }, line: { color: C.navy } });
  txt(s, van, { x: 6.55, y: y - 0.21, w: 1.0, h: 0.42, fontSize: 14, bold: true, color: C.white, align: "center", valign: "middle", margin: 0 });
  line(s, 7.6, y, 9.9, y, C.line, 2.5);
  stops.forEach((r, i) => {
    const col = r === "2" ? C.coral : C.blue, cx = 8.05 + i * 0.85;
    s.addShape(pres.shapes.OVAL, { x: cx - 0.24, y: y - 0.24, w: 0.48, h: 0.48, fill: { color: col }, line: { color: C.white, width: 1 } });
    txt(s, r, { x: cx - 0.24, y: y - 0.24, w: 0.48, h: 0.48, fontSize: 16, bold: true, color: C.white, align: "center", valign: "middle", margin: 0 });
  });
  if (note) txt(s, note, { x: 10.0, y: y - 0.22, w: 2.35, h: 0.44, fontSize: 13, color: C.muted, valign: "middle" });
}
[[1.68, "Optimizer", "Every 2 minutes, and at every new request or cancellation, re-plans all vans. Picks the best plan among its candidate routes.", C.deep, C.paleBlue,
  [["Van A", ["2"], "rider 2 first"], ["Van B", ["1"], "rider 1 moved"]]],
 [3.88, "Greedy", "Puts each new request in its cheapest spot when it arrives. Never moves an earlier request again.", C.grey, C.tint,
  [["Van A", ["1", "2"], "rider 1 stays"], ["Van B", [], ""]]]].forEach(([y, head, body, col, fill, lanes]) => {
  box(s, 0.9, y, 11.53, 2.02, fill, col);
  txt(s, [{ text: head, options: { bold: true, fontSize: 22, color: col === C.grey ? C.ink : col, breakLine: true } }, { text: body, options: { fontSize: 17 } }],
    { x: 1.1, y: y + 0.1, w: 5.25, h: 1.82, valign: "middle" });
  lanes.forEach(([van, stops, note], i) => lane(y + 0.62 + i * 0.8, van, stops, note));
});
takeaway(s, "Same simulator, costs and evenings. The only difference: the optimizer may revisit earlier choices.", { y: 6.1, fontSize: 18 });
footer(s, "decision_log.md D-25, D-51, D-52, D-60; design_decisions.md §3, §5. Native illustration, not a simulated case.");
notes(s, ["The picture is an illustration, not a simulated case: a new request arrives; greedy slots it into the cheapest spot and leaves every earlier assignment as it was; the optimizer re-plans every van and may hand rider 1 to another van.",
  "The optimizer (dispatcher C in our files) is a route-selection model, solved exactly on slide 7: for each van it builds candidate routes with up to K = 3 new pickups, each with its best stop order (including the drop order of riders already aboard), and HiGHS picks one route per van. The formulation is on the next slide.",
  "This replaced the node-arc model in the proposal, which is too slow to re-solve every two minutes (design decision 3).",
  "Say 'best among its candidate routes', never just 'optimal' or 'exact': every re-plan is proven optimal over its candidate set (M6: 1,591 of 1,591), not over all routes and not over the evening.",
  "Greedy (G) is cheapest insertion on arrival that never reassigns; it shares C's simulator, cost function and ride guardrail.",
  "G is not Hopkins' dispatcher: the real TransLoc system also re-plans (D-25). C is not a model of TransLoc either."],
  ["decision_log.md D-25, D-51 (update), D-52 and amendment, D-60.", "design_decisions.md §3, §5.", "research_notes/m6_results_2026-11-24.md §1 (1,591 of 1,591).",
    "Diagram: native shapes (v0.4); the midterm route-scoring example f6_example.png is no longer used."]);

// 7 THE MILP CORE
function math(str, o) { // "c_{vk}" becomes c with subscript vk
  const runs = [];
  str.split(/(_\{[^}]*\})/).forEach((part) => {
    if (!part) return;
    const m = part.match(/^_\{([^}]*)\}$/);
    runs.push(m ? { text: m[1], options: Object.assign({ subscript: true }, o) } : { text: part, options: Object.assign({}, o) });
  });
  return runs;
}
s = content("The optimizer's core: one route per van");
txt(s, "At each re-plan, every van takes one of its candidate routes, or a request waits for the next re-plan at a price. The cheapest total wins.",
  { x: 0.9, y: 1.2, w: 11.53, h: 0.85, fontSize: 20, color: C.ink, align: "center", valign: "middle" });
box(s, 1.9, 2.15, 9.53, 2.25, C.paleBlue, C.blue);
const FM = { fontFace: "Cambria Math", fontSize: 24, color: C.navy };
txt(s, [
  ...math("minimise   Σ_{v} Σ_{k} c_{vk} y_{vk}  +  Σ_{r} π_{r} u_{r}", FM), { text: "", options: { breakLine: true } },
  ...math("one route per van:   Σ_{k} y_{vk} = 1", Object.assign({}, FM, { fontSize: 20, color: C.ink })), { text: "", options: { breakLine: true } },
  ...math("each waiting request served once, or it waits:   Σ_{v,k ∋ r} y_{vk} + u_{r} = 1", Object.assign({}, FM, { fontSize: 20, color: C.ink })), { text: "", options: { breakLine: true } },
  ...math("y_{vk}, u_{r} ∈ {0, 1}", Object.assign({}, FM, { fontSize: 18, color: C.ink }))],
  { x: 2.05, y: 2.2, w: 9.23, h: 2.15, align: "center", valign: "middle", paraSpaceAfter: 4 });
const key = [["y_{vk} = 1", "van v takes candidate route k: up to 3 new pickups, in the best stop order"],
  ["c_{vk}", "route cost: waiting penalty + 0.5 × riding + 0.1 per km + a penalty for rides over their limit"],
  ["u_{r} = 1", "request r waits for the next re-plan, at price π_{r}"]];
key.forEach(([sym, what], i) => {
  const y = 4.45 + i * 0.5;
  txt(s, math(sym, { fontFace: "Cambria Math", fontSize: 18, color: C.deep, bold: true }), { x: 1.9, y, w: 1.9, h: 0.42, align: "right", valign: "middle" });
  txt(s, math(what, { fontSize: 16, color: C.ink }), { x: 3.95, y, w: 8.4, h: 0.42, valign: "middle" });
});
takeaway(s, "A mixed-integer linear program (MILP). The open-source solver HiGHS solves it exactly over the candidates, every 2 min and at each event.", { y: 6.05, fontSize: 18 });
footer(s, "BlueJayNightRide_Final.tex §4.1 (draft); model_design.md §3–§5; decision_log.md D-46, D-51, D-52; m5a_compute_2026-11-10.md; m6_results §1.");
notes(s, ["Plain reading: each van gets exactly one route from its candidate list; each waiting request is either in exactly one chosen route or waits until the next re-plan (u_r = 1) at a price π_r. HiGHS finds the cheapest combination.",
  "Candidates (K = 3): for each van, every set of up to 3 waiting requests, each with the best order of all that van's stops, including drop-offs of riders already aboard. The route with only committed work is always a candidate, so a plan always exists. Capacity, pickup before drop-off and the ride guardrail are enforced while routes are built.",
  "What 'exact' means: exact over the candidate set at each decision moment (proven optimal at every moment, M6: 1,591 of 1,591). Not optimal over all routes, and not optimal for the evening; it is a rolling-horizon heuristic with no forecast of future requests.",
  "K = 3 check: on 8 sampled moments, K = 4 planned differently in 1 of 8 (2.1 points cheaper) and was about 15 to 25 times slower. Checked on 8 moments only.",
  "Prof. Kearsley, weighted or lexicographic? Weighted. A strict priority on waiting can buy a tiny wait saving with an unbounded on-board detour, and a Lyft term in the van objective could let a small cut in Lyft use buy a large increase in waiting. So the van objective is a weighted sum in passenger-minutes with a convex waiting penalty and no Lyft term; service and Lyft use are reported side by side, with no single score.",
  "The one near-lexicographic piece: the waiting price π_r = b_r + M, with M large enough that every optimal plan leaves the fewest requests waiting, and only then trades minutes. It ranks van service, not Lyft.",
  "Prof. Kearsley, time windows? There is no hard pickup window. Waiting is soft and priced from the request time (the penalty rises at 5, 10, 15 and 20 min), and a transfer never resets the clock. Ride time has a guardrail: max(25 min, 2 × direct drive + 5 min). The 15- and 20-minute targets are reporting thresholds, not constraints.",
  "Solve time is not simulated (D-46): a plan takes effect at the moment it is computed. Harmless at normal load (median 8.5 min of computing per full evening, M6); on busy nights one re-plan can take minutes (385 s median with 7 riders aboard), so busy-night results are an upper bound on what exact re-planning could achieve in real time.",
  "Details of the cost and the waiting penalty: backup B2."],
  ["docs/report/final/BlueJayNightRide_Final.tex §4.1 (draft: formulation, 'weighted, not lexicographic', 'time windows', 'what optimal means here') and Table 1.", "docs/technical/model_design.md §3 (route selection, restricted candidate set), §4.2 (weighted vs lexicographic), §5 (rolling horizon, latency rule).",
    "decision_log.md D-46 (zero simulated latency), D-51 (update), D-52 and amendments (K = 3, price π_r and M).", "research_notes/m5a_compute_2026-11-10.md, 'K = 4 coverage' (1 of 8).", "research_notes/m6_results_2026-11-24.md §1 (1,591 of 1,591; 8.5 min).", "design_decisions.md §4 (385 s with 7 aboard)."]);

// 8 LYFT RULES
s = content("Five ways to hand a rider to Lyft");
// native timeline of one rider handed to Lyft (replaces the midterm figure, which carried symbols and a code name)
const TP = [[1.3, "request"], [4.3, "decision to hand over"], [6.0, "Lyft booked"], [9.4, "Lyft at the curb"], [12.0, "drop-off"]];
line(s, 1.3, 1.95, 12.0, 1.95, C.navy, 2);
TP.forEach(([x, lab]) => {
  s.addShape(pres.shapes.OVAL, { x: x - 0.09, y: 1.86, w: 0.18, h: 0.18, fill: { color: C.navy }, line: { color: C.navy } });
  txt(s, lab, { x: x - 0.75, y: 1.1, w: 1.5, h: 0.7, fontSize: 15, color: C.ink, align: "center", valign: "bottom" });
});
[[1.3, 4.3, "waiting for a van", C.paleBlue, C.blue], [4.3, 6.0, "booking: 2 min", "E7F2DC", C.green], [6.0, 9.4, "Lyft on its way: median 8 min", "E7F2DC", C.green],
 [9.4, 12.0, "ride", C.paleLilac, "7B61B5"]].forEach(([x1, x2, lab, fill, col]) => {
  s.addShape(pres.shapes.RECTANGLE, { x: x1, y: 2.12, w: x2 - x1, h: 0.5, fill: { color: fill }, line: { color: col, width: 1 } });
  txt(s, lab, { x: x1, y: 2.12, w: x2 - x1, h: 0.5, fontSize: 14, color: C.ink, align: "center", valign: "middle", margin: 0 });
});
line(s, 1.3, 2.95, 9.4, 2.95, "7B3FB5", 2.5, { line: { color: "7B3FB5", width: 2.5, beginArrowType: "triangle", endArrowType: "triangle" } });
txt(s, "Patience clock: from the request until a vehicle reaches the curb. If it runs out first, the rider cancels.",
  { x: 0.9, y: 3.05, w: 11.53, h: 0.42, fontSize: 15, color: "5B2E8C", align: "center", valign: "middle" });
const rules = [["Never (vans only)", "no Lyft", C.white, C.grey], ["After 10 min", "already waited", C.tint, C.grey], ["After 15 min", "already waited", C.tint, C.grey],
  ["Predicted wait over 15 min", "the van's planned pickup", C.paleBlue, C.blue], ["Lyft sooner by 2 min", "van vs expected Lyft", C.paleBlue, C.blue]];
txt(s, "Look back: time already waited", { x: 3.23, y: 3.72, w: 4.46, h: 0.38, fontSize: 15, bold: true, color: C.ink, align: "center", valign: "middle" });
txt(s, "Look ahead: the predicted wait", { x: 7.89, y: 3.72, w: 4.46, h: 0.38, fontSize: 15, bold: true, color: C.deep, align: "center", valign: "middle" });
rules.forEach(([h, b, fill, col], i) => {
  const x = 0.9 + i * 2.33;
  box(s, x, 4.15, 2.13, 1.35, fill, col);
  txt(s, [{ text: h, options: { bold: true, fontSize: 17, color: col === C.blue ? C.deep : C.ink, breakLine: true } }, { text: b, options: { fontSize: 14, color: C.muted } }],
    { x: x + 0.05, y: 4.15, w: 2.03, h: 1.35, align: "center", valign: "middle" });
});
takeaway(s, "A transfer does not end the wait: the Lyft still has to arrive.", { y: 5.95 });
footer(s, "scenario_spec.md §6 (rule definitions); decision_log.md D-39, D-43; research_notes/m7_results_2026-11-24.md §3; timeline drawn natively.");
notes(s, ["The rules decide when a waiting request is moved to Lyft. The van dispatcher (the optimizer) is the same under every rule.",
  "Timeline: request; the rule decides to hand over; the Lyft is booked 2 min later (ordering lag); it reaches the curb after a random delay (median 8 min, 1 in 10 over 15 min); boarding (30 s) and a direct ride. The patience clock runs from the request until a vehicle reaches the curb (D-39); if it runs out first, the rider cancels, even after a transfer.",
  "'Never (vans only)' is the name used for the no-Lyft rule throughout; the figures say 'Never', 'no Lyft' or 'vans only' for the same rule.",
  "Codes: Never = R0; After 10 / 15 min = R1(10), R1(15); Predicted wait > 15 min = R2(15); Lyft sooner by 2 min = R3(2) (van's predicted pickup later than now + 2 min lag + 8 min typical Lyft delay + 2 min margin).",
  "'Predicted wait' for a request still waiting is its tentative ETA: the cheapest feasible single insertion into a van's plan, computed outside the solver. The predicted-wait rules read it.",
  "A sixth rule, 'after 10 min with no van assigned' (R1u(10)), made 0 transfers on the M7 evenings under the optimizer, so there it is identical to Never (M7 §3). It is mentioned, not shown. (It did fire in the midterm pilot.)",
  "The 15 and 2 are thresholds we chose; slide 18 moves them (M9 part S).",
  "The rider's patience clock keeps running after a transfer: ordering lag (2 min) plus the Lyft's travel time."],
  ["docs/technical/scenario_spec.md §6 (rules); decision_log.md D-43 (Lyft model).", "docs/technical/model_design.md §3 and §5 (tentative ETA of a pending request).", "research_notes/m7_results_2026-11-24.md §3 (R1u(10): 0 transfers on the M7 evenings).", "decision_log.md D-39 (patience clock), D-43 (lag 2 min; Lyft delay median 8, P90 15)."]);

// 9 ROADMAP (v0.4: questions only; the full chain of tests is in backups B3 and B4)
s = content("Five questions, in the order we asked them");
const ROAD = [["Does the optimizer reach more riders than greedy?", C.deep], ["Is it fast enough to simulate on busy nights?", C.deep],
  ["Which Lyft rule reaches the most riders, for how many Lyft trips?", C.blue], ["Does that answer depend on the dispatcher?", C.blue],
  ["What if our guesses about riders are wrong, or the threshold moves?", C.green]];
ROAD.forEach(([q, col], i) => {
  const x = 0.75 + i * 2.43;
  box(s, x, 1.55, 2.13, 3.7, C.white, col);
  s.addShape(pres.shapes.OVAL, { x: x + 0.66, y: 1.8, w: 0.8, h: 0.8, fill: { color: col }, line: { color: col } });
  txt(s, String(i + 1), { x: x + 0.66, y: 1.8, w: 0.8, h: 0.8, fontSize: 28, bold: true, color: C.white, align: "center", valign: "middle", margin: 0 });
  txt(s, q, { x: x + 0.12, y: 2.8, w: 1.89, h: 2.3, fontSize: 19, color: C.ink, align: "center", valign: "top" });
  if (i < 4) s.addShape(pres.shapes.ISOSCELES_TRIANGLE, { x: x + 2.18, y: 3.25, w: 0.22, h: 0.3, rotate: 90, fill: { color: C.line }, line: { color: C.line } });
});
txt(s, "Questions 1 and 2: the van dispatcher.   Questions 3 to 5: the Lyft rules.", { x: 0.75, y: 5.4, w: 11.83, h: 0.45, fontSize: 16, color: C.muted, align: "center", valign: "middle" });
takeaway(s, "Each answer set up the next question.", { y: 6.1 });
footer(s, "docs/presentations/final/tests_and_compute.md §1; the full chain of tests is in backups B3 and B4.");
notes(s, ["Roadmap only: five plain questions, no answers and no test codes. Question 1 is slide 11; 2 is slide 12; 3 is slide 13; 4 is slide 14; 5 is slides 15 to 18. The full chain (question, held fixed, varied, showed, kind, with dates) is backups B3 and B4.",
  "Codes behind the questions: 1 = M5b; 2 = M5c and M5d; 3 = M7; 4 = M9 part G; 5 = M8 (one guess at a time), M9 part J (all three) and M9 part S (thresholds).",
  "M5a (10 Nov, not shown) measured the optimizer's computing time before any rider outcome was read: 3.6 min a night at base; busy about 35× slower (2.2 h median).",
  "M5b: the one preregistered optimizer-vs-greedy test is the 5-van normal row, −6.35 points [−8.65, −4.17]; the other rows are descriptive.",
  "M5c (fixed drop order) failed its frozen speed bar (median 15.2 min against 15) and cost about 2 points of riders; M5d (fixed only in vans with 6+ parties) kept riders (+0.12 [−0.68, +0.92]) but took 38 min. So the scope was narrowed to normal nights (D-51, approved 27 Nov).",
  "M6 (21 Nov, not shown) timed full evenings: median 8.5 min each, every re-plan proven optimal (1,591 of 1,591). That sized M7.",
  "M7 kind: H3 (rules matter less with a sixth van) is the one confirmatory test; the per-rule effects are pre-specified estimates, not tests.",
  "M8 is a sensitivity analysis (planned after M7 was seen). M9 is exploratory (planned after M7 and M8 were seen; no test, no multiplicity adjustment).",
  "Every test was frozen (question, nights, measure, pass mark) before its runs; next slide.",
  "Decisions D-51 (confirmation) and D-63 to D-67 were approved by the team on 27 Nov."],
  ["docs/presentations/final/tests_and_compute.md §1 (the chain of tests).", "research_notes/m5a_compute_2026-11-10.md; m5b_preview_2026-11-16.md; m5c_results_2026-11-17.md; m5d_results_2026-11-21.md; m6_results_2026-11-24.md; m7_results_2026-11-24.md; m8_results_2026-11-26.md; m9_results_2026-11-27.md.", "decision_log.md D-51, D-60 to D-67."]);

// 10 HOW WE JUDGE "BETTER" (v0.4: outcome, three rules, evidence key; the freeze timeline moved to backup B20)
s = content("How we judge “better”");
box(s, 0.9, 1.1, 11.53, 1.0, C.paleBlue, C.blue);
txt(s, [{ text: "The measure: ", options: { bold: true, color: C.navy } },
  { text: "the share of ride requests not reached within 20 minutes of asking (a van or a Lyft at the curb counts as reached; a rider who gives up does not). Lower is better. Differences are in percentage points (“points”).", options: {} }],
  { x: 1.05, y: 1.1, w: 11.23, h: 1.0, fontSize: 17, valign: "middle" });
tile(s, 0.9, 2.3, 3.65, 1.75, "Same evenings", "Every policy faces the same riders and the same random draws.", C.blue, { bodySize: 16, headSize: 19 });
tile(s, 4.84, 2.3, 3.65, 1.75, "Pass marks set first", "Each test's pass mark was frozen before its runs.", C.deep, { bodySize: 16, headSize: 19 });
tile(s, 8.78, 2.3, 3.65, 1.75, "Paired intervals", "Same-evening differences, with 95% ranges. Within ±2 points counts as “no worse”.", C.green, { bodySize: 16, headSize: 19 });
txt(s, "Tags on the result slides", { x: 0.9, y: 4.2, w: 11.53, h: 0.36, fontSize: 15, bold: true, color: C.navy });
[["CONFIRMATORY", "the pass mark was fixed before the run"], ["SENSITIVITY", "our assumptions were moved"], ["EXPLORATORY", "planned after earlier results were seen"]].forEach(([k, d], i) => {
  const y = 4.6 + i * 0.42;
  evid(s, k, 0.9, y, 1.7);
  txt(s, d, { x: 2.75, y: y - 0.04, w: 9.6, h: 0.38, fontSize: 16, color: C.ink, valign: "middle" });
});
takeaway(s, "Every pass mark was written down before its test ran.", { y: 6.05 });
footer(s, "decision_log.md D-50 (measure, margins, bootstrap), D-60; scenario_methodology.md §7c; design_decisions.md §6, §7, §10. Freeze timeline: backup B20.");
notes(s, ["The measure (D-50 approval; scenario_methodology.md §7c): share of all requests not reached by a vehicle (van or Lyft, curb arrival) within 20 min; riders who cancel count as not reached. A Lyft that reaches the curb within 20 min of the request counts as reached; a transfer does not reset the clock.",
  "Pairing: each night is run under every policy with identical requests and hidden draws (common random numbers); the 6-van case reuses the 5-van requests.",
  "Readings: 'reached more riders' (better) if the whole 95% interval of the difference is on the better side of 0. ±2 points is the margin for 'no worse' (non-inferiority) and for equivalence (whole interval within ±2). It never means 'no real difference'.",
  "Intervals: paired percentile bootstrap over whole evenings, 10,000 resamples.",
  "Tags: confirmatory = pass mark fixed before the run (M5b primary, M5c, M5d, H3 in M7); sensitivity = assumptions moved (M8, planned after M7 was seen, frozen before its runs); exploratory = planned after earlier results were seen (M9) and everything descriptive.",
  "The banner says each pass mark was written before its own test ran. It does not say later tests were planned before earlier results: M8 and M9 were planned after M7 was seen, which is why they are not confirmatory.",
  "Proof of order: every run file records the fingerprint (SHA-256) of its frozen plan; the runner would not start without one. Do not say git proves the order (B20 notes)."],
  ["decision_log.md D-50 (approval and amendments), D-60.", "docs/technical/scenario_methodology.md §7c.", "research_notes/m7_results_2026-11-24.md (10,000 resamples).", "design_decisions.md §6, §7, §10."]);

// 11 RESULT A (foundation: optimizer vs greedy)
s = content("Foundation: does the optimizer beat greedy?");
figure(s, "fig_a_gap_by_condition.png", 1.0, 4.85);
txt(s, "First hour of service, no Lyft, 30 evenings per row (26 on busy nights). Bars are 95% intervals.", { x: 0.9, y: 5.85, w: 11.53, h: 0.38, fontSize: 15, color: C.ink, align: "center", valign: "middle" });
kindNote(s, "CONFIRMATORY", "Only the 5-van normal row was the planned test.");
takeaway(s, "The optimizer reached more requests in every condition we tested, and on 27 of 30 normal nights with 5 vans.", { y: 6.32, fontSize: 18 });
footer(s, "research_notes/m5b_preview_2026-11-16.md; figure_notes.md, Figures A and B. First hour of service, synthetic nights.");
notes(s, ["Each row compares the optimizer with greedy on the same nights; right of zero means the optimizer reaches more requests within 20 minutes (Figure A was flipped on 28 Nov: positive = better). Grey band: ±2 points, the margin agreed in advance for 'no worse' (not 'no real difference'); every row is well outside it. The figure still prints 'pp' (say 'points').",
  "Signs: the results notes and backup B5 give optimizer minus greedy in the share NOT reached (negative = better), so +6 on the slide is −6.35 in the notes.",
  "What we assumed: first hour, no Lyft, same nights for both. What we varied: fleet (5 or 6 vans), load (normal or busy), the re-plan timer (B5).",
  "5 vans, normal (the one preregistered test): −6.35 [−8.65, −4.17]; optimizer 22.3% vs greedy 28.7% not reached within 20 min.",
  "6 vans, normal: −4.17 points [−5.68, −2.71], 30 nights.",
  "5 vans, busy: −12.47 [−14.78, −10.10], 26 nights under the frozen stopping rule (D-62); all 30 nights give −11.89 [−14.22, −9.48].",
  "Night by night (Figure B, backup B6): 27 better, 1 tie, 2 worse. Full evenings (M6, 5 nights, descriptive): the optimizer better on all five, by 4 to 14 points.",
  "5 vs 6 vans (exploratory, computed 26 Nov on the same 30 evenings): gap at 5 vans minus gap at 6 vans = −2.19 points [−4.53, +0.21]. The interval includes 0, so the design does not show that the lead grows from 6 to 5 vans.",
  "Busy row: different evenings, not paired with the base row. Its interval does not overlap the base row's, so a larger lead at busy load is clear descriptively, but it was not a preregistered comparison. This optimizer-vs-greedy result on busy nights stands (first hour); only the Lyft-rule results are limited to normal nights.",
  "The figure's title ('The busier each van, the more re-planning pays') is approved wording; read it as 'busy nights', not 'one van fewer'.",
  "Replicated on 30 fresh nights (M5d, descriptive): normal −7.60 [−8.85, −6.30]; busy −10.72 [−12.73, −8.80].",
  "Slide 14 puts this gap into Lyft bookings: with a predicted-wait rule, greedy beats the optimizer with no Lyft; the cheapest tested rule that does it needs 11.4 Lyft bookings per 100 requests."],
  ["research_notes/m5b_preview_2026-11-16.md (primary and all cells).", "research_notes/m5d_results_2026-11-21.md (fresh-night replication).", "research_notes/m6_results_2026-11-24.md §3.", "5 vs 6 vans: outputs/sim/m5/m5b/comparison_preview_per_night.csv, computed 26 Nov (exploratory); recorded in docs/report/final/reviews/fix_list.md.", "docs/presentations/final/figure_notes.md, Figures A and B.", "decision_log.md D-49, D-62."]);

// 12 EXACTNESS HAS A PRICE (compute)
s = content("Exactness has a price: computing time");
figure(s, "fig_c_speed_vs_riders.png", 1.1, 4.3, 0.4);
txt(s, "Busy night, 5 vans, first hour of service. Time is minutes of computing per hour of service.", { x: 0.4, y: 5.45, w: 7.65, h: 0.55, fontSize: 14, color: C.ink, align: "center", valign: "middle" });
tile(s, 8.3, 1.1, 4.6, 1.95, "61 min", "of computing per busy hour of service (normal nights: 4.5 to 8 min). One busy hour took 23 hours to simulate.", C.coral, { bodySize: 15, headSize: 24 });
tile(s, 8.3, 3.2, 4.6, 1.3, "Two speed-ups tested", "Both missed the 15-min pass mark. We kept the mark.", C.deep, { bodySize: 15, headSize: 18 });
tile(s, 8.3, 4.65, 4.6, 1.5, "What we can claim", "Optimizer vs greedy: busy nights too (first hour). Lyft rules: normal nights only.", C.green, { bodySize: 15, headSize: 18 });
evid(s, "CONFIRMATORY", 0.45, 6.0, 1.55);
txt(s, "speed-up tests, pass marks set first", { x: 2.05, y: 5.98, w: 5.9, h: 0.34, fontSize: 12, color: C.muted, valign: "middle" });
takeaway(s, "When the shortcuts failed, we kept our pass marks and narrowed the Lyft-rule claims to normal nights.", { y: 6.4, h: 0.6, fontSize: 17 });
footer(s, "tests_and_compute.md §3; m5b_run_record (23.3 h, r03); m5c_results; m5d_results; compute_constraints_2026-11-18.md (D-60 gate); figure_notes.md, Figure C.");
notes(s, ["Read the chart: each dot is one way to dispatch on a busy first hour. Left to right: computing time per hour of service (log scale). Up is better: requests reached within 20 min compared with the exact optimizer (Figure C flipped on 28 Nov). The dashed line is the 15-min pass mark.",
  "Why 15 min: the compute gate was fixed in advance (D-60, the M5a gate: median night 15 min or less, otherwise the number of nights is cut on compute alone). It is the budget that lets all the planned nights run on our one laptop; it is not an operational requirement.",
  "Busy nights, said plainly: the optimizer-vs-greedy result on busy nights (slide 11, first hour) stands. What was too slow is busy full evenings, so the Lyft-rule results (slides 13 to 18) are for normal nights only.",
  "Assumed first: exact re-planning would fit our laptop. It did on normal nights (4.5 to 8 min per first hour; 8.5 min per full evening, M6).",
  "Showed: on busy nights it did not. Median about an hour of computing per busy first hour (60.6 min), four times the 15-minute budget; the worst night (r03) took 23.3 h.",
  "Why: around minute 40 of night r03, 15 to 17 requests were open while one van carried 6 riders, and each re-plan took 9 to 12 min. Re-plans with a van carrying 6+ parties were 11% of re-plans but 65% of the time. The number of drop-off orders grows very fast with riders aboard.",
  "Varied: two speed-ups, each with a pass mark frozen first. Fixed drop order (C-F): 15.2 min, +2.08 points [+0.50, +3.78] more riders missed: failed. Fixed only in vans with 6+ parties (C-S6; the figure says 'Fixed with 6+ parties'): 38.2 min, +0.12 [−0.68, +0.92]: no measurable cost, still too slow. Greedy: instant (0.24 s), +12.47 [+10.10, +14.78].",
  "We did not move a bar after a 15.2 vs 15 miss. Consequence: scope narrowed to normal nights (D-51, approved 27 Nov); busy full evenings reported as a compute limit.",
  "More cores did not help: each night is a chain of dependent re-plans, each solve uses one thread, and a busy run needs up to 6 GB, so only 2 fit at once.",
  "Solve time is not simulated (D-46): busy-night results are a best case for the optimizer (what exact re-planning could achieve if the computer kept up).",
  "Self-checks: across about 2,250 runs, 38 failed one check; all but one (37 of 38) trace to a rider no-show that made a late drop-off unavoidable, and dropping those nights changes no headline (backup B17).",
  "Detail: per-test compute B15, what was painful B16, why checks failed B17, the C-F pass-mark table B8."],
  ["docs/presentations/final/tests_and_compute.md §3a, §3b, §4.", "research_notes/m5b_run_record_2026-11.md (r03 23.3 h; heavy stretch).", "research_notes/m5c_results_2026-11-17.md, m5c_diagnostic_results_2026-11-18.md, m5d_results_2026-11-21.md, m6_results_2026-11-24.md §1.", "research_notes/compute_constraints_2026-11-18.md (6 GB; 576 sets).", "docs/presentations/final/figure_notes.md, Figure C.", "decision_log.md D-46, D-51 (confirmation, approved 27 Nov), D-63, D-64."]);

// 13 RESULT D (main result: Lyft rules)
s = content("Main result: which Lyft rules help, and at what cost?");
figure(s, "fig_d_lyft_rules.png", 1.0, 5.25, 2.05, 0.94);
kindNote(s, "CONFIRMATORY", "The 6-van comparison was the pre-registered test; the rule-by-rule numbers are estimates.");
txt(s, [{ text: "How to read", options: { bold: true, color: C.navy, breakLine: true } },
  { text: "Each dot: one rule, 30 evenings.", options: { breakLine: true } },
  { text: "Line: the best trade-off so far.", options: { breakLine: true } },
  { text: "Hollow: more bookings, no more requests reached.", options: {} }],
  { x: 11.45, y: 1.6, w: 1.7, h: 3.2, fontSize: 13, color: C.ink, valign: "top", paraSpaceAfter: 6 });
takeaway(s, "Predict, don't wait: rules that act on the predicted wait reach the most requests. With 5 vans the best rule cuts missed requests from 24% to 16%, for 12 Lyft bookings per 100.", { y: 6.3, h: 0.7, fontSize: 17 });
footer(s, "research_notes/m7_results_2026-11-24.md; figure_notes.md, Figure D. Full normal evenings, 30 per fleet size, the optimizer.");
notes(s, ["Assumed (held fixed): the optimizer; full normal evenings; patience median 18 min, Lyft arrival median 8 min, every rider accepts Lyft. Varied: the Lyft rule, at 5 and 6 vans.",
  "Each dot is one Lyft rule averaged over the same 30 full evenings. Left: five vans; right: the same evenings with a sixth van. Down is fewer requests missed; right is more Lyft bookings.",
  "The line joins the rules that each reach more requests than every rule with fewer bookings: the best trade-off so far. Hollow markers sit off it: more bookings, no more requests reached. This slide introduces the phrase 'predict, don't wait'.",
  "The figure's footnote about a sixth rule is cropped off the slide. If asked: a sixth rule, 'after 10 min with no van assigned', never fired on these evenings, so it behaves exactly like Never.",
  "Five vans: Never 23.8% not reached within 20 min (0 bookings); After 15 min 22.4% (1.9 per 100); After 10 min 22.4% (7.6); Predicted wait > 15 min 17.5% (8.8); Lyft sooner by 2 min 15.6% (12.1).",
  "Against Never, pre-specified estimates with 95% intervals (not tests): Lyft sooner by 2 min −8.2 [−9.6, −6.8]; Predicted wait > 15 min −6.3 [−7.6, −5.1]; After 10 min −1.4 [−2.6, −0.2]; After 15 min −1.4 [−2.2, −0.7].",
  "'After 10 min' is off the line: it reaches no more riders than 'After 15 min' but books four times as many Lyfts. Rules that look at the predicted wait spend bookings better.",
  "Six vans: every rule within about two points of Never; best gain 1.8 [1.0, 2.6] for 3.4 bookings per 100. The 6-van comparison (H3) is the one pre-registered test (98.3%): rules matter less with a sixth van, +2.74 points [+2.12, +3.42]. The rule-by-rule numbers are estimates, not tests; the CONFIRMATORY tag refers to H3.",
  "A sixth van versus Lyft rules (descriptive, means only; no paired interval across fleet sizes): 6 vans with no rule leave 14.2% not reached; 5 vans with the best rule leave 15.6%.",
  "The line is descriptive: the preregistered dominance rule finds no rule dominating another at five vans. At six vans tied rules dominate each other both ways; the rule needs a tie clause (team decision).",
  "Caveat: 28–47% of transferred riders cancel before the Lyft arrives under our assumptions. The next four slides vary what we held fixed here. M7 and its plan: D-65, approved 27 Nov."],
  ["research_notes/m7_results_2026-11-24.md §1, §2, §4, §6.", "docs/presentations/final/figure_notes.md, Figure D.", "decision_log.md D-65 (approved 27 Nov)."]);

// 14 M9 G: unlock the dispatcher dial
s = content("Does “predict, don't wait” need the optimizer?");
figure(s, "fig_f_greedy_vs_optimizer.png", 1.0, 5.25, undefined, 0.94);
kindNote(s, "EXPLORATORY", "Same 30 evenings, 5 vans and rules as slide 13; only the dispatcher changed. Means only.");
takeaway(s, "With a predicted-wait rule, greedy beats the optimizer with no Lyft. The cheapest tested rule needs 11.4 Lyft bookings per 100 requests.", { y: 6.3, h: 0.7, fontSize: 17 });
footer(s, "research_notes/m9_results_2026-11-27.md §2 (part G); decision_log.md D-67 (approved 27 Nov).");
notes(s, ["Chart (Figure F): each dot is a dispatcher + rule averaged over 30 evenings; lower is better; further left uses fewer Lyft bookings. The dashed line is the optimizer with no Lyft. There are no lines between the dots: rules are discrete, and no policy between them was tested. Table version: backup B13.",
  "Means on the chart (5 vans): optimizer no Lyft 23.8%; greedy no Lyft 30.5%; greedy + After 10 min 26.8% at 10.7 bookings; greedy + Predicted wait > 15 min 19.0% at 11.4; greedy + Lyft sooner by 2 min 16.8% at 14.1; optimizer + Lyft sooner by 2 min 15.6% at 12.1.",
  "Never say 'about 11' as a break-even. 11.4 bookings per 100 is the cost of the cheapest tested rule that lets greedy beat the optimizer alone; a threshold between the tested ones might do it for fewer, and greedy + After 10 min spends 10.7 and does not.",
  "Assumed so far: the optimizer as the fixed dispatcher. Varied here (M9 part G): greedy instead, with the same 30 evenings, rules and assumptions as M7. We unlocked the first dial once, on purpose.",
  "Showed (G1): at 5 vans under greedy, Predicted wait > 15 min −11.5 [−13.0, −9.8] and Lyft sooner by 2 min −13.7 [−15.5, −11.9] against greedy with no Lyft. Under the optimizer the same rules gave −6.3 and −8.2 (M7).",
  "G2: gain per booking 1.01 and 0.97 for the predicted-wait rules against 0.35 for After 10 min, about threefold.",
  "G3: the predicted-wait rules gain about 5 points more under greedy than under the optimizer at 5 vans (−5.2 [−7.2, −3.3] and −5.5 [−7.7, −3.3]). Reading: greedy leaves more riders stranded, so a rule that spots them early has more to fix.",
  "G4, re-planning in Lyft bookings: greedy with no Lyft is 6.7 points worse than the optimizer with no Lyft (+6.7 [+4.8, +8.6]). Greedy + Predicted wait > 15 min beats the optimizer alone, −4.8 [−6.2, −3.5], at 11.4 bookings per 100: the cheapest tested rule that does. Neither elapsed-wait rule matches the optimizer alone, although After 10 min spends nearly as much (10.7).",
  "Six vans: no rule under greedy matches the optimizer alone in the main version; greedy + Lyft sooner comes closest (−0.8 [−1.7, +0.1]).",
  "The optimizer plus the same rule is still best (15.6% at 12.1 bookings).",
  "What this does not say: it is not a cost comparison (D-45), and greedy is a simple baseline, not TransLoc (the vendor dispatch software Night Ride uses).",
  "Method note: under greedy a pending request has no feasible insertion, so M9 pairs greedy with the predicted-wait rules through a runtime wrapper (no frozen file edited); a test shows the wrapper leaves greedy with Never and After 10 min event-identical (D-67).",
  "Exploratory: planned after M7 and M8 were seen; no test and no multiplicity adjustment. Strict version (27 nights): G1 and G2 hold; at 6 vans greedy + Lyft sooner becomes a borderline match (upper bound −0.00)."],
  ["research_notes/m9_results_2026-11-27.md §1, §2a to §2c, §5.", "research_notes/m9_run_record_2026-11.md (wrapper tests).", "decision_log.md D-45, D-67 (approved 27 Nov)."]);

// 15 THE ASSUMPTIONS WE COULD NOT CALIBRATE
s = content("What we could not calibrate, and how far we moved it");
txt(s, [{ text: "Prof. Kearsley's question (review, 25 Nov): ", options: { bold: true, color: C.navy } },
  { text: "what if rider patience, Lyft arrival and acceptance are not what we assumed?", options: { italic: true } }],
  { x: 0.6, y: 1.1, w: 12.1, h: 0.5, fontSize: 17, align: "center", valign: "middle" });
s.addTable([
  [hdr("Assumption"), hdr("Base guess"), hdr("Range we tried"), hdr("Why it matters"), hdr("Where")],
  [{ text: "Rider patience", options: { bold: true } }, "median 18 min", "12 to 27 min", "Moves the Lyft gain most", "slides 16, 17"],
  [{ text: "Lyft arrival after booking", options: { bold: true } }, "median 8 min", "about 5 to 12 min", "A slow Lyft arrives after riders leave", "slides 16, 17"],
  [{ text: "Riders accept a Lyft offer", options: { bold: true } }, "100%", "80%, 60%", "Fewer accept, fewer rescued", "slides 16, 17"],
  [{ text: "Van dispatcher", options: { bold: true } }, "optimizer", "greedy", "Does the finding depend on it?", "slide 14"],
  [{ text: "Rule threshold", options: { bold: true } }, "15 min; 2 min", "10 to 20 min; 0 to 5 min", "Riders vs bookings", "slide 18"],
  [{ text: "Fleet; load", options: { color: C.muted } }, { text: "5 vans; normal", options: { color: C.muted } }, { text: "6 vans; busy only in first-hour tests", options: { color: C.muted } }, { text: "Busy full evenings too slow to simulate", options: { color: C.muted } }, { text: "slides 11, 12", options: { color: C.muted } }],
], Object.assign({}, TB, { x: 0.6, y: 1.7, w: 12.1, colW: [2.85, 1.9, 2.75, 3.25, 1.35], rowH: [0.45, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55], fontSize: 15.5 }));
evid(s, "ASSUMED", 0.6, 5.65, 1.3);
txt(s, "None of these is a Hopkins fact. First we moved them one at a time, then all three bad together.", { x: 2.05, y: 5.6, w: 10.6, h: 0.42, fontSize: 16, valign: "middle" });
takeaway(s, "We could not measure these, so we moved them, and report how far the results moved.", { y: 6.32, fontSize: 18 });
footer(s, "tests_and_compute.md §2; m8_results_2026-11-26.md; m9_results_2026-11-27.md; decision_log.md D-45, D-50, D-66, D-67.");
notes(s, ["This slide credits Prof. Kearsley's 25 Nov review: how do the results change when patience, Lyft arrival times and acceptance change? (D-66; the review's content is recorded in D-66 and the team's reply draft.)",
  "Patience: base median 18 min, tried 12 to 27 min one at a time (M8), and 12 min together with the others (M9 part J).",
  "Lyft arrival delay: base median 8 min, tried 5.3 to 12 min (the slide and Figure E round to 'about 5'; say 'about five to twelve'). Acceptance: base 100%, tried 80% and 60%.",
  "Each setting scales the same riders' frozen draws, so the riders, times and places are identical across settings (common random numbers).",
  "Dispatcher (slide 14) and threshold (slide 18) were moved in M9; fleet only 5 to 6 vans; busy load only in the first-hour M5 tests (D-51).",
  "None of the three behaviours is calibrated (D-45, D-50): no Hopkins data identify them."],
  ["docs/presentations/final/tests_and_compute.md §2.", "research_notes/m8_results_2026-11-26.md; m8_plan_2026-11.md (settings).", "research_notes/m9_results_2026-11-27.md §3; m9_plan_2026-11.md (joint_worst).", "decision_log.md D-50, D-66, D-67; output/email/2026-11-25_kearsley_review/reply_draft.md."]);

// 16 RESULT E: one at a time
s = content("What if one guess is wrong?");
figure(s, "fig_e_sensitivity.png", 1.0, 5.25, undefined, 0.94);
kindNote(s, "SENSITIVITY", "Prof. Kearsley's question, part 1. Planned after the main results were seen. 5 vans, 30 evenings; bands are 95% intervals.");
takeaway(s, "In the base and all six single changes, the predicted-wait rules stayed ahead. Next: all three at once.", { y: 6.32, fontSize: 18 });
footer(s, "research_notes/m8_results_2026-11-26.md; figure_notes.md, Figure E. 5 vans, the 30 evenings of slide 13, one assumption moved at a time.");
notes(s, ["Assumed in M7: patience 18 min, Lyft 8 min, everyone accepts. Varied here: one of them at a time, down and up. Showed: below.",
  "Height: how many more riders a rule reaches within 20 min than vans alone. Bold tick: base guess; outer ticks move that one guess down and up.",
  "Lyft sooner by 2 min: base 8.2 [6.8, 9.6]; impatient riders (median 12 min) 4.6 [3.5, 5.6]; patient (27 min) 11.0 [9.6, 12.4]; Lyft 5.3 min 9.4; Lyft 12 min 5.8; 80% accept 6.5; 60% accept 6.0.",
  "The two blue rules stay above zero everywhere (3 to 6 points even in the worst settings).",
  "Grey rules: both lose their gain with impatient riders. 'After 10 min' also falls to zero with a slow Lyft and with lower acceptance (80% and 60%). 'After 15 min' keeps a small gain (interval above 0) in 5 of 7 settings, losing it only with impatient riders and at 60% acceptance. Do not say 'both fixed-wait rules lost their advantage'.",
  "Why: they act late. With impatient riders or a slow Lyft, 56–74% of their transfers cancel before the Lyft arrives (mean over nights of each night's share, M8 §5).",
  "Say 'the order of the rules held within the ranges tried, one assumption at a time', not 'does not change'. No multiplicity control across the M8 settings, so read them descriptively.",
  "This is a sensitivity analysis, not a test: planned after the M7 results were seen; plan, settings and readings frozen before any M8 run (D-66, approved 27 Nov).",
  "Bands: paired percentile bootstrap over 30 evenings, 10,000 resamples. Full table: backup B12.",
  "The figure's title now says 'one assumption at a time' (retitled 28 Nov). Say 'one at a time', and go straight to slide 17: with all three bad together the Lyft gain nearly vanishes.",
  "'All 7 settings' = the base plus six single changes (each guess moved down and up). Say 'the base and all six changes'."],
  ["research_notes/m8_results_2026-11-26.md §1–§5.", "docs/presentations/final/figure_notes.md, Figure E.", "decision_log.md D-66 (approved 27 Nov).", "output/email/2026-11-25_kearsley_review/reply_draft.md."]);

// 17 M9 J: all three at once
s = content("What if all three guesses are wrong together?");
figure(s, "fig_g_all_at_once.png", 1.0, 5.25);
kindNote(s, "EXPLORATORY", "Prof. Kearsley's question, part 2. Planned after the earlier results were seen.");
takeaway(s, "About 2 in 3 riders handed to Lyft give up before it arrives, so the Lyft gain nearly vanishes.", { y: 6.32, fontSize: 18 });
footer(s, "research_notes/m9_results_2026-11-27.md §3 (part J); m8_results_2026-11-26.md §2; m7_results_2026-11-24.md §2.");
notes(s, ["Chart (Figure G): one row per rule; right of the dashed line = more riders reached than vans only. Blue circle: base guesses (M7); grey square: impatient riders only (M8); red diamond: all three bad together (M9 J), with its 95% interval underneath.",
  "Varied: all three uncalibrated behaviours at their bad end, together: patience × 2/3 (median 12 min), Lyft delay × 3/2 (median 12 min), acceptance 60%. Optimizer, 5 vans, same 30 evenings.",
  "Signs: as in Figure E, positive = more riders reached than vans only. In the results note the same numbers are effects vs R0 with negative = better: R3(2) −1.0 [−2.0, −0.06]; R2(15) −0.8 [−1.7, +0.1]; R1(10) +0.7 [−0.1, +1.5]; R1(15) +0.2 [−0.5, +0.8].",
  "Lyft sooner by 2 min still edges out vans only, but only just (upper bound −0.06). In the strict version (28 nights) its upper bound is +0.02, so it does not hold there. Predicted wait > 15 min is a tie (upper bound +0.1). The elapsed-wait rules are slightly worse than no Lyft.",
  "Compared with one at a time: M8's worst single setting left the best rule at 4.6 (impatient riders). Together the three leave 1.0. The joint shift (+7.1) is close to the sum of M8's single shifts (+3.6 + 2.4 + 2.2 = +8.2), so the three act roughly additively.",
  "Why: impatient riders give the rules less time, a slow Lyft arrives after more of them have left, and fewer accept. About two thirds of transferred riders cancel before the Lyft arrives (64 to 86%, mean over nights), against about 30% at base.",
  "Reading: 'predict, don't wait' is still the better family (the predicted-wait rules tie or slightly beat no Lyft; the elapsed-wait rules are slightly worse), but the size of the Lyft benefit depends on these three behaviours together, and none of them is calibrated (D-45, D-50).",
  "Vans-only reference here is the M8 impatient-riders run (28.9% not reached, against 23.8% at base); acceptance and Lyft delay do not change a vans-only night.",
  "On screen: 'about 2 in 3 riders handed to Lyft give up before it arrives' is the mean over nights of each night's share for the two predicted-wait rules (64.4% and 69.2%); the elapsed-wait rules are higher (79.0%, 85.7%). Base: about 30%.",
  "The grey squares (impatient riders only) bridge from slide 16: impatience alone does about half of the damage for the best rule (8.2 to 4.6).",
  "Exploratory (M9, D-67, approved 27 Nov)."],
  ["research_notes/m9_results_2026-11-27.md §3.", "research_notes/m8_results_2026-11-26.md §2, §5.", "docs/presentations/final/tests_and_compute.md §1 (M9-J row), §2.", "decision_log.md D-45, D-50, D-67."]);

// 18 M9 S: threshold is a cost dial
s = content("The threshold is a cost dial, not a right answer");
figure(s, "fig_h_thresholds.png", 1.0, 5.25, undefined, 0.94);
kindNote(s, "EXPLORATORY", "5 vans, 29 evenings: one was dropped after it failed a self-check. Means only.");
takeaway(s, "Each step down buys fewer extra riders per extra Lyft booking. Where to stop is a cost choice.", { y: 6.32, fontSize: 18 });
footer(s, "research_notes/m9_results_2026-11-27.md §4 (part S; 29 nights, r18 out); decision_log.md D-45, D-67.");
notes(s, ["Chart (Figure H): each line starts at vans only (23.7% here, 29 evenings) and steps down through the thresholds; each step costs more bookings for a smaller gain.",
  "Assumed so far: thresholds of 15 min (predicted wait) and 2 min (Lyft sooner), chosen before M7. Varied here (M9 part S): 10, 15, 20 min and 0, 2, 5 min. Optimizer, 5 vans, base assumptions.",
  "Showed: every step down reaches more riders and books more Lyfts. The extra riders reached per extra booking fall from about 0.45 to about 0.33 per step: diminishing returns.",
  "Against vans only (95%): predicted wait 20 min −3.8 [−5.0, −2.7]; 15 min −6.2 [−7.4, −4.9]; 10 min −9.1 [−10.5, −7.7]. Lyft sooner 5 min −5.5 [−6.8, −4.2]; 2 min −8.0 [−9.5, −6.6]; 0 min −9.2 [−10.8, −7.7].",
  "Steps: 20 to 15 min −2.3 [−3.1, −1.6] for +5.0 bookings; 15 to 10 min −2.9 [−3.6, −2.3] for +8.8; 5 to 2 min −2.5 [−3.2, −1.9] for +5.7; 2 to 0 min −1.2 [−2.2, −0.3] for +3.8. In the strict version (26 nights) the last step is −0.9 [−1.8, +0.05], not clearly better.",
  "The two families trace about the same curve; the small difference between them was not tested.",
  "The frozen thresholds were not special: they sit in the middle of their curves; nothing in M9 marks them as optimal.",
  "Values for 15 min and 2 min differ slightly from M7 (17.5%, 15.6%) because night r18 is out of this part: one run failed a check that the diagnosis tool could not explain, and the frozen rule drops the night (backup B17).",
  "No recommendation and no best threshold: the choice depends on what a Lyft trip is worth to Hopkins, which is not in the model (D-45). Exploratory (D-67, approved 27 Nov)."],
  ["research_notes/m9_results_2026-11-27.md §4a, §4b, §5.", "research_notes/m9_run_record_2026-11.md (r18).", "decision_log.md D-45, D-67."]);

// =====================================================================================================
// v0.6: LYFT-CAP FOLLOW-UP on full evenings (M10, D-68 proposed). Idea and code from Miles's pilot (MP-1);
// numbers from research_notes/m10_results_2026-11-30.md. Slide 20 (weekday split, pilot) is unchanged from v0.5.

// 19 SAME LYFT CAP, WHICH RULE SHOULD SPEND IT
s = content("Same Lyft cap: which rule should spend it?");
txt(s, "If the number of Lyft bookings is capped instead of priced, which rule should spend the cap? Both rules get the same cap: 11 an evening.",
  { x: 0.9, y: 0.98, w: 11.53, h: 0.62, fontSize: 18, color: C.ink, align: "center", valign: "middle" });
s.addTable([
  [hdr("Rule, capped at 11 Lyft bookings an evening"), hdr("Requests not reached within 20 min"), hdr("Lyft bookings per 100 requests"), hdr("Slowest 10% of waits (P90)")],
  ["After 10 min of waiting", "22.0%", "5.6", "12.3 min"],
  ["Predicted wait over 15 min", { text: "19.0%", options: { bold: true, color: C.deep } }, "6.0", "11.9 min"],
  [{ text: "Difference, same evenings (95% range)", options: { bold: true, color: C.navy, fill: { color: C.tint } } },
    { text: "3.0 points fewer missed (2.0 to 4.0)", options: { bold: true, color: C.navy, fill: { color: C.tint } } },
    { text: "0.5 more (0.1 to 0.9)", options: { color: C.navy, fill: { color: C.tint } } },
    { text: "about the same", options: { color: C.navy, fill: { color: C.tint } } }],
], Object.assign({}, TB, { x: 0.9, y: 1.72, w: 11.53, colW: [4.0, 2.75, 2.48, 2.3], fontSize: 16, align: "center" }));
box(s, 0.9, 4.02, 11.53, 0.95, C.paleBlue, C.blue);
txt(s, [
  { text: "Look back (after 10 min):  ", options: { bold: true, color: C.navy } }, { text: "hand over once the request has waited 10 minutes.", options: { breakLine: true } },
  { text: "Look ahead (predicted wait over 15 min):  ", options: { bold: true, color: C.deep } }, { text: "hand over when the van plan's predicted pickup is more than 15 minutes after the request.", options: {} }],
  { x: 1.1, y: 4.06, w: 11.13, h: 0.87, fontSize: 15.5, color: C.ink, valign: "middle", paraSpaceAfter: 4 });
txt(s, "Full normal evenings: 5 vans, 168 requests, 30 evenings, the optimizer. Same rider assumptions as slides 13 to 18. The cap of 11 is 0.85 of what “after 10 min” uses with no cap.",
  { x: 0.9, y: 5.03, w: 11.53, h: 0.55, fontSize: 15, color: C.ink, align: "center", valign: "middle" });
evid(s, "EXPLORATORY", 0.9, 5.7, 1.7);
txt(s, "Comparisons fixed before the runs, after a small pilot was seen · one cap value, one assumption setting · not yet reviewed by the team",
  { x: 2.75, y: 5.65, w: 9.68, h: 0.4, fontSize: 12.5, color: C.muted, valign: "middle" });
takeaway(s, "Under the same cap, predicting the wait still beats waiting for it: 3 points fewer requests missed, for about the same bookings.", { y: 6.2, fontSize: 18 });
footer(s, "research_notes/m10_results_2026-11-30.md; plan m10_plan_2026-11.md (frozen 30 Nov before any run); idea and cap code: miles_lyft_budget_results.md (MP-1).");
notes(s, ["Follow-up to slide 18: if nobody can price a Lyft trip, cap the number of bookings instead and ask which rule spends the cap best. Idea and code by Miles (MP-1); re-run on full evenings as M10 (D-68, proposed, not yet approved by the team).",
  "Codes: R1(10)+cap11 and R2(15)+cap11. The cap is a hard limit of 11 handovers to Lyft per evening (Policy.lyft_budget); once spent, the rule stops firing. 11 = 0.85 × 12.77, R1(10)'s mean uncapped bookings at 5 vans in M7, the same ratio as Miles's pilot cap of 5.",
  "Primary: R2(15)+cap11 minus R1(10)+cap11 = −3.0 points not reached within 20 min [−4.0, −2.0]; bookings +0.5 per 100 [+0.1, +0.9], inside the 2-per-100 margin; P90 −0.4 min [−0.9, +0.2], within 1 min. Dominates under D-50 amendment 1 at bookings margins 1 and 2. 15-min measure −4.0 [−5.4, −2.4]. Strict version (27 evenings, nights with any failed check dropped) −3.1 [−4.2, −2.0].",
  "Origin: on the small pilot (2 vans, 28 requests in one hour, cap 5) the gap was about 9 points (32.1% vs 41.1%). The full-evening gap is about a third of that; use 3.",
  "Why look back does worse: it hands over riders who have already waited 10 min, and 49% of them cancel before the Lyft arrives (32% for look ahead).",
  "Checks: the new code reproduced M7's event logs exactly on 9 of 9 uncapped runs. Two of 60 runs failed the long-ride check; both are explained no-show excess, as in M7.",
  "Exploratory: the comparisons were frozen before any M10 run, but after Miles's pilot was seen. One cap value, base assumptions, 5 vans, normal evenings. No price (D-45)."],
  ["research_notes/m10_results_2026-11-30.md; m10_plan_2026-11.md; outputs/sim/m10/comparison_m10.md.", "research_notes/miles_lyft_budget_results.md; miles_dispatcher_lyft_budget_design.md §4, §5.", "decision_log.md D-45, D-50 (amendment 1), D-68."]);

// A2 DYNAMIC ALLOCATION
s = content("Dynamic allocation: shape the budget, don't flatten it");
txt(s, "Same monthly Lyft total, split across nights by weekday instead of split evenly. Does that alone improve outcomes?",
  { x: 0.9, y: 1.0, w: 11.53, h: 0.55, fontSize: 18, color: C.ink, align: "center", valign: "middle" });
box(s, 0.9, 1.65, 11.53, 0.62, C.paleLilac, "7B61B5");
txt(s, "night's cap  =  monthly total  ×  (that weekday's rate ÷ sum of all 30 nights' weekday rates)",
  { x: 1.1, y: 1.65, w: 11.13, h: 0.62, fontSize: 18, bold: true, color: "3F2F9E", align: "center", valign: "middle" });
txt(s, "Per-night cap by weekday (monthly total: 90)", { x: 0.9, y: 2.42, w: 5.7, h: 0.35, fontSize: 14.5, bold: true, color: C.navy, align: "center" });
const WD = [["Sun", 2], ["Mon", 3], ["Tue", 3], ["Wed", 3], ["Thu", 3], ["Fri", 4], ["Sat", 3]];
const BX0 = 1.0, BSTEP = 0.77, BW = 0.6, BY0 = 5.05, BHMAX = 1.8;
line(s, BX0 - 0.1, BY0 - (3 / 4) * BHMAX, BX0 + 6 * BSTEP + BW + 0.1, BY0 - (3 / 4) * BHMAX, C.faint, 1.25, { line: { dashType: "dash" } });
WD.forEach(([lab, cap], i) => {
  const x = BX0 + i * BSTEP, h = (cap / 4) * BHMAX, col = cap > 3 ? C.coral : (cap < 3 ? C.blue : C.band);
  s.addShape(pres.shapes.RECTANGLE, { x, y: BY0 - h, w: BW, h, fill: { color: col }, line: { color: col } });
  txt(s, String(cap), { x, y: BY0 - h - 0.32, w: BW, h: 0.28, fontSize: 14, bold: true, color: C.navy, align: "center", margin: 0 });
  txt(s, lab, { x, y: BY0 + 0.06, w: BW, h: 0.3, fontSize: 13, color: C.muted, align: "center", margin: 0 });
});
txt(s, "dashed line: flat cap (3 every night)", { x: 0.9, y: 5.5, w: 5.7, h: 0.3, fontSize: 11.5, color: C.muted, align: "center" });
s.addTable([
  [hdr(""), hdr("Flat cap (B3)"), hdr("Shaped (Month90)")],
  ["Lyft bookings/night", "2.7", "2.7"],
  ["Not reached in 20 min", "42.4%", "42.3%"],
  ["P90 wait (tail)", "18.8 min", "18.5 min"],
  ["Typical (median) wait", "8.85 min", "8.95 min"],
], Object.assign({}, TB, { x: 7.0, y: 2.78, w: 5.43, colW: [2.33, 1.55, 1.55], fontSize: 15 }));
txt(s, "Dominates the flat cap on the primary measure and the worst-case tail, same spend. The typical rider's wait is about the same, not better.",
  { x: 7.0, y: 5.08, w: 5.43, h: 0.6, fontSize: 12.5, color: C.muted, valign: "top" });
evid(s, "EXPLORATORY", 0.9, 5.9, 1.7);
txt(s, "Addendum (MP-1): personal follow-up, small pilot (L5: 2 vans, 28 requests/night, 30 nights). Not yet reviewed by the team.",
  { x: 2.75, y: 5.9, w: 9.68, h: 0.4, fontSize: 12.5, color: C.muted, valign: "middle" });
takeaway(s, "Same total Lyft, shaped by weekday instead of flat: statistically dominates the flat cap, no extra spend.", { y: 6.35 });
footer(s, "research_notes/miles_lyft_budget_results.md (Phase 5); design doc §7 (MP-1); evidence/insights/t07.md.");
notes(s, ["Weekday rate table (T07, Lyft riders/day): Mon 393, Tue 309, Wed 378, Thu 315, Fri 496, Sat 412, Sun 229. r00 mapped to April 1 2026 (a Wednesday) so the 30 nights reproduce April's real day-of-week counts exactly and T07's own total (10,821) applies with no recompute.",
  "R1(10)+Month90 dominates its own flat-cap twin R1(10)+B3 (D-50 amendment 1, both primary definitions, both bookings margins) - same average spend, just shaped by weekday instead of flat.",
  "Caveat the design doc itself insists on: L5's 30 nights carry no real weekday-correlated demand signal. This shows the policy behaves better under a weekday-shaped allocation, not that it is tracking real demand.",
  "Checked separately (not part of the dominance test): mean of each night's median passenger wait is marginally worse under Month90 (8.95 vs. 8.85 min) - the win is concentrated in the tail (P90, and the 20-minute threshold), not the typical rider."],
  ["research_notes/miles_lyft_budget_results.md (Phase 5 section, including the median-wait nuance added 2026-11-29).", "docs/technical/miles_dispatcher_lyft_budget_design.md §7.", "docs/evidence/insights/t07.md."]);

// 19 WHAT THIS DOES NOT SHOW
s = content("What this does not show");
const limits = [["Real nights", "Evenings are synthetic, built from April's totals."],
  ["Hopkins facts", "Patience, Lyft delay and acceptance are assumed. All three bad at once, the Lyft gain nearly vanished."],
  ["Busy evenings for Lyft rules", "Rules tested on normal evenings only; the all-three and threshold tests at 5 vans only."],
  ["Busy evenings in real time", "Computing time is not simulated, so busy-night results are a best case for the optimizer."],
  ["The real dispatcher", "Night Ride uses TransLoc, a vendor's dispatch software. We did not model it; greedy is a simple baseline."],
  ["A recommendation or a best threshold", "No costs in the model. Nothing here is advice to Hopkins."]];
limits.forEach(([h, b], i) => {
  const col = i % 2, row = Math.floor(i / 2);
  const x = 0.9 + col * 5.93, y = 1.3 + row * 1.6;
  box(s, x, y, 5.6, 1.42, C.white, C.line);
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.12, h: 1.42, fill: { color: C.coral }, line: { color: C.coral } });
  txt(s, [{ text: h, options: { bold: true, fontSize: 20, color: C.navy, breakLine: true } }, { text: b, options: { fontSize: 17 } }], { x: x + 0.3, y: y + 0.08, w: 5.2, h: 1.28, valign: "middle" });
});
takeaway(s, "The comparisons are the claim. The levels, and the size of the Lyft gain, are not Hopkins facts.", { y: 6.25, fontSize: 18 });
footer(s, "m5b_preview, m7_results §9, m8_results §7, m9_results §5 ('does not show' sections); decision_log.md D-25, D-45, D-46, D-51.");
notes(s, ["Synthetic evenings from aggregates: no trip-level data exist for us (D-02).",
  "Assumed patience, presence, Lyft delay and acceptance; no calibration (no data). One at a time (M8) the rule ranking held; all three bad together (M9 J) the Lyft benefit nearly vanished. The ranking of the rule families survives; the size does not.",
  "Lyft rules: base pattern only, 5 and 6 vans. Burst, far-trip and high-load patterns were not run (H1, H2 not tested). M9 J and S at 5 vans only.",
  "High-load full evenings with C: reported as a compute limitation (D-51 confirmation, approved 27 Nov).",
  "Solve time is not simulated (D-46, scenario_spec.md §17): a plan takes effect when computed. Busy-night results are a best case for the optimizer: what exact re-planning could achieve if the computer kept up.",
  "Lyft supply is unlimited in the model, and the base case assumes every rider accepts a Lyft offer.",
  "K = 3 was checked against K = 4 on 8 moments only. M8 and M9 have no multiplicity control (descriptive). The shuttle office's stated 14-minute practice was not modelled.",
  "G is not the status quo; C is not a model of TransLoc. M9 G prices re-planning in Lyft bookings on one measure; it is not a cost comparison (D-45).",
  "No rule and no threshold is 'recommended': the frontier is reported with no single score (D-45, D-50)."],
  ["research_notes/m5b_preview_2026-11-16.md, m6_results_2026-11-24.md §4, m7_results_2026-11-24.md §9, m8_results_2026-11-26.md §7, m9_results_2026-11-27.md §5.", "decision_log.md D-02, D-25, D-45, D-46, D-50, D-51 (confirmation, approved 27 Nov), D-65, D-66, D-67.", "docs/technical/scenario_spec.md §17; design_decisions.md §4; m5a_compute_2026-11-10.md ('K = 4 coverage')."]);

// 20 TAKEAWAYS
s = content("Takeaways");
const tk = [["1", "Re-planning beats greedy", "About 6 more requests in 100 reached within 20 min (5 vans, first hour). Greedy needs a predicted-wait rule and 11.4 Lyft bookings per 100 to overtake it.", C.deep],
  ["2", "Exactness has a price", "Busy full evenings were too slow to simulate. We kept our pass marks; the Lyft-rule claims are for normal nights.", C.blue],
  ["3", "Predict, don't wait", "With 5 vans, rules that act on the predicted wait reach the most riders, under either dispatcher and with one guess moved at a time.", C.green],
  ["4", "How much Lyft helps depends on riders", "All three guesses bad at once, the gain nearly vanishes. The threshold is a cost dial.", C.coral]];
tk.forEach(([num, h, b, col], i) => {
  const y = 1.15 + i * 1.25;
  s.addShape(pres.shapes.OVAL, { x: 0.9, y: y + 0.15, w: 0.85, h: 0.85, fill: { color: col }, line: { color: col } });
  txt(s, num, { x: 0.9, y: y + 0.15, w: 0.85, h: 0.85, fontSize: 28, bold: true, color: C.white, align: "center", valign: "middle", margin: 0 });
  txt(s, [{ text: h, options: { bold: true, fontSize: 22, color: C.navy, breakLine: true } }, { text: b, options: { fontSize: 17 } }], { x: 2.0, y, w: 10.4, h: 1.15, valign: "middle" });
});
takeaway(s, "All within this model, on evenings built from April's totals.", { y: 6.32 });
footer(s, "m5b_preview_2026-11-16.md; m5c_results; m5d_results; m7_results_2026-11-24.md; m8_results_2026-11-26.md; m9_results_2026-11-27.md.");
notes(s, ["1: −6.35 points [−8.65, −4.17] (primary, first hour, 5 vans); busy −12.47 [−14.78, −10.10] (26 nights). Greedy + Predicted wait > 15 min beats the optimizer alone at 11.4 bookings per 100, the cheapest tested rule that does (M9 G, exploratory; not a break-even and not a cost comparison).",
  "2: median 60.6 min of computing per busy first hour, worst 23.3 h; fixed drop order 15.2 min and +2.08 points; fixed drop order only in vans with 6+ parties 38.2 min and +0.12.",
  "3: Lyft sooner by 2 min −8.2 [−9.6, −6.8] vs vans only at 5 vans (a pre-specified estimate, not a test; H3 is the one confirmatory test); in M8 the two predicted-wait rules beat vans only in every setting; in M9 G they hold under greedy. Do not claim they beat 'After 15 min' per booking (M8 §4).",
  "4: M9 J: Lyft sooner by 2 min −1.0 [−2.0, −0.06]; Predicted wait > 15 min a tie. M9 S: diminishing returns, about 0.45 to 0.33 extra riders per extra booking; no best threshold.",
  "Sixth van (descriptive, if asked): Never 23.8% → 14.2% not reached within 20 min; the best rule at 5 vans reaches 15.6%. No paired interval across fleet sizes."],
  ["research_notes/m5b_preview_2026-11-16.md; m5c_results_2026-11-17.md; m5d_results_2026-11-21.md.", "research_notes/m7_results_2026-11-24.md §2, §5; m8_results_2026-11-26.md §1, §4; m9_results_2026-11-27.md §1 to §4."]);

// 21 THANK YOU
s = pres.addSlide();
n++;
const TAKEAWAY_SLIDE = n - 1;
s.background = { path: ASSET("thank_you.png") };
txt(s, "Questions", { x: 0.6, y: 6.55, w: 6, h: 0.6, fontSize: 24, bold: true, color: C.navy });
footer(s, null);
notes(s, ["Thank the audience and Prof. Kearsley; invite questions. Backup slides follow (jump table on the next slide)."], ["Closing artwork: midterm BlueJayStyle deck (designer asset)."]);

// =====================================================================================================
// BACKUP
const BK0 = n + 1; // divider slide number
const BK = ["rule names and codes", "the optimizer", "chain of tests, M5a to M6", "chain of tests, M7 to M9", "optimizer vs greedy, all cells",
  "every night (Figure B)", "other measures, full evenings", "the shortcut that failed its bar", "the two shortcut tests", "Lyft rules, 5 vans",
  "Lyft rules, 6 vans", "sensitivity table", "Lyft rules under greedy", "joint worst case, threshold steps", "compute per test",
  "what was painful", "why some checks failed", "stopping rule and r26", "decision status", "freeze timeline"];
s = pres.addSlide({ masterName: "SECTION" });
n++;
s.addText("Backup slides", { placeholder: "title" });
txt(s, `Type the number and press Enter in slide show. Type ${TAKEAWAY_SLIDE} to return to the takeaways.`, { x: 0.8, y: 1.95, w: 11.8, h: 0.45, fontSize: 18, bold: true, color: C.ink });
[0, 1].forEach((c) => {
  const items = BK.slice(c * 10, c * 10 + 10);
  txt(s, items.map((t, i) => { const k = c * 10 + i + 1; return { text: `B${k} (${BK0 + k})  ${t}`, options: { breakLine: i < items.length - 1 } }; }),
    { x: 0.8 + c * 6.0, y: 2.55, w: 5.8, h: 4.3, fontSize: 16, color: C.ink, paraSpaceAfter: 5 });
});
notes(s, ["Q&A jump table. Backups are for questions only."], ["See each backup slide."]);

function backup(code, title) { return content(code + "  " + title); }

// B1 CODES
s = backup("B1", "Plain names and the codes in our files");
s.addTable([
  [hdr("Say"), hdr("Code"), hdr("What it means")],
  ["Never (vans only)", "R0", "No transfers"],
  ["After 10 / 15 min", "R1(10), R1(15)", "Transfer once the rider has waited 10 or 15 min"],
  ["After 10 min with no van assigned", "R1u(10)", "0 transfers on the M7 evenings: identical to R0 there"],
  ["Predicted wait over X min", "R2(X): R2(10), R2(15), R2(20)", "Transfer if the van's planned pickup puts the total wait over X min"],
  ["Lyft sooner by X min", "R3(X): R3(0), R3(2), R3(5)", "Transfer if the van is predicted later than now + 2 min lag + 8 min Lyft + X min margin"],
  ["Optimizer / greedy", "C / G", "Route-selection MILP / cheapest insertion, never reassigns"],
  ["Fixed drop order / only with 6+ parties", "C-F / C-S6", "C with aboard riders' drop order fixed (always / only in vans carrying 6+ parties)"],
  ["Normal / busy evening", "L6 base / high", "168 / 219 requests, 6 pm to 9 pm; first hour 64 / 83"],
  ["All three guesses bad at once", "joint_worst (M9 J)", "Patience × 2/3, Lyft delay × 3/2, acceptance 60%, together"],
], Object.assign({}, TB, { x: 0.6, y: 1.2, w: 12.1, colW: [3.4, 2.7, 6.0], fontSize: 13.5 }));
footer(s, "scenario_spec.md §6; m7_results §3; m9_plan_2026-11.md; decision_log.md D-60, D-63, D-64, D-67; m4_l6_build_2026-11-10.md.", "B1");
notes(s, ["Reference for codes that appear in files and notes."], ["docs/technical/scenario_spec.md §6.", "research_notes/m7_results_2026-11-24.md §3.", "research_notes/m9_plan_2026-11.md; m9_results_2026-11-27.md.", "decision_log.md D-60, D-63, D-64, D-67.", "research_notes/m4_l6_build_2026-11-10.md."]);

// B2 OPTIMIZER
s = backup("B2", "How the optimizer chooses (route-selection MILP)");
s.addImage({ path: MFIG("f5_phi.png"), x: 0.6, y: 1.3, w: 6.0, h: 6.0 * 614 / 1205 });
txt(s, "Waiting penalty: each extra minute costs more the longer a rider has waited.", { x: 0.6, y: 4.4, w: 6.0, h: 0.5, fontSize: 13, color: C.muted, align: "center" });
txt(s, [
  { text: "Candidates, per van and re-plan: ", options: { bold: true } }, { text: "every set of up to 3 new requests, each with its best stop order, including drop-offs of riders already aboard.", options: { breakLine: true } },
  { text: "Choice: ", options: { bold: true } }, { text: "one route per van, each request at most once; HiGHS minimises waiting penalty + 0.5 × riding + 0.1 per km + a ride-guardrail penalty + a price for leaving a request unplanned.", options: { breakLine: true } },
  { text: "Cadence: ", options: { bold: true } }, { text: "every 2 min and at every request, cancellation and no-show.", options: { breakLine: true } },
  { text: "Check: ", options: { bold: true } }, { text: "every re-plan proven optimal over its candidates (M6: 1,591 of 1,591).", options: {} }],
  { x: 6.9, y: 1.3, w: 5.8, h: 4.6, fontSize: 15, paraSpaceAfter: 8 });
txt(s, "Why not the node-arc MILP in the proposal: too slow to re-solve every 2 minutes.", { x: 0.6, y: 6.1, w: 12.1, h: 0.5, fontSize: 15, bold: true, color: C.navy, align: "center" });
footer(s, "decision_log.md D-51 (update), D-52 and amendments; model_design.md; m6_results §1; midterm figure f5_phi.", "B2");
notes(s, ["K = 3 because K = 4 took 47–286 s per van per epoch with 1–5 riders aboard (D-52).",
  "The price for leaving a request unplanned includes a bound M that guarantees the fewest requests left pending (D-52).",
  "Integer cost units, so comparisons are exact. Node budget 100,000; a wall-clock limit stops the run rather than changing a plan."],
  ["decision_log.md D-51 (update), D-52 and amendments 1–5.", "docs/technical/model_design.md.", "research_notes/m6_results_2026-11-24.md §1.", "Figure: docs/presentations/midterm/figures/f5_phi.png (midterm)."]);

// B3, B4 CHAIN OF TESTS IN FULL
const chainFull = (rows) => s.addTable([
  [hdr("Test"), hdr("Question"), hdr("Assumed / held fixed"), hdr("Varied"), hdr("What it showed (differences: negative = fewer requests missed = better)"), hdr("Kind")],
  ...rows.map(([t, q, a, v, sh, k]) => [{ text: t, options: { bold: true, color: C.navy } }, q, a, v, sh, k ? KIND(k) : { text: "decision", options: { color: C.muted } }])],
  Object.assign({}, TB, { x: 0.35, y: 1.15, w: 12.63, colW: [1.35, 2.15, 2.35, 1.85, 3.78, 1.15], fontSize: 11.5 }));
s = backup("B3", "The chain of tests in full (1 of 2): the dispatcher");
chainFull([
  ["M5a · 10 Nov", "Can the laptop afford the optimizer at all?", "First hour, 5 vans, synthetic nights", "Load: base vs busy", "Base 3.6 min a night; busy about 35× slower (2.2 h median). Measured before any rider outcome was read", null],
  ["M5b · 11 to 15 Nov", "Does re-planning beat greedy?", "Same nights for both; first hour; no Lyft; ±2-point margin fixed first", "Fleet 5 / 6; load base / busy; re-plan timer", "Optimizer better everywhere: −6.35 [−8.65, −4.17] at 5 vans (the preregistered test), −4.17 at 6 vans, −12.47 busy", "CONFIRMATORY"],
  ["M5c · 17 Nov", "Can fixing the drop-off order make busy nights fast enough?", "As M5b; pass mark: median ≤ 15 min and no worse", "Drop-off order free vs fixed", "Failed its bar: 15.2 min, and about 2 points more riders missed. Free reordering is worth 1 to 2 points", "CONFIRMATORY"],
  ["M5d · 18 to 21 Nov", "Fix it only in vans with 6+ parties?", "Fresh nights r30 to r59", "Drop-off order only in full vans", "No worse than the optimizer (+0.12 [−0.68, +0.92]); worst busy night cut 3× (6.4 h to 2.1 h); still too slow (38 min)", "CONFIRMATORY"],
  ["D-51 · 27 Nov", "Where can we afford the optimizer?", "", "", "Base pattern at 5 and 6 vans; busy full evenings reported as a compute limit (approved 27 Nov)", null],
  ["M6 · 21 Nov", "Can it run whole evenings?", "Base, 5 vans, 5 nights", "First hour to full evening", "Yes: median 8.5 min, max 17.9 min per evening; every re-plan proven optimal (1,591 of 1,591)", null]]);
footer(s, "tests_and_compute.md §1; m5a_compute, m5b_preview, m5c_results, m5d_results, m6_results notes; decision_log.md D-51.", "B3");
notes(s, ["M5a and M6 were compute sizing, not comparisons. D-51 is the scope decision that followed M5c and M5d; drafted on 16 Nov, it was approved by the team on 27 Nov."],
  ["docs/presentations/final/tests_and_compute.md §1.", "research_notes/m5a_compute_2026-11-10.md; m5b_preview_2026-11-16.md; m5c_results_2026-11-17.md; m5d_results_2026-11-21.md; m6_results_2026-11-24.md.", "decision_log.md D-51."]);

s = backup("B4", "The chain of tests in full (2 of 2): the Lyft rules");
chainFull([
  ["M7 · 24 Nov", "With the optimizer fixed, which Lyft rule reaches the most riders?", "Optimizer; full evenings; patience 18 min, Lyft 8 min, all accept; 30 nights from a power pilot", "6 rules × 5 / 6 vans", "At 5 vans, predicted-wait rules beat “after 10 / 15 min”; Lyft sooner by 2 min −8.2 points. At 6 vans all effects shrink. The unassigned rule never fired", "CONFIRMATORY"],
  ["M8 · 25 to 26 Nov", "Do the Lyft results depend on our behaviour guesses?", "As M7, 5 vans", "One at a time: patience × 2/3, × 3/2; Lyft delay × 2/3, × 3/2; acceptance 80%, 60%", "Predicted-wait rules beat no Lyft in all 7 settings; the “after X min” rules lose their effect in 4. Patience moves the gain most (−4.6 to −11.0)", "SENSITIVITY"],
  ["M9 G · 26 Nov", "Does “predict, don't wait” depend on the optimizer?", "Same nights and rules as M7", "Greedy instead of the optimizer", "Holds under greedy, more strongly. Greedy + predicted wait over 15 min beats the optimizer alone (−4.8) at 11.4 bookings per 100", "EXPLORATORY"],
  ["M9 J · 27 Nov", "What if all three guesses are bad at once?", "Optimizer, 5 vans", "Patience × 2/3 + Lyft delay × 3/2 + 60% acceptance", "Lyft gain nearly vanishes: Lyft sooner −1.0 [−2.0, −0.06]; predicted wait a tie; about two thirds of transferred riders cancel", "EXPLORATORY"],
  ["M9 S · 27 Nov", "How much does the threshold matter?", "Optimizer, 5 vans, base guesses", "Predicted wait 10 / 15 / 20; Lyft sooner 0 / 2 / 5", "Lower threshold: more riders and more bookings, with diminishing returns. No best threshold", "EXPLORATORY"]]);
footer(s, "tests_and_compute.md §1; m7_results, m8_results, m9_results notes; decision_log.md D-65 to D-67.", "B4");
notes(s, ["Dates in the first column are when each part's results were recorded (M9 was frozen on 26 Nov and ran 26 to 27 Nov).",
  "Effects are vs no Lyft, negative = better (as in the results notes). D-65, D-66 and D-67 were approved by the team on 27 Nov."],
  ["docs/presentations/final/tests_and_compute.md §1.", "research_notes/m7_results_2026-11-24.md; m8_results_2026-11-26.md; m9_results_2026-11-27.md.", "decision_log.md D-65, D-66, D-67."]);

// B5 M5b ALL CELLS
s = backup("B5", "Optimizer vs greedy: every condition (first hour)");
s.addTable([
  [hdr("Condition"), hdr("Nights"), hdr("Optimizer"), hdr("Greedy"), hdr("Optimizer minus greedy, points (95%): negative = fewer missed = better")],
  [{ text: "5 vans, normal (the preregistered test)", options: { bold: true } }, "30", "22.3%", "28.7%", { text: "−6.35 [−8.65, −4.17]", options: { bold: true } }],
  ["6 vans, normal", "30", "13.3%", "17.4%", "−4.17 [−5.68, −2.71]"],
  ["5 vans, busy", "26", "33.8%", "46.2%", "−12.47 [−14.78, −10.10]"],
  ["5 vans, normal, Lyft after 10 min", "30", "22.6%", "28.3%", "−5.68 [−7.45, −3.96]"],
  ["Optimizer re-plans every 60 s", "30", "22.4%", "28.7%", "−6.30 [−8.59, −4.11]"],
  ["Optimizer re-plans every 300 s", "30", "22.2%", "28.7%", "−6.46 [−8.75, −4.22]"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 12.1, colW: [4.6, 1.1, 1.6, 1.6, 3.2], fontSize: 15, align: "center" }));
txt(s, "Share of requests not reached within 20 min. Only the first row is a test; the rest are descriptive. Slide 11 shows the same differences flipped (positive = better).", { x: 0.6, y: 4.95, w: 12.1, h: 0.4, fontSize: 14, color: C.muted });
txt(s, "Why the re-plan timer barely matters: the optimizer also re-plans at every request, cancellation and no-show, so the timer only adds re-plans with nothing new.", { x: 0.6, y: 5.45, w: 12.1, h: 0.8, fontSize: 15, color: C.ink });
footer(s, "research_notes/m5b_preview_2026-11-16.md; decision_log.md D-62; design_decisions.md §11.", "B5");
notes(s, ["Busy row: 26 nights by the frozen stopping rule; all 30 nights (labelled deviation) −11.89 [−14.22, −9.48].",
  "Event-triggered re-plans were 235–237 per base night at every interval; timer-only re-plans fell from 276 (60 s) to 54 (300 s).",
  "Fresh nights r30–r59 (M5d): normal −7.60 [−8.85, −6.30]; busy −10.72 [−12.73, −8.80]."],
  ["research_notes/m5b_preview_2026-11-16.md.", "research_notes/m5d_results_2026-11-21.md.", "decision_log.md D-62."]);

// B6 FIGURE B
s = backup("B6", "Not carried by a few lucky nights");
figure(s, "fig_b_every_night.png", 1.05, 5.2);
takeaway(s, "27 nights better, 1 tie, 2 worse. Full evenings point the same way.", { y: 6.32 });
footer(s, "research_notes/m5b_preview_2026-11-16.md; m6_results_2026-11-24.md §3; figure_notes.md, Figure B. 5 vans, normal night, first hour.", "B6");
notes(s, ["Each dot is one night (5 vans, normal load, first hour, 64 requests). Below the dashed line: the MILP left fewer people waiting.",
  "27 better, 1 tie, 2 worse. Each night has 64 requests, so values come in steps of 1.56%.",
  "The axes show raw percentages, which rest on assumed patience, presence and Lyft delay. Say 'the difference is the claim', not '22% go unreached'.",
  "Full evenings (M6, 5 nights, descriptive, no interval): the MILP reached more riders within 20 min on all five, by 4 to 14 points."],
  ["docs/presentations/final/figure_notes.md, Figure B.", "research_notes/m5b_preview_2026-11-16.md.", "research_notes/m6_results_2026-11-24.md §3."]);

// B7 SECONDARY + FULL EVENINGS
s = backup("B7", "Other measures, and five full evenings");
s.addTable([
  [hdr("5 vans, normal, first hour"), hdr("Optimizer minus greedy, per night (95%): negative = better")],
  ["90th-percentile wait", "−2.86 min [−3.87, −1.96]"],
  ["90th-percentile van ride", "+0.07 min [−0.24, +0.41]"],
  ["Van-km per completed ride", "−0.18 [−0.28, −0.08]"],
  ["Cancellations per night", "−2.73 [−3.73, −1.77]"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 5.9, colW: [2.9, 3.0], fontSize: 14 }));
s.addTable([
  [hdr("Full evening"), hdr("Optimizer"), hdr("Greedy")],
  ["r00", "19.6%", "33.9%"], ["r01", "31.0%", "37.5%"], ["r02", "19.0%", "31.0%"], ["r03", "23.8%", "28.0%"], ["r04", "22.0%", "26.8%"],
], Object.assign({}, TB, { x: 6.9, y: 1.25, w: 5.8, colW: [2.0, 1.9, 1.9], fontSize: 14, align: "center" }));
txt(s, "Shorter waits without longer rides. Full evenings: not reached within 20 min, 5 nights, descriptive, no interval.", { x: 0.6, y: 4.6, w: 12.1, h: 0.7, fontSize: 15, color: C.muted });
txt(s, "Computing per full normal evening: median 8.5 min (max 17.9) for the optimizer; under 1 s for greedy.", { x: 0.6, y: 5.35, w: 12.1, h: 0.5, fontSize: 15 });
footer(s, "research_notes/m5b_preview_2026-11-16.md (secondary measures); m6_results_2026-11-24.md §1, §3.", "B7");
notes(s, ["Secondary measures are exploratory.", "M6 r02 failed one guardrail-attribution check (a limit of the check, not a dispatch defect; M6 §2); kept and labelled. It is where the no-show pattern was first named (B17)."],
  ["research_notes/m5b_preview_2026-11-16.md.", "research_notes/m6_results_2026-11-24.md."]);

// B8 DESIGN DECISION: C-F FAILED ITS BAR (core slide in v0.2)
s = backup("B8", "A shortcut we liked failed the bar we set in advance");
s.addTable([
  [hdr("Fixed drop order (C-F)"), hdr("Pass mark, frozen before the runs"), hdr("Result"), hdr("Verdict")],
  [{ text: "Speed", options: { bold: true } }, "Busy hour in 15 min or less", "15.2 min", { text: "Fail", options: { bold: true, color: C.coral } }],
  [{ text: "Riders", options: { bold: true } }, "No more than 2 points worse", "2.1 points worse (0.5 to 3.8)", { text: "Inconclusive", options: { bold: true, color: C.coral } }],
], Object.assign({}, TB, { x: 0.9, y: 1.45, w: 11.53, colW: [2.6, 3.9, 3.1, 1.93], rowH: [0.6, 0.85, 0.85], fontSize: 19, align: "center" }));
tile(s, 0.9, 3.95, 5.6, 1.95, "What we did", "Kept the full optimizer. Did not move the bar after a 15.2 vs 15 miss. Busy full evenings are reported as a computing limit.", C.deep, { bodySize: 18, headSize: 20 });
tile(s, 6.83, 3.95, 5.6, 1.95, "What we learned", "Exact reordering is worth 1 to 2 points of riders. Most of the gain over greedy comes from re-planning all open work together.", C.green, { bodySize: 18, headSize: 20 });
takeaway(s, "A pass mark set in advance stopped us from explaining away a narrow miss.", { y: 6.15 });
footer(s, "research_notes/m5c_results_2026-11-17.md; m5c_diagnostic_results_2026-11-18.md; decision_log.md D-63 (approved 27 Nov); design_decisions.md §4.", "B8");
notes(s, ["Hypothesis: keep the drop order of riders already aboard fixed, to make busy nights affordable (C-F). Tested against C under criteria frozen on 17 Nov.",
  "Speed gate: median busy night 15.2 min against 15 → fail. The probe had already shown it was borderline and the threshold was deliberately left unchanged.",
  "Riders: C-F − C = +2.08 points [+0.50, +3.78] (29 nights; r26 excluded, D-62); frozen reading 'inconclusive at this scale' (not 'no') because the interval crosses the +2 margin for 'no worse'. It was worse on 17 nights, better on 7, tied on 5.",
  "Preregistered consequence: keep C as tested.",
  "C-F still beats greedy (descriptive): busy −9.51 points, normal −5.31.",
  "Follow-up (exploratory diagnostic, then a frozen test on fresh nights): fixing the drop order only when a van carries 6+ parties (C-S6) cost no measurable riders (+0.12) but still took 38.2 min; a validated safety valve, not a cure. C-S6 needed a new code fingerprint (1f318cef8ad4). Next idea: a time budget per re-plan.",
  "D-63 and D-64 were approved by the team on 27 Nov."],
  ["research_notes/m5c_results_2026-11-17.md.", "research_notes/m5c_diagnostic_results_2026-11-18.md.", "research_notes/m5d_results_2026-11-21.md.", "decision_log.md D-63, D-64 (approved 27 Nov).", "design_decisions.md §4."]);

// B9 SHORTCUT TESTS
s = backup("B9", "The two shortcut tests (busy first hour, 5 vans)");
s.addTable([
  [hdr("Shortcut"), hdr("Nights"), hdr("More requests missed than the full optimizer, points (95%): positive = worse"), hdr("Computing, median / max per night"), hdr("Reading")],
  ["Fixed drop order (C-F)", "29 (r00–r29, r26 out)", "+2.08 [+0.50, +3.78]", "15.2 / 47.9 min", "Gate fail; riders inconclusive"],
  ["Fixed only with 6+ parties (C-S6)", "30 fresh (r30–r59)", "+0.12 [−0.68, +0.92]", "38.2 / 127.3 min (full C: 58.0 / 385.4)", "Gate fail; non-inferior"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 12.1, colW: [2.6, 2.0, 2.7, 2.6, 2.2], fontSize: 14, align: "center" }));
txt(s, [{ text: "Where the time goes (diagnostic, exploratory): ", options: { bold: true } },
  { text: "re-plans with a van carrying 6 or more parties are 11% of re-plans but 65% of the optimizer's time. The value of exact reordering sits in vans with 2 to 4 parties.", options: {} }],
  { x: 0.6, y: 3.6, w: 12.1, h: 0.9, fontSize: 16 });
txt(s, "Fixing the order costs new riders waiting, not ride time. Next idea: a time budget per re-plan, which would need its own frozen test.", { x: 0.6, y: 4.6, w: 12.1, h: 0.8, fontSize: 16 });
footer(s, "research_notes/m5c_results_2026-11-17.md; m5c_diagnostic_results_2026-11-18.md; m5d_results_2026-11-21.md; decision_log.md D-63, D-64 (approved 27 Nov).", "B9");
notes(s, ["Normal-load secondary: C-F +1.04 [−0.16, +2.24] (1.8 min median); C-S6 +0.26 [+0.00, +0.62] (2.8 min).",
  "The C-S6 threshold of 6 was chosen on r00–r29, so it was tested on fresh nights r30–r59.", "D-63 and D-64 approved by the team on 27 Nov."],
  ["research_notes/m5c_results_2026-11-17.md.", "research_notes/m5c_diagnostic_results_2026-11-18.md.", "research_notes/m5d_results_2026-11-21.md.", "decision_log.md D-63, D-64."]);

// B10 M7 5 VANS
s = backup("B10", "Lyft rules with 5 vans (30 full evenings)");
s.addTable([
  [hdr("Rule"), hdr("Not reached ≤ 20 min"), hdr("vs Never, points (95%): negative = fewer missed = better"), hdr("90th-pct wait"), hdr("Lyft per 100"), hdr("Cancellations")],
  ["Never", "23.8%", "0 (reference)", "13.7 min", "0.0", "37.8"],
  ["After 15 min", "22.4%", "−1.4 [−2.2, −0.7]", "13.1 min", "1.9", "35.2"],
  ["After 10 min", "22.4%", "−1.4 [−2.6, −0.2]", "12.2 min", "7.6", "34.3"],
  ["Predicted wait > 15 min", "17.5%", "−6.3 [−7.6, −5.1]", "11.3 min", "8.8", "28.7"],
  ["Lyft sooner by 2 min", "15.6%", "−8.2 [−9.6, −6.8]", "10.8 min", "12.1", "26.0"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 12.1, colW: [2.9, 2.0, 2.4, 1.7, 1.5, 1.6], fontSize: 15, align: "center" }));
txt(s, "Slide 13 plots the levels; slide 16 shows these effects flipped (positive = better). No rule dominates another under the preregistered rule. Predicted wait > 15 min and After 10 min cost almost the same in Lyft trips, but the predicted-wait rule misses 4.8 points [3.8, 5.9] fewer riders.", { x: 0.6, y: 4.5, w: 12.1, h: 0.9, fontSize: 15 });
txt(s, "28–47% of transferred riders cancel before the Lyft arrives (assumption-dependent).", { x: 0.6, y: 5.45, w: 12.1, h: 0.5, fontSize: 15, color: C.muted });
footer(s, "research_notes/m7_results_2026-11-24.md §2, §6; decision_log.md D-65 (approved 27 Nov).", "B10");
notes(s, ["'After 10 min with no van assigned' made 0 transfers on all 30 nights at both fleet sizes, identical to Never.",
  "15-min sensitivity: same order, larger gaps; Lyft sooner by 2 min −11.9 [−13.8, −10.0].",
  "Cancellations column: mean per evening.", "D-65 approved by the team on 27 Nov."],
  ["research_notes/m7_results_2026-11-24.md §2, §3, §6.", "decision_log.md D-65."]);

// B11 M7 6 VANS
s = backup("B11", "Lyft rules with 6 vans, and the one confirmatory test");
s.addTable([
  [hdr("Rule (6 vans)"), hdr("Not reached ≤ 20 min"), hdr("Lyft per 100")],
  ["Never", "14.2%", "0.0"], ["After 15 min", "14.3%", "0.3"], ["After 10 min", "14.5%", "2.1"],
  ["Predicted wait > 15 min", "13.3%", "2.2"], ["Lyft sooner by 2 min", "12.4%", "3.4"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 6.2, colW: [2.8, 1.9, 1.5], fontSize: 15, align: "center" }));
tile(s, 7.1, 1.25, 5.6, 2.6, "Test: do rules matter less with a 6th van?", "Yes. Average rule effect shrinks by +2.74 points [+2.12, +3.42] (98.3% interval, 30 nights). Strict version, 27 nights: +2.86.", C.deep, { bodySize: 15, headSize: 17 });
txt(s, "Dominance at 6 vans: practically tied rules each 'dominate' the other under the rule as written, so it needs a tie clause. That is a team decision, and adopting one now would be a labelled post-hoc amendment.", { x: 0.6, y: 4.5, w: 12.1, h: 1.1, fontSize: 15 });
footer(s, "research_notes/m7_results_2026-11-24.md §1, §4, §8; decision_log.md D-65 (approved 27 Nov).", "B11");
notes(s, ["Against Never at 6 vans: Lyft sooner by 2 min 1.8 [1.0, 2.6] fewer missed for 3.4 bookings per 100; predicted wait 0.9 [0.2, 1.7] and 2.2.",
  "H3 per-rule shrinkage: R1(10) +1.57, R1(15) +1.73, R2(15) +4.48, R3(2) +5.93 points."],
  ["research_notes/m7_results_2026-11-24.md §1, §4, §8."]);

// B12 M8 TABLE
s = backup("B12", "Sensitivity: more riders reached than vans only, points (95%)");
s.addTable([
  [hdr("Setting (5 vans)"), hdr("Lyft sooner by 2 min"), hdr("Predicted wait > 15"), hdr("After 10 min"), hdr("After 15 min")],
  ["Base guess", "8.2 [6.8, 9.6]", "6.3 [5.1, 7.6]", "1.4 [0.2, 2.6]", "1.4 [0.7, 2.2]"],
  ["Patience median 12 min", "4.6 [3.5, 5.6]", "3.2 [2.1, 4.4]", "−0.2 [−1.1, 0.6]", "−0.1 [−0.7, 0.4]"],
  ["Patience median 27 min", "11.0 [9.6, 12.4]", "8.9 [7.7, 10.1]", "3.4 [2.1, 4.7]", "1.6 [0.8, 2.4]"],
  ["Lyft delay median 5.3 min", "9.4 [8.0, 10.9]", "7.4 [6.1, 8.8]", "3.3 [2.2, 4.4]", "1.5 [0.8, 2.4]"],
  ["Lyft delay median 12 min", "5.8 [4.6, 7.0]", "4.5 [3.3, 5.7]", "0.0 [−1.2, 1.1]", "1.4 [0.6, 2.2]"],
  ["80% accept Lyft", "6.5 [5.1, 7.9]", "5.0 [3.7, 6.3]", "0.8 [−0.5, 2.0]", "1.0 [0.4, 1.6]"],
  ["60% accept Lyft", "6.0 [4.8, 7.2]", "4.3 [2.9, 5.7]", "0.7 [−0.5, 1.7]", "0.6 [−0.0, 1.3]"],
], Object.assign({}, TB, { x: 0.6, y: 1.25, w: 12.1, colW: [3.3, 2.3, 2.3, 2.1, 2.1], fontSize: 14, align: "center" }));
txt(s, "Share of transferred riders who cancel before the Lyft arrives, base guess: After 10 min 49%, After 15 min 41%, Predicted wait 32%, Lyft sooner 30%.", { x: 0.6, y: 5.25, w: 12.1, h: 0.75, fontSize: 15 });
footer(s, "research_notes/m8_results_2026-11-26.md §2, §5; figure_notes.md, Figure E (sign flipped: positive = better); D-66 (approved 27 Nov).", "B12");
notes(s, ["Sensitivity analysis, not a test. One assumption moved at a time; same 30 evenings; each setting scales the same riders' draws.",
  "Strict version (19 nights, every night with a failed check out): same pattern; the predicted-wait rules keep upper bounds below 0 everywhere.",
  "Cancel-before-Lyft shares here are the mean over nights of each night's share (M8 §5); M7 pools riders across nights, so the same base runs read 47% in M7 and 49% here for After 10 min. Both are correct for their definition.", "Gain per booking: the predicted-wait rules beat After 10 min in all 7 settings; do not claim they beat After 15 min per booking (few bookings, wide intervals).",
  "All three at once: slide 17 and backup B14."],
  ["research_notes/m8_results_2026-11-26.md §2, §4, §5.", "docs/presentations/final/figure_notes.md, Figure E.", "decision_log.md D-66."]);

// B13 M9 G FULL TABLE
s = backup("B13", "Lyft rules under greedy (M9 G), 5 and 6 vans");
s.addTable([
  [hdr("Vans"), hdr("Rule under greedy"), hdr("vs greedy alone (95%)"), hdr("Bookings per 100"), hdr("Gain per booking (average)"), hdr("Rule effect, greedy minus optimizer"), hdr("Greedy + rule minus optimizer alone")],
  ["5", "After 10 min", "−3.7 [−5.1, −2.2]", "10.7", "0.35", "−2.3 [−4.0, −0.6]", "+2.9 [+1.5, +4.4]"],
  ["5", "After 15 min", "−1.3 [−2.8, +0.1]", "4.6", "0.28", "+0.1 [−1.5, +1.7]", "+5.4 [+4.0, +6.8]"],
  [{ text: "5", options: { bold: true } }, { text: "Predicted wait > 15", options: { bold: true } }, { text: "−11.5 [−13.0, −9.8]", options: { bold: true } }, "11.4", "1.01", "−5.2 [−7.2, −3.3]", { text: "−4.8 [−6.2, −3.5]", options: { bold: true } }],
  [{ text: "5", options: { bold: true } }, { text: "Lyft sooner by 2", options: { bold: true } }, { text: "−13.7 [−15.5, −11.9]", options: { bold: true } }, "14.1", "0.97", "−5.5 [−7.7, −3.3]", { text: "−7.0 [−8.3, −5.9]", options: { bold: true } }],
  ["5", "Never", "", "0", "", "", "+6.7 [+4.8, +8.6]"],
  ["6", "Predicted wait > 15", "−2.6 [−3.7, −1.5]", "3.7", "0.69", "−1.6 [−3.1, −0.3]", "+0.8 [+0.1, +1.6]"],
  ["6", "Lyft sooner by 2", "−4.2 [−5.4, −2.9]", "6.2", "0.67", "−2.4 [−3.9, −1.1]", "−0.8 [−1.7, +0.1]"],
  ["6", "Never", "", "0", "", "", "+3.4 [+2.3, +4.6]"],
], Object.assign({}, TB, { x: 0.35, y: 1.2, w: 12.63, colW: [0.7, 2.2, 2.15, 0.95, 1.33, 2.65, 2.65], fontSize: 13, align: "center" }));
txt(s, "All differences: points of requests not reached within 20 min; negative = fewer missed = better. 30 nights, paired 95% intervals. Gain per booking: points gained per Lyft booking per 100 requests.", { x: 0.35, y: 5.35, w: 12.63, h: 0.4, fontSize: 13, color: C.muted });
txt(s, "Greedy is a baseline, not TransLoc. Pricing re-planning in Lyft bookings is not a cost comparison.", { x: 0.35, y: 5.8, w: 12.63, h: 0.4, fontSize: 14, bold: true, color: C.navy });
footer(s, "research_notes/m9_results_2026-11-27.md §2a, §2b; decision_log.md D-45, D-67 (approved 27 Nov).", "B13");
notes(s, ["6 vans, elapsed-wait rules under greedy: After 10 min −0.5 [−1.4, +0.2] (3.4 per 100); After 15 min +0.1 [−0.7, +0.8] (0.8).",
  "G1 and G2 hold in the strict version (27 nights); no headline changes. At 6 vans G + Lyft sooner by 2 min has a strict upper bound of −0.00, a borderline match.",
  "Wrapper: under G a pending request has no feasible insertion, which the predicted-wait rules would read as infinitely late; M9 pairs G with them through a runtime wrapper, and a test shows G with Never and After 10 min is event-identical with and without it (D-67).",
  "Exploratory: planned after M7 and M8 were seen."],
  ["research_notes/m9_results_2026-11-27.md §2.", "research_notes/m9_run_record_2026-11.md.", "decision_log.md D-67."]);

// B14 M9 J AND S DETAIL
s = backup("B14", "All three at once, and the threshold steps (detail)");
s.addTable([
  [hdr("All three bad (5 vans)"), hdr("Effect vs no Lyft (negative = better)"), hdr("Shift from base (positive = worse)"), hdr("Per 100"), hdr("Cancel after transfer")],
  ["After 10 min", "+0.7 [−0.1, +1.5]", "+2.1 [+0.8, +3.5]", "2.3", "79.0%"],
  ["After 15 min", "+0.2 [−0.5, +0.8]", "+1.6 [+0.5, +2.7]", "0.4", "85.7%"],
  ["Predicted wait > 15", "−0.8 [−1.7, +0.1]", "+5.5 [+4.1, +6.9]", "3.7", "69.2%"],
  ["Lyft sooner by 2", "−1.0 [−2.0, −0.06]", "+7.1 [+5.6, +8.6]", "6.1", "64.4%"],
], Object.assign({}, TB, { x: 0.35, y: 1.2, w: 6.6, colW: [1.85, 1.6, 1.5, 0.7, 0.95], fontSize: 12.5, align: "center" }));
s.addTable([
  [hdr("Threshold step"), hdr("Not reached (negative = better)"), hdr("Bookings per 100"), hdr("Riders per booking")],
  ["Predicted wait 20 → 15", "−2.3 [−3.1, −1.6]", "+5.0", "0.47"],
  ["Predicted wait 15 → 10", "−2.9 [−3.6, −2.3]", "+8.8", "0.33"],
  ["Lyft sooner 5 → 2", "−2.5 [−3.2, −1.9]", "+5.7", "0.44"],
  ["Lyft sooner 2 → 0", "−1.2 [−2.2, −0.3]", "+3.8", "0.32"],
], Object.assign({}, TB, { x: 7.15, y: 1.2, w: 5.85, colW: [2.0, 1.6, 1.15, 1.1], fontSize: 12.5, align: "center" }));
txt(s, [{ text: "All three bad: ", options: { bold: true } }, { text: "the joint shift (+7.1 for Lyft sooner) is close to the sum of the one-at-a-time shifts (+8.2): roughly additive. Strict version (28 nights): Lyft sooner's upper bound +0.02, so it no longer holds.", options: { breakLine: true } },
  { text: "Thresholds: ", options: { bold: true } }, { text: "strict version (26 nights): the last step, Lyft sooner 2 → 0, is −0.9 [−1.8, +0.05], not clearly better.", options: {} }],
  { x: 0.35, y: 4.15, w: 12.63, h: 1.6, fontSize: 14, paraSpaceAfter: 6 });
txt(s, "Signs as in the results note. Slide 17 shows the same effects flipped (positive = better): −1.0 here is +1.0 there.", { x: 0.35, y: 5.8, w: 12.63, h: 0.4, fontSize: 13, color: C.muted });
footer(s, "research_notes/m9_results_2026-11-27.md §3, §4b.", "B14");
notes(s, ["Joint setting R0 is the M8 impatient-riders run (28.9% not reached, against 23.8% at base).",
  "Cancel after transfer: mean over nights of each night's share (as in M8 §5); about 30% at base.",
  "Part S drops night r18 (one unexplained failed check; plan §5), so it uses 29 nights."],
  ["research_notes/m9_results_2026-11-27.md §3, §4."]);

// B15 COMPUTE PER TEST
s = backup("B15", "What each test cost in computing (one laptop)");
s.addTable([
  [hdr("Test"), hdr("Runs"), hdr("Machine time"), hdr("Elapsed"), hdr("Per run, optimizer"), hdr("Note")],
  ["M5b base cells", "240", "about 6 CPU-h", "4 h (6 workers)", "median 1.6–8.0 min, max 45 min", ""],
  [{ text: "M5b busy cell", options: { bold: true } }, "60", "about 58–60 CPU-h", { text: "4 days (2 workers)", options: { bold: true } }, { text: "median 1 h, worst 23.3 h (r03)", options: { bold: true } }, "up to 6 GB a run: only 2 at once; 3-day pause"],
  ["M5c", "60", "about 9 CPU-h", "1.5 h", "fixed order: median 15.2 min busy", "gate missed by 0.2 min"],
  ["M5d", "180", "not summed", "about 26 h", "busy median 58 min, max 6.4 h", "fixed with 6+ parties: 38 min, max 2.1 h"],
  ["M6", "10", "under 1 CPU-h", "under 1 h", "8.5 min a full evening", "sized M7"],
  ["M7", "380", "67 CPU-h", "8 h 06 min (8 workers)", "8 at once: each about 3× slower", "includes 20 pilot runs"],
  ["M8", "780", "177 CPU-h", "32 h", "similar to M7", "includes about 7 h of laptop sleep"],
  ["M9", "540", "28 CPU-h", "3 h 40 min", "greedy under 1 min in all", ""],
], Object.assign({}, TB, { x: 0.35, y: 1.2, w: 12.63, colW: [1.75, 0.8, 1.9, 2.15, 3.03, 3.0], fontSize: 13, align: "center" }));
txt(s, "One Apple M4 laptop: 10 cores (4 performance, 6 efficiency), 16 GB; most grids ran 8 workers. Greedy took under 1 second for any night. Machine time is the sum of per-run wall times.", { x: 0.35, y: 5.6, w: 12.63, h: 0.4, fontSize: 14, color: C.muted });
footer(s, "tests_and_compute.md §3a; m5b_run_record; m5d_run_record; m7, m8, m9 run records; compute_constraints_2026-11-18.md.", "B15");
notes(s, ["The busy cell of M5b is the painful one: about 58–60 CPU-hours for 60 first hours, and 4 days elapsed including a 3-day pause on a failed check (B18).",
  "M7 to M9 ran 8 workers at once; each run is then about 3× slower (memory and cache contention), but total throughput rises. Per-run times are not comparable with M6's single runs.",
  "M8's 32 h includes about 7 h of laptop sleep and hibernation; runs resumed in place and are unaffected (B16)."],
  ["docs/presentations/final/tests_and_compute.md §3a.", "research_notes/m5b_run_record_2026-11.md; m5d_run_record_2026-11.md; m7_run_record_2026-11.md; m8_run_record_2026-11.md; m9_run_record_2026-11.md.", "research_notes/compute_constraints_2026-11-18.md."]);

// B16 WHAT WAS PAINFUL
s = backup("B16", "What was painful, and why");
const pains = [["Busy nights", "Night r03, minute 40: 15–17 open requests, one van with 6 riders aboard, 9–12 min per re-plan. Drop-off orders explode with riders aboard.", C.coral],
  ["More cores did not help", "Each night is a chain of dependent re-plans; one thread per solve; up to 6 GB per busy run, so only 2 at once.", C.deep],
  ["Two speed-ups failed", "Fixed order cost riders and missed its bar by 0.2 min; fixed with 6+ parties kept riders but was 2.5× over.", C.blue],
  ["The laptop itself", "Lid closed: sleep (about 5.5 h). Low battery: hibernation (about 1.5 h). Runs resumed in place; results unaffected.", C.grey],
  ["Solve time not simulated", "The world waits for the optimizer. On a real busy night a 10-minute re-plan leaves riders waiting: an upper bound.", C.yellow],
  ["A pause rule that cost days", "M5b paused 3 days on one failed check that turned out to be the check's fault. We kept the rule.", C.green]];
pains.forEach(([h, b, col], i) => {
  const c = i % 3, r = Math.floor(i / 3);
  tile(s, 0.45 + c * 4.2, 1.2 + r * 2.55, 4.0, 2.4, h, b, col, { bodySize: 14.5, headSize: 17 });
});
footer(s, "tests_and_compute.md §3b; m5b_run_record (r03); compute_constraints_2026-11-18.md; m8_results §'Interruptions'; decision_log.md D-46, D-61, D-62.", "B16");
notes(s, ["Why busy nights are slow: for every van the optimizer builds the best route for every set of up to 3 new pickups (576 sets per van with 15 open requests) and finds the best drop-off order for everyone aboard exactly. Re-plans with 6+ parties aboard were 11% of re-plans but 65% of the time.",
  "Consequence: busy full evenings were never run; scope narrowed (D-51, approved 27 Nov).",
  "Sleep and hibernation: the solver's budget is a node limit and its time cap did not count the sleep, and each run is deterministic, so results are unaffected; elapsed time suffered. `caffeinate` does not stop clamshell sleep.",
  "Running 8 at once slows each run about 3×.",
  "Solve time is not simulated (D-46): busy-night results are an upper bound on what the optimizer could achieve live.",
  "The 3-day pause (D-61, D-62) kept the preregistered test clean."],
  ["docs/presentations/final/tests_and_compute.md §3b.", "research_notes/m5b_run_record_2026-11.md; compute_constraints_2026-11-18.md; m5c_diagnostic_results_2026-11-18.md.", "research_notes/m8_results_2026-11-26.md ('Interruptions'); m8_run_record_2026-11.md.", "decision_log.md D-46, D-51, D-61, D-62."]);

// B17 WHY SOME CHECKS FAILED
s = backup("B17", "Why some nights failed a self-check");
s.addTable([
  [hdr("Test"), hdr("Failed the check"), hdr("Explained"), hdr("Handling")],
  ["M5b", "1 (busy r26)", "yes", "Paused 3 days; r26 out of the preregistered analysis"],
  ["M5c, M5d", "0", "", ""],
  ["M6", "1 (r02)", "yes", "Pattern named; diagnosis tool written"],
  ["M7", "5", "5 of 5", "Nights kept; strict version drops them"],
  ["M8", "26", "26 of 26", "Nights kept; strict version drops 11 nights"],
  [{ text: "M9", options: { bold: true } }, { text: "5", options: { bold: true } }, { text: "4 of 5", options: { bold: true, color: C.coral } }, "Night r18 dropped from the threshold sweep"],
], Object.assign({}, TB, { x: 0.35, y: 1.2, w: 6.9, colW: [1.0, 1.6, 1.1, 3.2], fontSize: 13, align: "center" }));
tile(s, 7.5, 1.2, 5.45, 2.35, "The known pattern", "A rider doesn't show; the van waits up to 3 min. With 2+ riders aboard, no drop-off order keeps everyone within their ride limit. A fact of the night, not a bug.", C.blue, { bodySize: 14, headSize: 17 });
tile(s, 7.5, 3.7, 5.45, 2.45, "The one unexplained case", "M9, threshold sweep, r18: 289 s over, against an unavoidable 258 s. Possible reasons (untested): the optimizer traded this rider's excess for others' waits; or a later pickup was inserted.", C.coral, { bodySize: 14, headSize: 17 });
txt(s, [{ text: "Why M8 had more (likely, not tested): ", options: { bold: true } },
  { text: "patient riders keep vans fuller (13 of the 26), and the same few evenings repeat across settings. The check allows 150 s per no-show plus 13 s, with no allowance for excess that must be shared.", options: {} }],
  { x: 0.35, y: 4.6, w: 6.9, h: 1.55, fontSize: 13.5 });
evid(s, "EXPLORATORY", 0.35, 6.25, 1.55);
txt(s, "Reasons in coral and in the last paragraph are hypotheses, not tested. Strict versions (all flagged nights out): no headline changes; three single M9 comparisons differ (notes).", { x: 2.0, y: 6.2, w: 10.95, h: 0.42, fontSize: 12, color: C.muted, valign: "middle" });
footer(s, "tests_and_compute.md §3c; m5b_run_record (r26); m6_results §2; m7, m8, m9 run records; decision_log.md D-62.", "B17");
notes(s, ["Every run checks itself. The check that failed is always the same one: 'no unexplained van ride over the guardrail' (a rider aboard longer than their ride-time limit, without an attributed cause).",
  "Diagnosis tool sim.m7_explain checks every possible drop-off order from the no-show moment: if every order leaves someone over, and the flagged rider is over by no more than the unavoidable minimum, the case is explained.",
  "Why the check misses it: it allows a fixed 150 s per no-show plus 13 s of rounding and no allowance for excess that has to be shared among riders. The fix would change a frozen file and mean re-running everything, so we diagnose instead (D-62).",
  "Why M8 had many more (likely reasons, NOT tested): with patient riders (13 of the 26) more riders stay in the system, vans carry more people, and a no-show more often lands with 2+ aboard; and the same few evenings (r00, r02, r04) repeat under several settings, because changing Lyft delay or acceptance hardly changes what the vans do.",
  "The one unexplained case (M9, threshold 'predicted wait over 20 min', 5 vans, r18): 289 s over, against an unavoidable minimum of 258 s, so 31 s more than any drop-off order had to give. Possible reasons, NOT investigated: the optimizer's objective trades this rider's excess against other riders' waits; or a later re-plan inserted a pickup between the no-show and the drop. We followed the frozen rule and dropped the night from part S.",
  "Strict versions (all failed-check nights out): no headline changes. Three single comparisons differ, all in M9: all-three-bad Lyft sooner by 2 min no longer holds (upper bound +0.02); the Lyft sooner 2 to 0 min step is not clearly better (−0.9 [−1.8, +0.05]); at 6 vans greedy + Lyft sooner by 2 min becomes a borderline match for the optimizer alone (upper bound −0.00).",
  "Total: about 2,250 runs, 38 failed this check, 37 explained, 1 not."],
  ["docs/presentations/final/tests_and_compute.md §3c.", "research_notes/m5b_run_record_2026-11.md (r26); m6_results_2026-11-24.md §2; m7_run_record, m8_run_record, m9_run_record_2026-11.md.", "decision_log.md D-62."]);

// B18 STOPPING RULE / r26
s = backup("B18", "The stopping rule, and the night that failed a check");
tile(s, 0.6, 1.3, 5.9, 2.9, "Fixed-order stopping rule (approved)", "Runs went in a fixed order with fixed cut-off times. Each analysis uses the unbroken run of finished nights. Any failed run pauses the batch.", C.deep, { bodySize: 18, headSize: 20 });
tile(s, 6.8, 1.3, 5.9, 2.9, "Night r26, busy (approved handling)", "Failed a ride-time check. Cause: a gap in the check, not the simulator. We kept the frozen rule: the busy row uses 26 nights.", C.coral, { bodySize: 18, headSize: 20 });
txt(s, "Same conclusion either way: 26 nights −12.47 [−14.78, −10.10]; all 30 nights −11.89 [−14.22, −9.48].", { x: 0.6, y: 4.5, w: 12.1, h: 0.6, fontSize: 17, bold: true, color: C.navy, align: "center" });
txt(s, "The check was fixed afterwards under a new code fingerprint, before the full-evening runs.", { x: 0.6, y: 5.2, w: 12.1, h: 0.5, fontSize: 15, align: "center" });
footer(s, "decision_log.md D-61, D-62; research_notes/m5b_run_record_2026-11.md; design_decisions.md §8, §9.", "B18");
notes(s, ["Rejected alternatives: 10 nights for the busy cell (wider interval), or changing C for every cell (would have meant re-running the compute benchmark).",
  "Re-checking all 360 saved M5b/M5c runs with the fixed check flips only busy C r26 to pass."],
  ["decision_log.md D-61, D-62.", "research_notes/m5b_run_record_2026-11.md.", "design_decisions.md §8, §9."]);

// B19 DECISION STATUS
s = backup("B19", "Decision status: what is approved, and what is not yet");
const OK = { text: "Approved", options: { bold: true, color: "0F7A57" } };
const OK27 = { text: "Approved 27 Nov", options: { bold: true, color: "0F7A57" } };
s.addTable([
  [hdr("Item"), hdr("Status")],
  ["Pass marks: 20-min measure, ±2 points, paired bootstrap (D-50)", OK],
  ["Optimizer vs greedy test; stopping rule; r26 handling (D-60, D-61, D-62)", OK],
  ["Confirm the optimizer as the fixed dispatcher, normal pattern only (D-51 confirmation)", OK27],
  ["Shortcut tests C-F and C-S6 (D-63, D-64)", OK27],
  ["Lyft-rule grid on full evenings (D-65)", OK27],
  ["Sensitivity analysis, one assumption at a time (D-66)", OK27],
  ["Follow-up tests: greedy, all three at once, thresholds (D-67)", OK27],
  ["Lyft cap on full evenings (slide 19; D-68) and the weekday-shaped cap on the pilot (slide 20; MP-1)", { text: "Not yet reviewed", options: { bold: true, color: "9A6B00" } }],
], Object.assign({}, TB, { x: 0.6, y: 1.2, w: 12.1, colW: [9.3, 2.8], fontSize: 15 }));
txt(s, "Approval came after the runs: running a test is not approving it. Each test's criteria were frozen before its runs, except the pilot cap study (slide 20).", { x: 0.6, y: 5.75, w: 12.1, h: 0.6, fontSize: 15 });
footer(s, "decision_log.md D-50 (approval, amendments), D-51 (confirmation), D-60 to D-67.", "B19");
notes(s, ["The team approved D-51 (confirmation) and D-63 to D-67 on 27 Nov 2026 (decision log). D-68 (M10, the Lyft cap on full evenings, slide 19) was proposed on 30 Nov and is not yet approved; Miles's pilot cap study (slide 20, MP-1) is not yet reviewed.",
  "If asked about AI use: the team used Claude Code as a tool (logged in the AI-use log); see the report's AI disclosure."],
  ["docs/technical/decision_log.md (D-50, D-51, D-60 to D-67).", "docs/ai_use_log.md."]);

// B20 FREEZE TIMELINE (core slide 10 in v0.3)
s = backup("B20", "When each test was frozen, run and analysed");
// timeline geometry: one column per day, 11 to 27 Nov
const TL = { x0: 2.55, day0: 11, days: 17, colW: 0.58, y0: 1.95, rowH: 0.4 };
const X = (d, f) => TL.x0 + (d - TL.day0 + f) * TL.colW;
// legend
const LEG = [["DIAMOND", C.navy, "criteria frozen"], ["RECT", C.blue, "runs"], ["RECT", "F4B8BA", "paused (failed check)"], ["OVAL", C.green, "analysis"]];
LEG.forEach(([shape, col, lab], i) => {
  const lx = 2.55 + i * 2.45;
  if (shape === "DIAMOND") s.addShape(pres.shapes.DIAMOND, { x: lx, y: 1.31, w: 0.2, h: 0.2, fill: { color: col }, line: { color: col } });
  else if (shape === "OVAL") s.addShape(pres.shapes.OVAL, { x: lx + 0.02, y: 1.33, w: 0.16, h: 0.16, fill: { color: col }, line: { color: col } });
  else s.addShape(pres.shapes.RECTANGLE, { x: lx - 0.05, y: 1.35, w: 0.3, h: 0.12, fill: { color: col }, line: { color: col } });
  txt(s, lab, { x: lx + 0.3, y: 1.25, w: 2.1, h: 0.32, fontSize: 12, color: C.muted, valign: "middle" });
});
for (let d = 0; d < TL.days; d++) {
  if (d % 2 === 0) s.addShape(pres.shapes.RECTANGLE, { x: TL.x0 + d * TL.colW, y: TL.y0 - 0.2, w: TL.colW, h: 6 * TL.rowH + 0.25, fill: { color: "F3F5F7" }, line: { color: "F3F5F7" } });
  txt(s, String(TL.day0 + d), { x: TL.x0 + d * TL.colW, y: TL.y0 - 0.2, w: TL.colW, h: 0.22, fontSize: 10, color: C.muted, align: "center", valign: "middle", margin: 0 });
}
txt(s, "November", { x: 0.9, y: TL.y0 - 0.2, w: 1.55, h: 0.22, fontSize: 10, color: C.muted, align: "right", valign: "middle", margin: 0 });
// rows: [label, freeze [day, frac], runs [[d,f],[d,f]], analysis [d,f], pause or null]; within a day, positions are schematic
const TROWS = [["M5b", [11, 0.06], [[11, 0.2], [15, 0.56]], [16, 0.4], [[12, 0.56], [15, 0.5]]],
  ["M5c", [17, 0.12], [[17, 0.36], [17, 0.62]], [17, 0.84], null],
  ["M5d", [18, 0.2], [[18, 0.73], [19, 0.84]], [21, 0.4], null],
  ["M7", [24, 0.12], [[24, 0.36], [24, 0.66]], [24, 0.86], null],
  ["M8", [25, 0.15], [[25, 0.42], [26, 0.6]], [26, 0.86], null],
  ["M9", [26, 0.55], [[26, 0.92], [27, 0.2]], [27, 0.5], null]];
TROWS.forEach(([lab, fz, runs, an, pause], i) => {
  const yc = TL.y0 + 0.05 + i * TL.rowH + TL.rowH / 2;
  txt(s, lab, { x: 0.9, y: yc - 0.17, w: 1.55, h: 0.34, fontSize: 14, bold: true, color: C.navy, align: "right", valign: "middle" });
  line(s, TL.x0, yc, TL.x0 + TL.days * TL.colW, yc, C.line, 0.75);
  s.addShape(pres.shapes.RECTANGLE, { x: X(...runs[0]), y: yc - 0.07, w: X(...runs[1]) - X(...runs[0]), h: 0.14, fill: { color: C.blue }, line: { color: C.blue } });
  if (pause) s.addShape(pres.shapes.RECTANGLE, { x: X(...pause[0]), y: yc - 0.07, w: X(...pause[1]) - X(...pause[0]), h: 0.14, fill: { color: "F4B8BA" }, line: { color: "F4B8BA" } });
  s.addShape(pres.shapes.DIAMOND, { x: X(...fz) - 0.1, y: yc - 0.1, w: 0.2, h: 0.2, fill: { color: C.navy }, line: { color: C.white, width: 0.5 } });
  s.addShape(pres.shapes.OVAL, { x: X(...an) - 0.08, y: yc - 0.08, w: 0.16, h: 0.16, fill: { color: C.green }, line: { color: C.white, width: 0.5 } });
});
txt(s, "Order within a day is drawn schematically. Proof of order: every run file records the fingerprint (SHA-256) of the frozen criteria, and the runner would not start without them (all 300 M5b runs carry it).",
  { x: 0.9, y: 4.75, w: 11.53, h: 0.6, fontSize: 12, color: C.muted, align: "center", valign: "middle" });
txt(s, [{ text: "Pink bar: ", options: { bold: true } }, { text: "the first test paused for about three days after one night failed a self-check. The cause was a gap in the check, not the simulator; the pass marks did not change (B18).", options: {} }],
  { x: 0.9, y: 5.4, w: 11.53, h: 0.65, fontSize: 15, color: C.ink, align: "center", valign: "middle" });
footer(s, "Freeze dates: headers of m5b_preview, m5c_results, m5d_results, m7_results, m8_results, m9_results; run times: m5b, m5d, m7, m8, m9 run records; design_decisions.md §6, §7, §10.", "B20");
notes(s, ["Timeline (dates from the notes): M5b frozen 11 Nov, runs 11 to 15 Nov (paused 12 to 15 Nov after one failed check, B18), analysed 16 Nov. M5c frozen, run and analysed 17 Nov. M5d frozen 18 Nov, runs 18 to 19 Nov, analysed 21 Nov. M7 frozen, run and analysed 24 Nov. M8 frozen 25 Nov, runs 25 to 26 Nov, analysed 26 Nov. M9 frozen 26 Nov, runs 26 Nov 23:46 to 27 Nov 03:25, analysed 27 Nov.",
  "Positions inside one day are schematic (same-day freeze, runs and analysis are drawn in order); the dates are exact.",
  "Compute was benchmarked blind (outcomes not read) before the comparison (M5a).",
  "Precise wording for M5b: runs began 11 Nov 02:41 ET; the frozen preregistration was committed in e84f73b at 10:00 ET. The order is proven by the frozen file's SHA-256 (ed2e7d71c937…), recorded in all 300 M5b run manifests and identical to the committed file; the runner refused to start on an unfrozen file. Git does not prove the order; do not say it does."],
  ["decision_log.md D-50 (approval and amendments), D-60, D-61.", "research_notes/m5_preregistration_2026-11.md (FROZEN 2026-11-11); m5b_run_record_2026-11.md (launch times, pause).",
    "research_notes/m5c_results_2026-11-17.md, m5d_results_2026-11-21.md, m5d_run_record_2026-11.md, m7_results_2026-11-24.md, m7_run_record_2026-11.md, m8_results_2026-11-26.md, m9_results_2026-11-27.md, m9_run_record_2026-11.md (freeze dates and run windows).", "design_decisions.md §6, §7, §10."]);

pres.writeFile({ fileName: OUT }).then((f) => console.log("wrote " + f + " (" + n + " slides)"));
