"""Apply the v0.6 (M10) changes and the five revalidation fixes to the teammate's redesigned deck.

Input : the teammate's deck (~/Downloads/BlueJay_Final_Presentation.pptx, 30 Nov 2026, 19.1 MB, not kept in the repo) (redesign of v0.5, 48 slides: 4 opening slides, then v0.6 slides 2..44 at +4).
Output: BlueJay_Final_v0.7.pptx. Only the listed shapes change; speaker notes come from v0.6 (with fixes).
"""
import copy
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import PP_PLACEHOLDER

SRC, V06, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
p = Presentation(SRC)
v6 = Presentation(V06)
log = []


def shape(slide, name=None, text=None):
    hits = [s for s in slide.shapes if (name is None or s.name == name) and
            (text is None or (s.has_text_frame and text in s.text_frame.text))]
    assert len(hits) == 1, (name, text, len(hits))
    return hits[0]


def set_runs(par, texts):
    """Keep the paragraph's first len(texts) runs (and their formatting), set their text, drop the rest."""
    runs = par.runs
    assert len(runs) >= len(texts), (len(runs), texts)
    for r, t in zip(runs, texts):
        r.text = t
    for r in runs[len(texts):]:
        r._r.getparent().remove(r._r)


def retext(slide, old, new, name=None):
    sh = shape(slide, name=name, text=old)
    par = [q for q in sh.text_frame.paragraphs if old in "".join(r.text for r in q.runs)]
    assert len(par) == 1
    full = "".join(r.text for r in par[0].runs)
    set_runs(par[0], [full.replace(old, new)])
    log.append(f"slide {SL}: '{old[:50]}' -> '{new[:60]}'")


def cell(c, t, bold=None, color=None):
    runs = [r for q in c.text_frame.paragraphs for r in q.runs]
    runs[0].text = t
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    if bold is not None:
        runs[0].font.bold = bold
    if color:
        runs[0].font.color.rgb = RGBColor.from_string(color)


S = lambda n: p.slides[n - 1]   # physical slide n

# ---------------------------------------------------------------- slide 19 (physical 23): M10 full evenings
SL = 23
s = S(23)
retext(s, "A follow-up to slide 13: cap every rule at the same number of Lyfts a night. Does predicting the delay still win?",
       "If the number of Lyft handovers is capped instead of priced, which rule should spend the cap? "
       "Both rules get the same cap: 11 an evening, 0.85 of what “after 10 min” uses with no cap.")
retext(s, "Rule, capped at 5/night", "Rule, capped at 11")
retext(s, "Lyft bookings/night", "Lyft bookings per 100")
t = shape(s, name="Table 35").table
rows = [("Wait, then send", "After 10 min of waiting", "5.6", "22.0%", "12.3 min"),
        ("Predict, then send", "Predicted wait over 15 min", "6.0", "19.0%", "11.9 min"),
        ("Difference (95% range)", "Same evenings, paired", "+0.5 (0.1 to 0.9)",
         "3.0 points fewer (2.0 to 4.0)", "about the same")]
for r, vals in zip(t.rows, rows):
    for c, v in zip(list(r.cells)[1:], vals):
        cell(c, v)
log.append("slide 19: table -> M10 full-evening numbers (rows: after 10 min, predicted wait > 15, difference)")
# the third row's icon (pacing gauge) no longer fits a difference row
icon = [sh for sh in s.shapes if sh.name == "Graphic 98"]
assert len(icon) == 1
icon[0]._element.getparent().remove(icon[0]._element)
log.append("slide 19: removed the pacing icon from the third row (that row is now the difference)")
box = shape(s, name="TextBox 45").text_frame
pars = box.paragraphs
set_runs(pars[0], ["Look back\t", ":  hand over after 10 min of waiting"])
set_runs(pars[1], ["Look ahead\t", ":  hand over when the van's predicted pickup"])
set_runs(pars[2], ["\t   is over 15 min after the request"])
set_runs(pars[3], ["Setting\t", ":  5 vans, 30 full normal evenings;"])
set_runs(pars[4], ["\t   base rider assumptions, as on slide 13"])
log.append("slide 19: definitions box -> look back / look ahead / setting (θ lines removed)")
retext(s, "Addendum (MP-1): personal follow-up, L5 scale (2 vans, 28 requests/night, 30 nights). Not yet reviewed by the team.",
       "Comparisons fixed before the runs, after a small pilot was seen. One cap value, one assumption setting. "
       "Not yet reviewed by the team.")
retext(s, "Same Lyft spend: predicting the delay beats waiting for it, about 9 points fewer riders left waiting past 20 minutes.",
       "Same cap: predicting the wait still beats waiting for it, 3 points fewer requests missed, "
       "about the same bookings.")
retext(s, "Source: research_notes/miles_lyft_budget_results.md (headline comparison; Phase 2, Phase 3); design doc §4, §5 (MP-1).",
       "Source: research_notes/m10_results_2026-11-30.md; plan m10_plan_2026-11.md (frozen 30 Nov before any run); "
       "idea and cap code: miles_lyft_budget_results.md (MP-1).")

# ---------------------------------------------------------------- slide 20 (physical 24): honest dominance wording
SL = 24
s = S(24)
retext(s, "Dominates the flat cap on the primary measure and the worst-case tail, same spend. The typical rider's wait is about the same, not better.",
       "Same bookings and share reached; only the slowest waits are shorter (P90 −0.27 min). "
       "Typical wait about the same.")
retext(s, "Addendum (MP-1): personal follow-up, same L5 scale. Not yet reviewed by the team.",
       "Addendum (MP-1): personal follow-up, small pilot (L5: 2 vans, 28 requests/night, 30 nights). Not yet reviewed by the team.")
retext(s, "Same total Lyft, shaped by weekday instead of flat: statistically dominates the flat cap, no extra spend.",
       "Same total Lyft, shaped by weekday: same bookings and share reached, slightly shorter slowest waits.")

# ---------------------------------------------------------------- core page labels and divider (physical numbering)
for phys, old, new in [(10, "4", "6"), (25, "19", "21"), (26, "20", "22"), (27, "21", "23")]:
    SL = phys
    sh = [x for x in S(phys).shapes if x.has_text_frame and x.text_frame.text.strip() == old]
    assert len(sh) == 1, (phys, old, len(sh))
    set_runs(sh[0].text_frame.paragraphs[0], [new])
    log.append(f"slide at position {phys}: page label {old} -> {new}")
SL = 28
s = S(28)
retext(s, "Type 20 to return to the takeaways.", "Type 26 to return to the takeaways.")
for sh in s.shapes:
    if not sh.has_text_frame:
        continue
    for par in sh.text_frame.paragraphs:
        full = "".join(r.text for r in par.runs)
        m = re.match(r"B(\d+) \((\d+)\)", full)
        if m:
            k, old = int(m.group(1)), int(m.group(2))
            assert old == 22 + k, full
            set_runs(par, [full.replace(f"({old})", f"({28 + k})", 1)])
log.append("divider: 'Type 20' -> 'Type 26'; B1..B20 positions (23..42) -> (29..48)")

# ---------------------------------------------------------------- B19 (physical 47)
SL = 47
s = S(47)
retext(s, "B19  Decision status: everything the deck relies on is approved", "B19  Decision status: what is approved, and what is not yet")
tbl = shape(s, name="Table 0").table
new_tr = copy.deepcopy(tbl._tbl.tr_lst[-1])
tbl._tbl.append(new_tr)
last = tbl.rows[len(tbl.rows) - 1]
cell(last.cells[0], "Lyft cap on full evenings (slide 19; D-68) and the weekday-shaped cap on the pilot (slide 20; MP-1)")
cell(last.cells[1], "Not yet reviewed", bold=True, color="9A6B00")
log.append("B19: new last row, D-68 and MP-1 'Not yet reviewed' (amber)")
retext(s, "Each test's criteria were frozen before its runs.",
       "Each test's criteria were frozen before its runs, except the pilot cap study (slide 20).")
retext(s, "D-60 to D-67.", "D-60 to D-68; miles_lyft_budget_results.md (MP-1).")

# ---------------------------------------------------------------- speaker notes from v0.6 (with the fixes)
def v6_notes(n):
    return v6.slides[n - 1].notes_slide.notes_text_frame.text


NOTE_FIX = {
    19: [("cap the number of bookings instead", "cap the number of Lyft handovers instead"),
         ("- Codes: R1(10)+cap11", "- The cap counts handovers, not bookings: a rider who gives up during the 2-minute ordering lag uses a "
          "handover without a booking, so 11 handovers gives 9.3 and 10.1 bookings an evening.\n- Codes: R1(10)+cap11")],
    20: [("R1(10)+Month90 dominates its own flat-cap twin R1(10)+B3 (D-50 amendment 1, both primary definitions, both bookings margins) - same average spend, just shaped by weekday instead of flat.",
          "R1(10)+Month90 dominates its flat-cap twin R1(10)+B3 under D-50 amendment 1, but only through the P90 wait. "
          "Re-run 30 Nov with paired intervals (Month90 minus flat, 30 nights): not reached in 20 min −0.12 points [−0.60, +0.36], "
          "not better; P90 −0.27 min [−0.56, −0.03], better; bookings 0.00 [−0.71, +0.71], same. Do not say 'statistically dominates' "
          "or 'better on the primary measure'."),
         ("the win is concentrated in the tail (P90, and the 20-minute threshold), not the typical rider.",
          "the only gain is in the tail (P90), not the typical rider."),
         ("- docs/evidence/insights/t07.md.", "- docs/evidence/insights/t07.md.\n- deck/reviews/revalidation_v0.6_2026-11-30.md §3 (paired re-run).")],
    1: [("- Draft title; the designer owns the final title slide (the midterm used three intro slides: logo, team, title).\n", "")],
    24: [("- Q&A jump table. Backups are for questions only.",
          "- Q&A jump table. Backups are for questions only. In slide show, type the number in brackets (the slide's position) and press Enter; 26 returns to the takeaways.")],
    43: [("D-60 to D-67).", "D-60 to D-68).")],
}


def v6_index(phys):
    if phys <= 3:
        return None          # logo, team, artwork: no notes
    if phys == 4:
        return None          # cover title (artwork)
    if phys == 5:
        return 1             # 'When ...' : v0.6 slide 1, the two questions
    return phys - 4


for phys, slide in enumerate(p.slides, 1):
    n = v6_index(phys)
    if n is None:
        continue
    txt = v6_notes(n)
    for old, new in NOTE_FIX.get(n, []):
        assert old in txt, (n, old)
        txt = txt.replace(old, new)
    ns = slide.notes_slide
    if ns.notes_text_frame is None:      # notes master here has no body placeholder: clone one from slide 6's notes
        body = [sh for sh in p.slides[5].notes_slide.placeholders if sh.placeholder_format.type == PP_PLACEHOLDER.BODY][0]
        el = copy.deepcopy(body._element)
        ids = [int(x) for x in ns.shapes._spTree.xpath('.//p:cNvPr/@id')]
        el.xpath('./p:nvSpPr/p:cNvPr')[0].set('id', str(max(ids + [1]) + 1))
        ns.shapes._spTree.append(el)
        log.append(f"notes: position {phys} had no notes body; added one")
    ns.notes_text_frame.text = txt
log.append("notes: every slide from position 5 on takes v0.6's notes (slide n at position n+4); fixes on 1, 19, 20, 24, 43")

p.save(OUT)
print("\n".join(log))
