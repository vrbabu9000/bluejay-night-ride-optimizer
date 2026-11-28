"""Build the plain-language project update PDF (26 Nov 2026). ARCHIVED COPY.

Kept on 27 Nov 2026 so the 26 Nov PDF stays reproducible; the current builder is
build_status_update.py. The figures it reads (docs/presentations/final/figures/) may
have been redrawn since 26 Nov, so a rebuild can differ from the saved PDF in the
figures only.

Run from the repo root:
    .venv/bin/python docs/presentations/status/build_status_update_2026-11-26.py

Writes BlueJay_Project_Update_2026-11-26.pdf next to this file.

Figures are reused, not redrawn: the five approved result figures (PNG) in
docs/presentations/final/figures/ (built by make_result_figures.py). Figure B is not used.

Every number is copied from a dated source:
- docs/technical/research_notes/m5b_preview_2026-11-16.md (MILP C vs greedy G, first hour)
- docs/technical/research_notes/m5c_results_2026-11-17.md (C-F vs C)
- docs/technical/research_notes/m5c_diagnostic_results_2026-11-18.md (where C spends time)
- docs/technical/research_notes/m5d_results_2026-11-21.md (C-S6 vs C, fresh nights)
- docs/technical/research_notes/m6_results_2026-11-24.md (full evening, compute)
- docs/technical/research_notes/m7_results_2026-11-24.md (Lyft-rule grid, H3)
- docs/technical/research_notes/m8_results_2026-11-26.md (sensitivity)
- docs/presentations/final/figure_notes.md (figure wording, 27 of 30 nights)
- docs/presentations/final/design_decisions.md (0.2 s / 385 s re-plan times, 23.3 h night)
- docs/technical/decision_log.md (status of D-51 and D-63 to D-66: all proposed;
  D-59 for busy load = 1.3 times normal demand)
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

HERE = Path(__file__).resolve().parent
FINAL_FIG = HERE.parent / "final" / "figures"
OUT = HERE / "BlueJay_Project_Update_2026-11-26.pdf"
DATE = "26 Nov 2026"

NAVY = "#002D72"   # Hopkins blue
GREY = "#6B7280"
LIGHT = "#EEF3F9"

# ---------------------------------------------------------------- styles

H1 = ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=19, leading=23,
                    textColor=colors.HexColor(NAVY), spaceAfter=2)
SUB = ParagraphStyle("SUB", fontName="Helvetica", fontSize=9.5, leading=12,
                     textColor=colors.HexColor(GREY), spaceAfter=10)
H2 = ParagraphStyle("H2", fontName="Helvetica-Bold", fontSize=13, leading=16,
                    textColor=colors.HexColor(NAVY), spaceBefore=6, spaceAfter=5)
BODY = ParagraphStyle("BODY", fontName="Helvetica", fontSize=10, leading=13.5,
                      alignment=TA_LEFT, spaceAfter=5)
SMALL = ParagraphStyle("SMALL", parent=BODY, fontSize=8.5, leading=11,
                       textColor=colors.HexColor(GREY))
BIG = ParagraphStyle("BIG", parent=BODY, fontSize=11, leading=15,
                     textColor=colors.HexColor(NAVY), spaceAfter=0)
CELL = ParagraphStyle("CELL", parent=BODY, fontSize=9, leading=11.5, spaceAfter=0)
CELLB = ParagraphStyle("CELLB", parent=CELL, fontName="Helvetica-Bold")


def box(flowables, bg=LIGHT, border=NAVY):
    t = Table([[flowables]], colWidths=[7.0 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
        ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor(border)),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def grid(rows, widths, header=True):
    data = [[Paragraph(c, CELLB if (header and r == 0) else CELL) for c in row]
            for r, row in enumerate(rows)]
    t = Table(data, colWidths=[w * inch for w in widths], repeatRows=1)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#D1D5DB")),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(LIGHT)),
                  ("LINEBELOW", (0, 0), (-1, 0), 1, colors.HexColor(NAVY))]
    t.setStyle(TableStyle(style))
    return t


def img(name, width_in=7.0):
    from PIL import Image as PILImage
    path = FINAL_FIG / name
    w, h = PILImage.open(path).size
    return Image(str(path), width=width_in * inch, height=width_in * inch * h / w)


def bullets(items):
    return [Paragraph("• " + t, BODY) for t in items]


def src(text):
    return Paragraph("<i>Source: " + text + "</i>", SMALL)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor(GREY))
    canvas.drawString(0.75 * inch, 0.5 * inch,
                      f"Blue Jay Night Ride optimizer · project update · {DATE} · "
                      "all nights are synthetic, built from April 2026 aggregates")
    canvas.drawRightString(7.75 * inch, 0.5 * inch, f"{doc.page}")
    canvas.restoreState()


# ---------------------------------------------------------------- content

def page_summary(s):
    s += [Paragraph("Blue Jay Night Ride: where the project stands", H1),
          Paragraph(f"Project update, {DATE} · for the team and Prof. Kearsley, "
                    "before the final presentation on 1 Dec", SUB)]
    s.append(box([Paragraph(
        "<b>What we asked.</b> When the night shuttle's vans fall behind, when should a "
        "waiting rider be handed to Lyft? To answer fairly, we first had to settle how the "
        "vans themselves are dispatched. "
        "<b>What we found.</b> A dispatcher that re-plans all open requests together reaches "
        "clearly more riders within 20 minutes than a simple greedy one in every condition we "
        "tested, most of all on busy nights. With five vans, Lyft rules that act on a rider's "
        "<i>predicted</i> wait reach the most riders per Lyft booked, and this holds when "
        "we move our guesses about rider patience, Lyft speed and acceptance. With a sixth "
        "van, the Lyft rules matter much less. "
        "<b>What is left.</b> Writing the final report and slides, and five team decisions "
        "that are still proposals.", BIG)]))
    s.append(Spacer(1, 10))
    s.append(Paragraph("Status at a glance", H2))
    s.append(grid([
        ["Step", "What it answered", "Status"],
        ["M5b", "Does re-planning beat greedy? (first hour, 300 runs)", "Done 16 Nov: yes"],
        ["M5a, M5c, M5d", "Can the exact dispatcher handle busy nights fast enough? "
         "Two shortcuts tested", "Done 21 Nov: no tested option is both fast and free"],
        ["M6", "Is a full normal evening affordable to simulate?", "Done 21 Nov: yes, "
         "8.5 min median"],
        ["M7", "Which Lyft rules help, with 5 and 6 vans? (360 runs)", "Done 24 Nov"],
        ["M8", "Do the Lyft results survive other assumptions? (780 runs)",
         "Done 26 Nov"],
        ["Report", "Final slides and write-up; team decisions D-51, D-63 to D-66",
         "Open; final talk 1 Dec"],
    ], [1.15, 3.85, 2.0]))
    s.append(Spacer(1, 8))
    s.append(Paragraph(
        "<b>Names used here.</b> <b>MILP (C)</b>: our optimizer, which re-plans every "
        "van's route exactly at each event. <b>Greedy (G)</b>: slots each new request in "
        "and never revisits it. <b>Not reached</b>: a request with no van or Lyft at the "
        "curb within 20 minutes (cancelled riders count). <b>pp</b>: percentage points. "
        "<b>Normal / busy night</b>: the April-based demand, and 1.3 times it.", SMALL))
    s.append(Paragraph(
        "<b>How to read the numbers.</b> Rider patience, no-shows and Lyft delay are "
        "assumptions, so a level such as \"22% not reached\" is not a Hopkins fact. "
        "The claim is the <i>difference</i> between policies run on the same synthetic "
        "nights. Nothing here is a recommendation to Hopkins.", SMALL))
    s.append(PageBreak())


def page_milp(s):
    s.append(Paragraph("1. Re-planning beats greedy, and more so on busy vans", H2))
    s.append(Paragraph(
        "On the same nights, our MILP left fewer riders waiting past 20 minutes than "
        "greedy in every condition, and well outside the ±2-point band agreed in "
        "advance as the margin for \"no worse\".", BODY))
    s.append(img("fig_a_gap_by_condition.png"))
    s += bullets([
        "<b>Main test</b> (5 vans, normal night, first hour, 30 nights): 22.3% not reached "
        "against 28.7%, a gap of 6.35 points (95% interval 4.17 to 8.65). The MILP did "
        "better on 27 of 30 nights.",
        "<b>Fresh nights agree</b> (M5d, 30 new nights): 7.60 points at normal load, "
        "10.72 at busy load.",
        "<b>Full evenings</b> (M6, 5 evenings, description only): the MILP reached more "
        "riders on all five, by 4 to 14 points.",
        "Greedy is a fair but simple baseline, not TransLoc, which also re-plans.",
    ])
    s.append(src("m5b_preview_2026-11-16.md; m5d_results_2026-11-21.md; "
                 "m6_results_2026-11-24.md; figure_notes.md (Figures A and B)."))
    s.append(PageBreak())


def page_compute(s):
    s.append(Paragraph("2. Exact re-planning is slow on busy nights; shortcuts cost riders",
                       H2))
    s.append(Paragraph(
        "The MILP's strength is that it reorders every stop, including drop-offs of riders "
        "already aboard. That same step makes it slow when vans are full. We timed it "
        "first without looking at any rider result (M5a), then tested two "
        "shortcuts against pass marks fixed before the runs. Neither is both fast enough "
        "and free.", BODY))
    s.append(img("fig_c_speed_vs_riders.png"))
    s += bullets([
        "<b>Why it is slow:</b> a typical re-plan took 0.2 s with 3 riders "
        "aboard and 385 s with 7; one busy first hour took 23.3&nbsp;h of computing. On busy nights, re-plans with a van carrying 6 or "
        "more parties are 11% of re-plans but 65% of the time.",
        "<b>Fixed drop order</b> (M5c): median 15.2 min per busy hour, just over the 15-min "
        "budget, and 2.08 more points not reached (0.50 to 3.78). Kept the MILP.",
        "<b>Fixed only in full vans</b> (M5d, fresh nights): no measurable rider cost "
        "(+0.12, interval −0.68 to +0.92); worst night cut from 6.4 h to 2.1 h, but "
        "median 38.2 min, still over budget. A tested safety valve, not a cure.",
        "<b>Normal evenings are affordable</b> (M6): 8.5 min median per full evening. So "
        "the Lyft study runs on normal evenings; busy full evenings are a stated limit.",
    ])
    s.append(src("design_decisions.md (items 4, 6); m5c_results_2026-11-17.md; "
                 "m5c_diagnostic_results_2026-11-18.md; m5d_results_2026-11-21.md; "
                 "m6_results_2026-11-24.md."))
    s.append(PageBreak())


def page_lyft(s):
    s.append(Paragraph("3. Lyft rules matter with five vans, barely with six", H2))
    s.append(Paragraph(
        "With the five vans in service, handing some riders to Lyft reaches more riders, "
        "at the price of more bookings. Rules that look at a rider's <i>predicted</i> wait "
        "get more for each booking than rules that wait for time to pass. A sixth van "
        "does more than any Lyft rule.", BODY))
    s.append(img("fig_d_lyft_rules.png"))
    s += bullets([
        "<b>The one formal test (H3) is supported:</b> the Lyft rules change results less "
        "with six vans than with five, by 2.74 points (interval 2.12 to 3.42).",
        "<b>Five vans</b> (30 full evenings): \"Lyft sooner by 2 min\" cuts riders not "
        "reached from 23.8% to 15.6%, at 12.1 bookings per 100 requests. "
        "\"After 10 min\" books 7.6 per 100 but reaches no more riders than \"After 15 "
        "min\".",
        "<b>Six vans:</b> every rule sits within about 2 points of Never (14.2% not "
        "reached).",
        "\"After 10 min with no van assigned\" never fired: our dispatcher assigns every "
        "rider a van within minutes. Under the assumed patience, 28 to 47% of riders "
        "handed to Lyft cancel before it arrives.",
    ])
    s.append(src("m7_results_2026-11-24.md; figure_notes.md (Figure D)."))
    s.append(PageBreak())


def page_sensitivity(s):
    s.append(Paragraph("4. The ranking holds when our guesses move", H2))
    s.append(Paragraph(
        "Prof. Kearsley's 25 Nov review asked what happens if our assumptions about rider "
        "patience, Lyft arrival time and acceptance are wrong. We moved each one down and "
        "up. The two predicted-wait rules (blue) stay clearly better than vans only in "
        "every setting; the two elapsed-wait rules (grey) lose their effect in several. "
        "This is a sensitivity analysis planned after M7, not a test.", BODY))
    s.append(img("fig_e_sensitivity.png"))
    s += bullets([
        "<b>Patience matters most.</b> The best rule's gain runs from 4.6 points "
        "(impatient riders, median 12 min) to 11.0 (patient, 27 min); 8.2 at our base "
        "guess.",
        "<b>Why the grey rules fall:</b> they act after 10 or 15 minutes, so with impatient "
        "riders or a slow Lyft most of their transfers cancel before the Lyft arrives.",
        "<b>What to say:</b> the size of the gain is uncertain; which rule is better is "
        "not. Assumptions were moved one at a time, never jointly.",
    ])
    s.append(src("m8_results_2026-11-26.md; figure_notes.md (Figure E)."))
    s.append(PageBreak())


def page_remaining(s):
    s.append(Paragraph("What is left before 1 Dec", H2))
    s.append(Paragraph(
        "The simulation work is finished. What remains is writing it up and five team "
        "decisions. Each is recorded in the decision log as <b>proposed</b>; none is "
        "approved yet.", BODY))
    s.append(grid([
        ["Decision", "What the team confirms", "Status"],
        ["D-51", "Hold the MILP fixed as the van dispatcher, scoped to normal nights at 5 "
         "and 6 vans; busy full evenings reported as a computing limit", "Proposed"],
        ["D-63", "Record M5c: the fixed-drop-order shortcut is not adopted", "Proposed"],
        ["D-64", "Record M5d: the full-van shortcut is a tested safety valve; D-51 scope "
         "unchanged", "Proposed"],
        ["D-65", "Approve M7 as run; decide how to treat rules that tie each other at six "
         "vans (labelled as a later amendment if adopted)", "Proposed"],
        ["D-66", "Approve or amend the M8 sensitivity record", "Proposed"],
    ], [0.8, 5.0, 1.2]))
    s.append(Spacer(1, 6))
    s += bullets([
        "Final slides and write-up, built on Figures A, C, D and E.",
        "Final presentation on 1 Dec.",
    ])
    s.append(Paragraph("What these results do not show", H2))
    s += bullets([
        "<b>Real nights.</b> Every night is synthetic, built to match April 2026's "
        "dashboard totals; we had no trip-level records.",
        "<b>Real levels.</b> Rider patience, no-shows and Lyft delay are assumed. The "
        "differences between policies are the claim, not the percentages.",
        "<b>TransLoc.</b> Greedy is a baseline, not the current system, which also "
        "re-plans.",
        "<b>Busy full evenings.</b> Too slow to simulate with the exact MILP; the Lyft "
        "study covers normal evenings only, so busy-night questions were not tested.",
        "<b>Joint changes.</b> M8 moved one assumption at a time, at five vans only.",
        "<b>Cost.</b> No price is put on a Lyft ride, so no rule is scored as \"best\".",
        "<b>A recommendation.</b> The study reports trade-offs; it does not recommend a "
        "rule to Hopkins.",
    ])
    s.append(Spacer(1, 4))
    s.append(src("decision_log.md (D-51 confirmation, D-63 to D-66); "
                 "m7_results_2026-11-24.md (sections 8, 9); m8_results_2026-11-26.md "
                 "(sections 7, 8)."))


def build():
    s = []
    page_summary(s)
    page_milp(s)
    page_compute(s)
    page_lyft(s)
    page_sensitivity(s)
    page_remaining(s)

    doc = SimpleDocTemplate(str(OUT), pagesize=letter, leftMargin=0.75 * inch,
                            rightMargin=0.75 * inch, topMargin=0.7 * inch,
                            bottomMargin=0.75 * inch,
                            title=f"Blue Jay Night Ride: project update ({DATE})",
                            author="Blue Jay Night Ride project team")
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print(OUT)


if __name__ == "__main__":
    build()
