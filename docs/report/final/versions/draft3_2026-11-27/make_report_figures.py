"""Result figures A-E for the final report, redrawn at print size.

The same five figures as the final presentation (docs/presentations/final/make_result_figures.py), with the
same content, layout and wording, from the same data files and with the same assertions on every plotted value.
Only the size changes: each figure is drawn at its printed width (fig_style: TEXTW 6.75 in, COLW 3.25 in) and
included in the .tex without width=, so the 7-9 pt text sizes below are the printed sizes. The slide titles are
not drawn inside the figures; each title is the first sentence of the figure's caption in the report.

  A  fig_a_gap_by_condition  MILP (C) minus greedy (G), share not reached within 20 min, by condition (M5b)
  B  fig_b_every_night       one dot per primary night (base, 5 vans), C vs G (M5b)
  C  fig_c_speed_vs_riders   compute vs riders at high load (M5b, M5c, M5d)
  D  fig_d_lyft_rules        Lyft-rule trade-off, 5 and 6 vans (M7)
  E  fig_e_sensitivity       gain of each Lyft rule as patience, Lyft delay and acceptance move (M8)

Data (git-ignored outputs written by the frozen analyses):
  outputs/sim/m5/m5b/comparison_preview_per_night.csv, outputs/sim/m5/m5c/comparison_m5c_per_night.csv,
  outputs/sim/m5/m5d/comparison_m5d_per_night.csv, outputs/sim/m5/{m5b,m5c,m5d}/*/r*/rep1/manifest.json,
  outputs/sim/m7/per_night.csv, outputs/sim/m7/pair_intervals.csv, outputs/sim/m8/effects.csv
Expected values: docs/technical/research_notes/m5b_preview_2026-11-16.md, m5c_results_2026-11-17.md,
  m5d_results_2026-11-21.md, m7_results_2026-11-24.md, m8_results_2026-11-26.md (and figure_notes.md).

Run:  .venv/bin/python docs/report/final/make_report_figures.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.transforms as mtrans  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
from sim.m5 import paired_bootstrap  # noqa: E402
from fig_style import COLW, FS, TEXTW, apply_style, save  # noqa: E402

apply_style()
plt.rcParams.update({"axes.unicode_minus": True})

# The presentation palette: one brand blue for the MILP and the predicted-wait rules, greys for the rest.
BLUE, BLUE_LIGHT, BLUE_PALE = "#002D72", "#4A90C8", "#E8F0F9"
INK, GREY, GREY_LIGHT, GREY_PALE, LINE = "#1F2937", "#6B7280", "#D1D5DB", "#F3F4F6", "#9CA3AF"
MINUS = "−"
M5 = ROOT / "outputs/sim/m5"
CSV = M5 / "m5b/comparison_preview_per_night.csv"


def _axes_clean(ax, left=True):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(LINE)
    ax.spines["left"].set_visible(left)
    ax.tick_params(colors=GREY, labelsize=FS["small"], length=0, pad=3)


def _box_text(ax, x, y, text, fc, ec, tc, transform=None, weight="normal", size=None, ha="center", pad=0.35):
    """Text in a rounded box (the slide's flat Visio-style shapes), drawn at its natural size."""
    return ax.text(x, y, text, ha=ha, va="center", color=tc, fontsize=size or FS["body"], fontweight=weight,
                   transform=transform or ax.transData, zorder=6, linespacing=1.2,
                   bbox=dict(boxstyle=f"round,pad={pad},rounding_size=0.5", fc=fc, ec=ec, lw=0.8))


# ------------------------------------------------------------------ A
ROWS = [  # (cell prefix, label, highlighted, expected mean, lo, hi) from m5b_preview_2026-11-16.md
    ("2 ", "6 vans, normal night", False, -4.17, -5.68, -2.71),
    ("1 ", "5 vans, normal night", True, -6.35, -8.65, -4.17),
    ("3 ", "5 vans, busy night", False, -12.47, -14.78, -10.10),
]


def fmt(v):
    return f"{MINUS}{abs(round(v)):.0f} pp" if v < 0 else f"+{round(v):.0f} pp"


def figure_a(df):
    stats = []
    for prefix, label, hi_lite, em, elo, ehi in ROWS:
        c = df[df.cell.str.startswith(prefix)]
        mean, lo, hi, n = paired_bootstrap(c.C_not_reached_20_pp - c.G_not_reached_20_pp)
        assert (round(mean, 2), round(lo, 2), round(hi, 2)) == (em, elo, ehi), (label, mean, lo, hi)
        stats.append((label, hi_lite, mean, lo, hi, n))

    fig = plt.figure(figsize=(TEXTW, 2.6))
    ax = fig.add_axes([0.275, 0.33, 0.705, 0.55])
    xmin, xmax = -16, 6
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-0.9, len(stats) - 0.5)
    ax.invert_yaxis()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=GREY, labelsize=FS["small"], length=0, pad=3)
    ax.set_xticks(range(-15, 6, 5))
    ax.set_xticklabels([f"{MINUS}{abs(t)}" if t < 0 else ("0" if t == 0 else f"+{t}") for t in range(-15, 6, 5)])

    ax.fill_between([-2, 2], [-0.45, -0.45], [len(stats) - 0.5] * 2, color=GREY_PALE, zorder=0, lw=0)
    ax.plot([0, 0], [-0.45, len(stats) - 0.5], color=LINE, lw=0.9, zorder=1)
    _box_text(ax, 0, -0.72, "Agreed margin (±2 pp)", "white", GREY_LIGHT, GREY, size=FS["small"])

    lab_tr = mtrans.blended_transform_factory(ax.transAxes, ax.transData)
    for i, (label, hi_lite, mean, lo, hi, n) in enumerate(stats):
        ax.add_patch(FancyBboxPatch((xmin, i - 0.36), xmax - xmin, 0.72, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc=BLUE_PALE if hi_lite else "none", ec=BLUE_LIGHT if hi_lite else GREY_LIGHT,
                                    lw=1.0 if hi_lite else 0.6, zorder=0.5, clip_on=False))
        col = BLUE if hi_lite else BLUE_LIGHT
        ax.plot([lo, hi], [i, i], color=col, lw=1.8, solid_capstyle="round", zorder=5)
        for e in (lo, hi):
            ax.plot([e, e], [i - 0.1, i + 0.1], color=col, lw=1.2, zorder=5)
        ax.scatter([mean], [i], s=45, color=col, edgecolor="white", linewidth=1.0, zorder=6)
        ax.text(mean, i - 0.17, fmt(mean), ha="center", va="bottom", fontsize=FS["body"], color=col,
                fontweight="bold", zorder=6)
        _box_text(ax, -0.025, i, label, BLUE if hi_lite else "white", BLUE if hi_lite else LINE,
                  "white" if hi_lite else INK, transform=lab_tr, weight="bold" if hi_lite else "normal",
                  ha="right", pad=0.45)

    for x0, x1, txt, col in ((-2.4, -15.5, "MILP better", BLUE), (2.4, 5.6, "greedy better", GREY)):
        ax.add_patch(FancyArrowPatch((x0, 3.42), (x1, 3.42), arrowstyle="-|>,head_length=4,head_width=2.5",
                                     color=col, lw=1.0, clip_on=False, zorder=3))
        ax.text((x0 + x1) / 2, 3.33, txt, ha="center", va="bottom", color=col, fontsize=FS["body"],
                fontweight="bold", clip_on=False)
    fig.text(0.61, 0.015, "Requests not reached within 20 min: MILP minus greedy (percentage points)",
             ha="center", va="bottom", color=INK, fontsize=FS["body"])
    save(fig, "fig_a_gap_by_condition")


# ------------------------------------------------------------------ B
def figure_b(df):
    p = df[df.cell.str.startswith("1 ")]
    g, c = p.G_not_reached_20_pp.to_numpy(), p.C_not_reached_20_pp.to_numpy()
    better, tie, worse = int((c < g).sum()), int((c == g).sum()), int((c > g).sum())
    assert (better, tie, worse) == (27, 1, 2), (better, tie, worse)

    fig = plt.figure(figsize=(COLW, 2.95))
    ax = fig.add_axes([0.20, 0.15, 0.74, 0.80])
    lo, hi = 10, 46
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_aspect("equal")
    _axes_clean(ax)
    ax.tick_params(axis="x", pad=5)
    ticks = range(10, 46, 10)
    ax.set_xticks(ticks), ax.set_yticks(ticks)
    ax.set_xticklabels([f"{t}%" if t > lo else "" for t in ticks])  # the shared 10% corner is labelled once
    ax.set_yticklabels([f"{t}%" for t in ticks])
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (hi, lo)], closed=True, fc=BLUE_PALE, ec="none", zorder=0))
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (lo, hi)], closed=True, fc=GREY_PALE, ec="none", zorder=0))
    ax.plot([lo, hi], [lo, hi], color=LINE, lw=0.9, ls=(0, (5, 3)), zorder=1)

    seen = {}
    for gi, ci in zip(g, c):   # identical nights nudged apart along the diagonal so every night shows
        k = seen.get((gi, ci), 0)
        seen[(gi, ci)] = k + 1
        dx = 0.55 * k
        col = BLUE if ci < gi else (GREY if ci > gi else LINE)
        ax.scatter([gi + dx], [ci + dx], s=22, color=col, edgecolor="white", linewidth=0.6, zorder=4)

    _box_text(ax, 39.5, 13.2, "MILP better", BLUE, BLUE, "white", weight="bold")
    _box_text(ax, 16.5, 42.8, "Greedy better", "white", GREY, GREY, weight="bold")
    t = _box_text(ax, 33.5, 43.0, "Same result", "white", LINE, GREY, size=FS["small"])
    ax.plot([37.6, 44.5], [43.0, 44.5], color=LINE, lw=0.8, zorder=2)
    ax.set_xlabel("Greedy: % not reached within 20 min", color=INK)
    ax.set_ylabel("MILP: % not reached within 20 min", color=INK)
    save(fig, "fig_b_every_night", max_width=COLW)
    return better, len(g)


# ------------------------------------------------------------------ C
def _median_min(folder, cell):
    w = [json.loads(f.read_text())["wall_s"] for f in (M5 / folder / cell).glob("r*/rep1/manifest.json")]
    assert len(w) == 30, (folder, cell, len(w))
    return float(pd.Series(w).median()) / 60


def figure_c(df):
    cf = pd.read_csv(M5 / "m5c/comparison_m5c_per_night.csv")
    cf = cf[cf.comparison.str.startswith("high")]
    s6 = pd.read_csv(M5 / "m5d/comparison_m5d_per_night.csv")
    s6 = s6[s6.comparison.str.startswith("high")]
    hi = df[df.cell.str.startswith("3 ")]
    gaps = {"Fixed drop order": paired_bootstrap(cf.CF_not_reached_20_pp - cf.C_not_reached_20_pp),
            "Fixed with 6+ parties": paired_bootstrap(s6.CS6_not_reached_20_pp - s6.C_not_reached_20_pp),
            "Greedy": paired_bootstrap(hi.G_not_reached_20_pp - hi.C_not_reached_20_pp)}
    expect = {"Fixed drop order": (2.08, 0.50, 3.78, 29), "Fixed with 6+ parties": (0.12, -0.68, 0.92, 30),
              "Greedy": (12.47, 10.10, 14.78, 26)}
    for k, (m, lo, h, n) in gaps.items():
        assert (round(m, 2), round(lo, 2), round(h, 2), n) == expect[k], (k, m, lo, h, n)
    t = {"MILP (exact)": _median_min("m5b", "high5_C_R0_t120"), "Fixed drop order": _median_min("m5c", "high5_CF_R0_t120"),
         "Fixed with 6+ parties": _median_min("m5d", "high5_CS6_R0_t120"),
         "Greedy": _median_min("m5b", "high5_G_R0_t120")}
    # medians quoted in the notes: C 60.6 min (M5b), C-F 15.2 min (M5c), C-S6 38.2 min (M5d), G 0.24 s (figure notes)
    assert (round(t["MILP (exact)"], 1), round(t["Fixed drop order"], 1), round(t["Fixed with 6+ parties"], 1),
            round(t["Greedy"] * 60, 2)) == (60.6, 15.2, 38.2, 0.24), t
    pts = [("MILP (exact)", t["MILP (exact)"], (0.0, 0.0, 0.0)), *[(k, t[k], gaps[k][:3]) for k in gaps]]

    fig = plt.figure(figsize=(TEXTW, 2.7))
    ax = fig.add_axes([0.10, 0.15, 0.87, 0.82])
    ax.set_xscale("log")
    ax.set_xlim(0.002, 2000)
    ax.set_ylim(-2.5, 16)
    _axes_clean(ax)
    xt = [0.01, 0.1, 1, 10, 60]
    ax.set_xticks(xt)
    ax.set_xticklabels(["0.6 s", "6 s", "1 min", "10 min", "1 h"])
    ax.minorticks_off()
    ax.set_yticks(range(0, 16, 5))
    ax.set_yticklabels(["0"] + [f"+{v}" for v in range(5, 16, 5)])
    ax.axhspan(-2, 2, color=GREY_PALE, zorder=0, lw=0)
    ax.axhline(0, color=LINE, lw=0.8, zorder=1)
    ax.axvline(15, color=GREY, lw=0.9, ls=(0, (5, 3)), zorder=1)
    ax.text(15 * 1.1, 15.3, "15-min budget", color=GREY, fontsize=FS["body"], va="center")
    ax.text(0.0024, 1.45, "±2 pp margin", color=GREY, fontsize=FS["small"], va="center")
    place = {"MILP (exact)": (0.89, 0.12), "Fixed drop order": (0.47, 0.40),
             "Fixed with 6+ parties": (0.86, 0.40), "Greedy": (0.24, 0.80)}
    for name, x, (m, lo, h) in pts:
        main = name == "MILP (exact)"
        col = BLUE if main else (GREY if name == "Greedy" else BLUE_LIGHT)
        if h != lo:
            ax.plot([x, x], [lo, h], color=col, lw=1.8, solid_capstyle="round", zorder=4)
        ax.scatter([x], [m], s=50, color=col, edgecolor="white", linewidth=1.0, zorder=5)
        fx, fy = ax.transAxes.inverted().transform(ax.transData.transform((x, m)))
        cx, cy = place[name]
        ax.plot([cx, fx], [cy, fy], color=col, lw=0.7, transform=ax.transAxes, zorder=2, clip_on=False)
        lab = (f"{name}\n{x:.0f} min per hour" if main else
               f"{name}\n< 1 s · +{m:.1f} pp" if name == "Greedy" else f"{name}\n{x:.0f} min · +{m:.1f} pp")
        _box_text(ax, cx, cy, lab, BLUE if main else "white", col, "white" if main else INK,
                  transform=ax.transAxes, weight="bold" if main else "normal", pad=0.5)
    ax.set_xlabel("Computing time per busy-night hour (log scale)", color=INK)
    ax.set_ylabel("Extra requests not reached\nvs MILP (percentage points)", color=INK)
    save(fig, "fig_c_speed_vs_riders")


# ------------------------------------------------------------------ D
M7_CSV = ROOT / "outputs/sim/m7/per_night.csv"
D_LABEL = {"R0": "Never", "R1(10)": "After 10 min", "R1(15)": "After 15 min", "R2(15)": "Predicted wait > 15 min",
           "R3(2)": "Lyft sooner by 2 min"}
D_EXPECT = {  # rule means over 30 nights (m7_results_2026-11-24.md sections 2 and 4): (not reached %, bookings /100)
    5: {"R0": (23.8, 0.0), "R1(10)": (22.4, 7.6), "R1(15)": (22.4, 1.9), "R1u(10)": (23.8, 0.0), "R2(15)": (17.5, 8.8),
        "R3(2)": (15.6, 12.1)},
    6: {"R0": (14.2, 0.0), "R1(10)": (14.5, 2.1), "R1(15)": (14.3, 0.3), "R1u(10)": (14.2, 0.0), "R2(15)": (13.3, 2.2),
        "R3(2)": (12.4, 3.4)}}
# label positions (bookings, %) at print size; each label is joined to its point by a thin connector
D_PLACE = {5: {"R0": (1.2, 26.0), "R1(15)": (3.6, 24.6), "R1(10)": (7.6, 25.2), "R2(15)": (5.2, 15.2),
               "R3(2)": (9.6, 12.4)},
           6: {"R0": (0.9, 11.4), "R1(15)": (1.4, 18.4), "R1(10)": (4.4, 17.0), "R2(15)": (7.4, 14.2),
               "R3(2)": (6.8, 11.6)}}


def figure_d():
    d = pd.read_csv(M7_CSV)
    iv = pd.read_csv(M7_CSV.with_name("pair_intervals.csv"))
    iv = iv[iv.measure == "not_reached_20_pp"]

    def better(f, a, b):          # a reaches more riders than b: upper bound of (a - b) below 0
        x = iv[(iv.fleet == f) & (iv.A == a) & (iv.B == b)]
        return bool(x.hi.iloc[0] < 0) if len(x) else bool(iv[(iv.fleet == f) & (iv.A == b) & (iv.B == a)].lo.iloc[0] > 0)
    assert len(d) == 360 and set(d.night) == {f"r{i:02d}" for i in range(30)}
    m = d.groupby(["fleet", "rule"])[["not_reached_20_pp", "lyft_per_100"]].mean()
    for f, e in D_EXPECT.items():
        for r, (y, x) in e.items():
            got = (round(m.loc[(f, r), "not_reached_20_pp"], 1), round(m.loc[(f, r), "lyft_per_100"], 1))
            assert got == (y, x), (f, r, got)
    assert (m.loc[5, "R1u(10)"] == m.loc[5, "R0"]).all() and (m.loc[6, "R1u(10)"] == m.loc[6, "R0"]).all()

    fig = plt.figure(figsize=(TEXTW, 2.75))
    axes = [fig.add_axes([0.085, 0.20, 0.40, 0.70]), fig.add_axes([0.575, 0.20, 0.40, 0.70])]
    fronts = {}
    for ax, f in zip(axes, (5, 6)):
        pts = {r: (m.loc[(f, r), "lyft_per_100"], m.loc[(f, r), "not_reached_20_pp"]) for r in D_LABEL}
        front = sorted((r for r in pts if all(better(f, r, b) for b in pts if pts[b][0] < pts[r][0])),
                       key=lambda r: pts[r][0])
        assert front == (["R0", "R1(15)", "R2(15)", "R3(2)"] if f == 5 else ["R0", "R2(15)", "R3(2)"]), (f, front)
        fronts[f] = front
        ax.set_xlim(-0.8, 13.5)
        ax.set_ylim(10, 27)
        _axes_clean(ax)
        ax.set_xticks(range(0, 13, 4))
        ax.set_yticks(range(10, 26, 5))
        ax.set_yticklabels([f"{v}%" for v in range(10, 26, 5)])
        ax.plot([pts[r][0] for r in front], [pts[r][1] for r in front], color=BLUE_LIGHT, lw=1.2, zorder=2)
        for r, (x, y) in pts.items():
            on = r in front
            ax.scatter([x], [y], s=40, color=BLUE if on else "white", edgecolor=BLUE if on else GREY, linewidth=1.1,
                       zorder=5)
            lx, ly = D_PLACE[f][r]
            ax.plot([x, lx], [y, ly], color=LINE, lw=0.6, zorder=3)
            ax.text(lx, ly, D_LABEL[r], ha="center", va="center", fontsize=FS["body"], color=INK if on else GREY,
                    zorder=6, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"))
        ax.set_title(f"{f} vans", fontsize=FS["title"] + 0.5, fontweight="bold", color=BLUE if f == 5 else INK,
                     loc="left", pad=4)
        ax.set_xlabel("Lyft bookings per 100 requests", color=INK)
    axes[0].set_ylabel("Not reached within 20 min", color=INK)
    fig.text(0.085, 0.01, "“After 10 min with no van assigned” made no transfers: it sits on “Never”.",
             fontsize=FS["small"], color=GREY, ha="left", va="bottom")
    save(fig, "fig_d_lyft_rules")
    return fronts


# ------------------------------------------------------------------ E
M8_CSV = ROOT / "outputs/sim/m8/effects.csv"
E_RULES = [("R3(2)", BLUE, 1.8), ("R2(15)", BLUE_LIGHT, 1.8), ("R1(10)", GREY, 1.2), ("R1(15)", LINE, 1.2)]
E_PANELS = [
    ("Rider patience", ["patience_short", "base", "patience_long"], ["12 min", "18 min", "27 min"], 1, "median"),
    ("Lyft arrival delay", ["lyft_fast", "base", "lyft_slow"], ["5 min", "8 min", "12 min"], 1, "median"),
    ("Riders accepting Lyft", ["base", "consent_80", "consent_60"], ["100%", "80%", "60%"], 0, "")]
E_EXPECT = {  # R3(2) effect (pp, 95%) per setting, m8_results_2026-11-26.md section 2
    "base": (-8.2, -9.6, -6.8), "patience_short": (-4.6, -5.6, -3.5), "patience_long": (-11.0, -12.4, -9.6),
    "lyft_fast": (-9.4, -10.9, -8.0), "lyft_slow": (-5.8, -7.0, -4.6), "consent_80": (-6.5, -7.9, -5.1),
    "consent_60": (-6.0, -7.2, -4.8)}
E_LABEL_Y = {"R3(2)": 7.0, "R2(15)": 4.2, "R1(10)": 1.8, "R1(15)": -0.6}


def figure_e():
    t = pd.read_csv(M8_CSV).set_index(["setting", "rule"])
    for st, (e, lo, hi) in E_EXPECT.items():
        x = t.loc[(st, "R3(2)")]
        assert (round(x.effect, 1), round(x.effect_lo, 1), round(x.effect_hi, 1)) == (e, lo, hi), (st, x)
    for st in E_EXPECT:
        assert t.loc[(st, "R2(15)"), "effect_hi"] < 0 and t.loc[(st, "R3(2)"), "effect_hi"] < 0, st

    fig = plt.figure(figsize=(TEXTW, 2.85))
    w, gap, x0 = 0.212, 0.022, 0.085
    axes = [fig.add_axes([x0 + i * (w + gap), 0.20, w, 0.68]) for i in range(3)]
    for k, (ax, (title, sts, ticks, base_i, note)) in enumerate(zip(axes, E_PANELS)):
        ax.set_xlim(-0.3, 2.3)
        ax.set_ylim(-2.5, 13)
        _axes_clean(ax, left=(k == 0))
        ax.set_yticks(range(0, 13, 4))
        ax.set_yticklabels([str(v) for v in range(0, 13, 4)] if k == 0 else [])
        ax.set_xticks(range(3))
        ax.set_xticklabels(ticks)
        for i, lab in enumerate(ax.get_xticklabels()):
            if i == base_i:
                lab.set_fontweight("bold")
                lab.set_color(INK)
        if note:
            ax.text(1, -0.10, note, transform=ax.get_xaxis_transform(), ha="center", va="top",
                    fontsize=FS["small"], color=GREY)
        ax.axhline(0, color=GREY, lw=0.8, ls=(0, (4, 3)), zorder=1)
        for r, c, lw in E_RULES[::-1]:
            g = np.array([-t.loc[(st, r), "effect"] for st in sts])
            lo = np.array([-t.loc[(st, r), "effect_hi"] for st in sts])
            hi = np.array([-t.loc[(st, r), "effect_lo"] for st in sts])
            ax.fill_between(range(3), lo, hi, color=c, alpha=0.15, lw=0, zorder=2)
            ax.plot(range(3), g, color=c, lw=lw, zorder=3, solid_capstyle="round")
            ax.scatter(range(3), g, s=[30 if i == base_i else 14 for i in range(3)], color=c, zorder=4,
                       edgecolor="white", linewidth=0.6)
        ax.set_title(title, fontsize=FS["title"], fontweight="bold", color=INK, loc="left", pad=4)
    axes[1].text(-0.25, -0.45, "no better than vans only", fontsize=FS["small"], color=GREY, va="top", ha="left")
    last = axes[-1]
    for r, c, _ in E_RULES:
        y_end = -t.loc[(E_PANELS[-1][1][-1], r), "effect"]
        y_lab = E_LABEL_Y[r]
        last.plot([2.07, 2.25], [y_end, y_lab], color=c, lw=0.7, clip_on=False, zorder=3)
        blue = c in (BLUE, BLUE_LIGHT)
        last.text(2.30, y_lab, D_LABEL[r], fontsize=FS["body"], color=INK if blue else GREY, va="center",
                  ha="left", clip_on=False, fontweight="bold" if blue else "normal")
    axes[0].set_ylabel("Fewer riders not reached in 20 min\nvs vans only (pp)", color=INK)
    fig.text(x0, 0.01, "Five vans. One assumption changed at a time; base = M7. Bands: paired 95% interval, "
             "30 evenings.", fontsize=FS["small"], color=GREY, ha="left", va="bottom")
    save(fig, "fig_e_sensitivity")


def main():
    df = pd.read_csv(CSV)
    figure_a(df)
    better, n = figure_b(df)
    figure_c(df)
    fronts = figure_d()
    figure_e()
    print(f"A-E written to {HERE / 'figures'}; B: better on {better} of {n}; D fronts: {fronts}")


if __name__ == "__main__":
    main()
