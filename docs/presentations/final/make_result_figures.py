"""Result figures for the 26 Nov preview and the 1 Dec final (Visio-style: flat shapes, swimlanes, callouts).

Figures (wording approved by the user, 19 Nov 2026; Figure B's count corrected from the data):
  A  fig_a_gap_by_condition  - MILP (C) minus greedy (G), share not reached within 20 min, by condition (M5b)
  B  fig_b_every_night       - one dot per primary night (base, 5 vans), C vs G
  C  fig_c_speed_vs_riders   - speed vs riders at high load (M5b, M5c, M5d)
  D  fig_d_lyft_rules        - Lyft-rule trade-off, 5 and 6 vans (M7; layout approved 25 Nov)
  E  fig_e_sensitivity       - gain of each Lyft rule as patience, Lyft delay and acceptance move (M8; approved 26 Nov)
  F  fig_f_greedy_vs_optimizer - optimizer vs greedy, each with no Lyft and the two predicted-wait rules (M9 part G; drawn 28 Nov)
  G  fig_g_all_at_once       - rule gains at base, impatient riders only, and all three bad together (M8 + M9 part J; drawn 28 Nov)
  H  fig_h_thresholds        - threshold sweep of the predicted-wait rules (M9 part S; drawn 28 Nov)

Data: outputs/sim/m5/m5b/comparison_preview_per_night.csv (written by `python -m sim.m5 m5b compare --analysis preview`).
Intervals: the preregistered paired bootstrap (sim.m5.paired_bootstrap), checked against m5b_preview_2026-11-16.md.

Run from the repository root:  .venv/bin/python docs/presentations/final/make_result_figures.py
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))
from sim.m5 import paired_bootstrap  # noqa: E402

CSV = ROOT / "outputs/sim/m5/m5b/comparison_preview_per_night.csv"
OUT = Path(__file__).resolve().parent / "figures"

# Visio-like palette: one brand blue for the MILP, greys for everything else.
BLUE, BLUE_LIGHT, BLUE_PALE = "#002D72", "#4A90C8", "#E8F0F9"
INK, GREY, GREY_LIGHT, GREY_PALE, LINE = "#1F2937", "#6B7280", "#D1D5DB", "#F3F4F6", "#9CA3AF"
MINUS = "−"

plt.rcParams.update({"font.family": "Helvetica", "font.size": 12, "axes.unicode_minus": True,
                     "svg.fonttype": "none"})

ROWS = [  # (cell prefix in the CSV, label on the figure, highlighted, expected mean, lo, hi from the preview note)
    ("2 ", "6 vans, normal night", False, -4.17, -5.68, -2.71),
    ("1 ", "5 vans, normal night", True, -6.35, -8.65, -4.17),
    ("3 ", "5 vans, busy night", False, -12.47, -14.78, -10.10),
]


def box(ax, x, y, w, h, text, fc, ec, tc, size=12, weight="normal", r=0.12, transform=None, ha="center"):
    """A rounded Visio-style shape with centred text."""
    tr = transform or ax.transData
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=1.2,
                                transform=tr, zorder=3, clip_on=False))
    tx = x + w / 2 if ha == "center" else x + 0.04 * w
    ax.text(tx, y + h / 2, text, ha=ha, va="center", color=tc, fontsize=size, fontweight=weight, transform=tr,
            zorder=4)


def fmt(v):
    return f"{MINUS}{abs(round(v)):.0f} points" if v < 0 else f"+{round(v):.0f} points"


def figure_a(df):
    stats = []
    for prefix, label, hi_lite, em, elo, ehi in ROWS:
        c = df[df.cell.str.startswith(prefix)]
        mean, lo, hi, n = paired_bootstrap(c.C_not_reached_20_pp - c.G_not_reached_20_pp)
        assert (round(mean, 2), round(lo, 2), round(hi, 2)) == (em, elo, ehi), (label, mean, lo, hi)
        stats.append((label, hi_lite, -mean, -hi, -lo, n))   # flipped: positive = optimizer reaches more riders

    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.30, 0.22, 0.64, 0.60])
    xmin, xmax = -6, 16
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-0.85, len(stats) - 0.5)
    ax.invert_yaxis()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=GREY, labelsize=12, length=0, pad=8)
    ax.tick_params(axis="x", labelsize=14)
    ax.set_xticks(range(-5, 16, 5))
    ax.set_xticklabels([f"{MINUS}{abs(t)}" if t < 0 else ("0" if t == 0 else f"+{t}") for t in range(-5, 16, 5)])

    # band: no real difference
    ax.axvspan(-2, 2, ymin=0, ymax=1 - 0.4 / (len(ROWS) + 0.35), color=GREY_PALE, zorder=0)
    ax.axvline(0, color=LINE, lw=1.2, zorder=1)
    box(ax, -3.4, -0.80, 6.8, 0.28, "Agreed margin (±2 points)", "white", GREY_LIGHT, GREY, size=12)

    for i, (label, hi_lite, mean, lo, hi, n) in enumerate(stats):
        # swimlane
        ax.add_patch(FancyBboxPatch((xmin, i - 0.36), xmax - xmin, 0.72, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc=BLUE_PALE if hi_lite else "none", ec=BLUE_LIGHT if hi_lite else GREY_LIGHT,
                                    lw=1.4 if hi_lite else 0.8, zorder=0.5, clip_on=False))
        col = BLUE if hi_lite else BLUE_LIGHT
        ax.plot([lo, hi], [i, i], color=col, lw=3, solid_capstyle="round", zorder=5)
        for e in (lo, hi):
            ax.plot([e, e], [i - 0.09, i + 0.09], color=col, lw=2, zorder=5)
        ax.scatter([mean], [i], s=230, color=col, edgecolor="white", linewidth=2, zorder=6)
        ax.text(mean, i - 0.2, fmt(mean), ha="center", va="bottom", fontsize=14, color=col, fontweight="bold",
                zorder=6)
        # row label shape on the left (figure coords)
        y_fig = 0.22 + 0.60 * (len(stats) - 0.5 - i) / (len(stats) + 0.35)
        box(fig.axes[0], 0.04, y_fig - 0.045, 0.23, 0.09, label, BLUE if hi_lite else "white",
            BLUE if hi_lite else LINE, "white" if hi_lite else INK, size=14, weight="bold" if hi_lite else "normal",
            r=0.015, transform=fig.transFigure)

    # direction arrows under the axis
    for x0, x1, txt, col in ((2.4, 15.5, "optimizer better", BLUE), (-2.4, -5.6, "greedy better", GREY)):
        ax.add_patch(FancyArrowPatch((x0, 3.1), (x1, 3.1), arrowstyle="-|>,head_length=8,head_width=5",
                                     color=col, lw=1.6, clip_on=False, zorder=3))
        ax.text((x0 + x1) / 2, 3.03, txt, ha="center", va="bottom", color=col, fontsize=13,
                fontweight="bold", clip_on=False)
    fig.text(0.62, 0.03, "More requests reached within 20 min with the optimizer than with greedy (percentage points)",
             ha="center", color=INK, fontsize=13)
    fig.text(0.04, 0.89, "The busier each van, the more re-planning pays", ha="left", va="center",
             fontsize=26, fontweight="bold", color=INK)
    return fig


def figure_b(df):
    p = df[df.cell.str.startswith("1 ")]
    g, c = p.G_not_reached_20_pp.to_numpy(), p.C_not_reached_20_pp.to_numpy()
    better, tie, worse = int((c < g).sum()), int((c == g).sum()), int((c > g).sum())
    assert (better, tie, worse) == (27, 1, 2), (better, tie, worse)

    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.30, 0.13, 0.42, 0.74])
    lo, hi = 10, 46
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_aspect("equal")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(LINE)
    ax.tick_params(colors=GREY, labelsize=12, length=0, pad=6)
    ticks = range(10, 46, 10)
    ax.set_xticks(ticks), ax.set_yticks(ticks)
    ax.set_xticklabels([f"{t}%" for t in ticks]), ax.set_yticklabels([f"{t}%" for t in ticks])

    # regions
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (hi, lo)], closed=True, fc=BLUE_PALE, ec="none", zorder=0))
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (lo, hi)], closed=True, fc=GREY_PALE, ec="none", zorder=0))
    ax.plot([lo, hi], [lo, hi], color=LINE, lw=1.5, ls=(0, (6, 4)), zorder=1)

    # dots; nights with identical results are nudged apart along the diagonal so every night is visible
    seen = {}
    for gi, ci in zip(g, c):
        k = seen.get((gi, ci), 0)
        seen[(gi, ci)] = k + 1
        dx = 0.55 * k
        col = BLUE if ci < gi else (GREY if ci > gi else LINE)
        ax.scatter([gi + dx], [ci + dx], s=120, color=col, edgecolor="white", linewidth=1.5, zorder=4)

    # region labels sit inside their regions; the diagonal gets a callout with a connector
    fig_pt = lambda x, y: fig.transFigure.inverted().transform(ax.transData.transform((x, y)))  # noqa: E731
    box(ax, 34.5, 11.5, 10, 3, "MILP better", BLUE, BLUE, "white", size=14, weight="bold", r=0.6)
    box(ax, 11.5, 41.5, 10, 3, "Greedy better", "white", GREY, GREY, size=14, weight="bold", r=0.6)
    box(ax, 0.76, 0.76, 0.15, 0.07, "Same result", "white", LINE, GREY, size=13, r=0.012, transform=fig.transFigure)
    for (bx, by), (px, py), col in (((0.76, 0.795), (44, 44), LINE),):
        fx, fy = fig_pt(px, py)
        fig.add_artist(matplotlib.lines.Line2D([bx, fx], [by, fy], color=col, lw=1.2, transform=fig.transFigure,
                                               zorder=2))
    ax.set_xlabel("Greedy: % not reached within 20 min", fontsize=13, color=INK, labelpad=10)
    ax.set_ylabel("MILP: % not reached within 20 min", fontsize=13, color=INK, labelpad=16)
    fig.text(0.04, 0.94, f"MILP did better on {better} of {len(g)} nights", ha="left", va="center", fontsize=26,
             fontweight="bold", color=INK)
    return fig


M5 = ROOT / "outputs/sim/m5"


def _median_min(folder, cell):
    import json
    w = [json.loads(f.read_text())["wall_s"] for f in (M5 / folder / cell).glob("r*/rep1/manifest.json")]
    assert len(w) == 30, (folder, cell, len(w))
    return float(pd.Series(w).median()) / 60


def figure_c(df):
    """Speed vs riders at high load. Each shortcut's gap is measured against C on its own nights (frozen analyses):
    fixed drop order (C-F) on M5c r00-r29 less r26; full-van switch (C-S6) on M5d r30-r59; greedy from M5b (r00-r25)."""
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
    pts = [("Optimizer (exact)", t["MILP (exact)"], (0.0, 0.0, 0.0)),
           *[(k, t[k], (-gaps[k][0], -gaps[k][2], -gaps[k][1])) for k in gaps]]   # flipped: positive = more reached

    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.10, 0.15, 0.84, 0.66])
    ax.set_xscale("log")
    ax.set_xlim(0.002, 2000)
    ax.set_ylim(-16, 2.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(LINE)
    ax.tick_params(colors=GREY, labelsize=14, length=0, pad=6)
    xt = [0.01, 0.1, 1, 10, 60]
    ax.set_xticks(xt)
    ax.set_xticklabels(["0.6 s", "6 s", "1 min", "10 min", "1 h"])
    ax.minorticks_off()
    ax.set_yticks(range(-15, 1, 5))
    ax.set_yticklabels([f"{MINUS}{abs(v)}" for v in range(-15, 0, 5)] + ["0"])
    ax.axhspan(-2, 2, color=GREY_PALE, zorder=0)
    ax.axhline(0, color=LINE, lw=1.0, zorder=1)
    ax.axvline(15, color=GREY, lw=1.5, ls=(0, (6, 4)), zorder=1)
    ax.text(15 * 1.08, 1.6, "speed pass mark: 15 min", color=GREY, fontsize=14, va="center")
    ax.text(0.0024, -1.55, "within ±2 points", color=GREY, fontsize=12, va="center")
    # label boxes at fixed places (axes fraction), each joined to its point by a thin connector
    place = {"Optimizer (exact)": (0.89, 0.62), "Fixed drop order": (0.50, 0.55),
             "Fixed with 6+ parties": (0.86, 0.30), "Greedy": (0.24, 0.16)}
    for name, x, (m, lo, h) in pts:
        main = name == "Optimizer (exact)"
        col = BLUE if main else (GREY if name == "Greedy" else BLUE_LIGHT)
        if h != lo:
            ax.plot([x, x], [lo, h], color=col, lw=3, solid_capstyle="round", zorder=4)
        ax.scatter([x], [m], s=260, color=col, edgecolor="white", linewidth=2, zorder=5)
        fx, fy = ax.transAxes.inverted().transform(ax.transData.transform((x, m)))
        cx, cy = place[name]
        w, hgt = 0.22, 0.13
        ax.plot([cx, fx], [cy, fy], color=col, lw=1.1, transform=ax.transAxes, zorder=2, clip_on=False)
        lab = (f"{name}\n{x:.0f} min per hour" if main else
               f"{name}\n< 1 s · {MINUS}{abs(m):.1f} points" if name == "Greedy" else
               f"{name}\n{x:.1f} min · {MINUS if m < 0 else '+'}{abs(m):.1f} points")
        box(ax, cx - w / 2, cy - hgt / 2, w, hgt, lab, BLUE if main else "white", col, "white" if main else INK,
            size=15, weight="bold" if main else "normal", r=0.012, transform=ax.transAxes)
    ax.set_xlabel("Computing time to simulate one busy hour (median over nights, log scale)", fontsize=14, color=INK,
                  labelpad=10)
    ax.set_ylabel("Requests reached within 20 min\nvs the optimizer (percentage points)", fontsize=14, color=INK,
                  labelpad=12)
    ax.text(1500, 2.1, "higher is better", color=GREY, fontsize=12, fontweight="bold", va="center", ha="right")
    fig.text(0.04, 0.91, "On busy nights, no shortcut was both fast enough and as good", ha="left",
             va="center", fontsize=24, fontweight="bold", color=INK)
    return fig


M7_CSV = ROOT / "outputs/sim/m7/per_night.csv"
D_LABEL = {"R0": "Never", "R1(10)": "After 10 min", "R1(15)": "After 15 min", "R2(15)": "Predicted wait > 15 min",
           "R3(2)": "Lyft sooner by 2 min"}
D_EXPECT = {  # rule means over 30 nights (m7_results_2026-11-24.md §2 and §4): (not reached ≤20 min %, bookings /100)
    5: {"R0": (23.8, 0.0), "R1(10)": (22.4, 7.6), "R1(15)": (22.4, 1.9), "R1u(10)": (23.8, 0.0), "R2(15)": (17.5, 8.8),
        "R3(2)": (15.6, 12.1)},
    6: {"R0": (14.2, 0.0), "R1(10)": (14.5, 2.1), "R1(15)": (14.3, 0.3), "R1u(10)": (14.2, 0.0), "R2(15)": (13.3, 2.2),
        "R3(2)": (12.4, 3.4)}}
# label positions (bookings, %) per panel, chosen so labels do not overlap; joined to the point by a connector
D_PLACE = {5: {"R0": (0.6, 25.6), "R1(15)": (2.6, 24.2), "R1(10)": (6.4, 24.6), "R2(15)": (5.2, 15.4),
               "R3(2)": (9.6, 13.4)},
           6: {"R0": (0.6, 11.6), "R1(15)": (1.0, 17.6), "R1(10)": (3.6, 16.4), "R2(15)": (6.2, 13.6),
               "R3(2)": (6.0, 11.4)}}


def figure_d():
    """Lyft-rule trade-off (M7): rule means over 30 full base evenings, 5 and 6 vans. The line joins the rules that reach
    more riders than every rule with fewer bookings (paired 95% interval of the difference below 0, from the frozen
    M7 analysis). Descriptive; the preregistered dominance rule is in the notes."""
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

    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    axes = [fig.add_axes([0.08, 0.15, 0.40, 0.66]), fig.add_axes([0.56, 0.15, 0.40, 0.66])]
    for ax, f in zip(axes, (5, 6)):
        pts = {r: (m.loc[(f, r), "lyft_per_100"], m.loc[(f, r), "not_reached_20_pp"]) for r in D_LABEL}
        front = sorted((r for r in pts if all(better(f, r, b) for b in pts if pts[b][0] < pts[r][0])),
                       key=lambda r: pts[r][0])
        assert front == (["R0", "R1(15)", "R2(15)", "R3(2)"] if f == 5 else ["R0", "R2(15)", "R3(2)"]), (f, front)
        ax.set_xlim(-0.8, 13.5)
        ax.set_ylim(10, 27)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(LINE)
        ax.tick_params(colors=GREY, labelsize=12, length=0, pad=6)
        ax.set_xticks(range(0, 13, 4))
        ax.set_yticks(range(10, 26, 5))
        ax.set_yticklabels([f"{v}%" for v in range(10, 26, 5)])
        ax.plot([pts[r][0] for r in front], [pts[r][1] for r in front], color=BLUE_LIGHT, lw=2, zorder=2)
        for r, (x, y) in pts.items():
            on = r in front
            ax.scatter([x], [y], s=200, color=BLUE if on else "white", edgecolor=BLUE if on else GREY, linewidth=2,
                       zorder=5)
            lx, ly = D_PLACE[f][r]
            ax.plot([x, lx], [y, ly], color=LINE, lw=1.0, zorder=3)
            ax.text(lx, ly, D_LABEL[r], ha="center", va="center", fontsize=13, color=INK if on else GREY, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"))
        ax.set_title(f"{f} vans", fontsize=18, fontweight="bold", color=BLUE if f == 5 else INK, loc="left", pad=12)
        ax.set_xlabel("Lyft bookings per 100 requests", fontsize=13, color=INK, labelpad=10)
    axes[0].set_ylabel("Not reached within 20 min", fontsize=13, color=INK, labelpad=12)
    lower_better(axes[0])
    fig.text(0.08, 0.035, "“After 10 min with no van assigned” made no transfers on these evenings: it sits on “Never”.", fontsize=11,
             color=GREY, ha="left")
    fig.text(0.04, 0.92, "Lyft rules matter with 5 vans, barely with 6", ha="left", va="center", fontsize=26,
             fontweight="bold", color=INK)
    return fig


M8_CSV = ROOT / "outputs/sim/m8/effects.csv"
E_RULES = [  # (rule, colour, line width): predicted-wait rules in blue, waiting-time rules in grey (Figure D's names)
    ("R3(2)", BLUE, 3.0), ("R2(15)", BLUE_LIGHT, 3.0), ("R1(10)", GREY, 2.0), ("R1(15)", LINE, 2.0)]
E_PANELS = [  # (title, settings left to right, tick labels, index of the base tick, note under the ticks)
    ("Rider patience", ["patience_short", "base", "patience_long"], ["12 min", "18 min", "27 min"], 1, "median"),
    ("Lyft arrival delay", ["lyft_fast", "base", "lyft_slow"], ["5 min", "8 min", "12 min"], 1, "median"),
    ("Riders accepting Lyft", ["base", "consent_80", "consent_60"], ["100%", "80%", "60%"], 0, "")]
E_EXPECT = {  # R3(2) effect (pp, 95%) per setting, m8_results_2026-11-26.md §2
    "base": (-8.2, -9.6, -6.8), "patience_short": (-4.6, -5.6, -3.5), "patience_long": (-11.0, -12.4, -9.6),
    "lyft_fast": (-9.4, -10.9, -8.0), "lyft_slow": (-5.8, -7.0, -4.6), "consent_80": (-6.5, -7.9, -5.1),
    "consent_60": (-6.0, -7.2, -4.8)}
E_LABEL_Y = {"R3(2)": 6.6, "R2(15)": 4.0, "R1(10)": 1.5, "R1(15)": -0.5}   # staggered labels right of the last panel


def figure_e():
    """M8 sensitivity: gain of each Lyft rule over vans-only (pp fewer riders not reached within 20 min), five vans,
    one assumption moved at a time, paired 95% interval over 30 evenings from the frozen M8 analysis."""
    t = pd.read_csv(M8_CSV).set_index(["setting", "rule"])
    for st, (e, lo, hi) in E_EXPECT.items():
        x = t.loc[(st, "R3(2)")]
        assert (round(x.effect, 1), round(x.effect_lo, 1), round(x.effect_hi, 1)) == (e, lo, hi), (st, x)
    for st in E_EXPECT:                       # what the figure shows: R2/R3 bands clear of zero everywhere
        assert t.loc[(st, "R2(15)"), "effect_hi"] < 0 and t.loc[(st, "R3(2)"), "effect_hi"] < 0, st

    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    w, gap, x0 = 0.222, 0.03, 0.095
    axes = [fig.add_axes([x0 + i * (w + gap), 0.18, w, 0.62]) for i in range(3)]
    for k, (ax, (title, sts, ticks, base_i, note)) in enumerate(zip(axes, E_PANELS)):
        ax.set_xlim(-0.3, 2.3)
        ax.set_ylim(-2.5, 13)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_color(LINE)
        ax.spines["left"].set_visible(k == 0)
        ax.tick_params(colors=GREY, labelsize=12, length=0, pad=6)
        ax.set_yticks(range(0, 13, 4))
        ax.set_yticklabels([str(v) for v in range(0, 13, 4)] if k == 0 else [])
        ax.set_xticks(range(3))
        ax.set_xticklabels(ticks)
        for i, lab in enumerate(ax.get_xticklabels()):
            if i == base_i:
                lab.set_fontweight("bold"); lab.set_color(INK)
        if note:
            ax.text(1, -0.085, note, transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=10, color=GREY)
        ax.axhline(0, color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=1)
        for r, c, lw in E_RULES[::-1]:
            g = np.array([-t.loc[(st, r), "effect"] for st in sts])
            lo = np.array([-t.loc[(st, r), "effect_hi"] for st in sts])
            hi = np.array([-t.loc[(st, r), "effect_lo"] for st in sts])
            ax.fill_between(range(3), lo, hi, color=c, alpha=0.15, lw=0, zorder=2)
            ax.plot(range(3), g, color=c, lw=lw, zorder=3, solid_capstyle="round")
            ax.scatter(range(3), g, s=[110 if i == base_i else 60 for i in range(3)], color=c, zorder=4,
                       edgecolor="white", linewidth=1.2)
        ax.set_title(title, fontsize=16, fontweight="bold", color=INK, loc="left", pad=10)
    axes[1].text(-0.25, -0.35, "no better than vans only", fontsize=10.5, color=GREY, va="top", ha="left")
    last = axes[-1]
    for r, c, _ in E_RULES:
        y_end = -t.loc[(E_PANELS[-1][1][-1], r), "effect"]
        y_lab = E_LABEL_Y[r]
        last.plot([2.05, 2.22], [y_end, y_lab], color=c, lw=1.0, clip_on=False, zorder=3)
        last.text(2.26, y_lab, D_LABEL[r], fontsize=12.5, color=INK if c in (BLUE, BLUE_LIGHT) else GREY,
                  va="center", ha="left", clip_on=False, fontweight="bold" if c in (BLUE, BLUE_LIGHT) else "normal")
    axes[0].set_ylabel("More riders reached within 20 min\nthan vans only (percentage points)", fontsize=13, color=INK,
                       labelpad=10)
    fig.text(x0, 0.035, "Five vans. One assumption changed at a time; base = M7. Bands: paired 95% interval, 30 evenings.",
             fontsize=11, color=GREY, ha="left")
    fig.text(0.04, 0.92, "One assumption at a time, the predicted-wait rules hold up", ha="left", va="center",
             fontsize=26, fontweight="bold", color=INK)
    return fig


M9_DIR = ROOT / "outputs/sim/m9"


def lower_better(ax):
    """Small cue above a level axis: lower is better (critique round 2, 28 Nov)."""
    ax.text(1.0, 1.03, "lower is better", transform=ax.transAxes, ha="right", va="bottom", fontsize=12,
            color=GREY, fontweight="bold")


def _axes_style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(LINE)
    ax.tick_params(colors=GREY, labelsize=12, length=0, pad=6)


F_EXPECT = {  # 5 vans, 30 evenings (m9_results_2026-11-27.md §2c and §2 means): (alg, rule): (not reached %, bookings/100)
    ("C", "R0"): (23.8, 0.0), ("C", "R2(15)"): (17.5, 8.8), ("C", "R3(2)"): (15.6, 12.1),
    ("G", "R0"): (30.5, 0.0), ("G", "R2(15)"): (19.0, 11.4), ("G", "R3(2)"): (16.8, 14.1),
    ("G", "R1(10)"): (26.7, 10.7)}   # 26.75 rounds to 26.7 here, 26.8 in the note


def figure_f():
    """M9 part G: optimizer C and greedy G, each with no Lyft and with the two predicted-wait rules, 5 vans, rule means
    over 30 evenings. Exploratory."""
    d = pd.read_csv(M9_DIR / "per_night.csv")
    d = d[(d.part == "G") & (d.fleet == 5)]
    m = d.groupby(["alg", "rule"])[["not_reached_20_pp", "lyft_per_100"]].mean()
    assert d.groupby(["alg", "rule"]).size().eq(30).all()
    for k, (y, x) in F_EXPECT.items():
        got = (round(m.loc[k, "not_reached_20_pp"], 1), round(m.loc[k, "lyft_per_100"], 1))
        assert got == (y, x), (k, got)
    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.09, 0.15, 0.62, 0.66])
    _axes_style(ax)
    ax.set_xlim(-0.8, 16)
    ax.set_ylim(12, 33)
    ax.set_xticks(range(0, 17, 4))
    ax.set_yticks(range(15, 31, 5))
    ax.set_yticklabels([f"{v}%" for v in range(15, 31, 5)])
    ax.axhline(F_EXPECT[("C", "R0")][0], color=BLUE, lw=1.2, ls=(0, (4, 3)), zorder=1)
    ax.text(15.8, 24.4, "optimizer, no Lyft", ha="right", va="bottom", fontsize=12, color=BLUE)
    rules = ["R0", "R2(15)", "R3(2)"]
    for alg, c, name in (("G", GREY, "Greedy"), ("C", BLUE, "Optimizer")):
        xs = [m.loc[(alg, r), "lyft_per_100"] for r in rules]
        ys = [m.loc[(alg, r), "not_reached_20_pp"] for r in rules]
        ax.scatter(xs, ys, s=220, color=c, edgecolor="white", linewidth=1.5, zorder=5)
    gx, gy = m.loc[("G", "R1(10)"), "lyft_per_100"], m.loc[("G", "R1(10)"), "not_reached_20_pp"]
    ax.scatter([gx], [gy], s=220, color="white", edgecolor=GREY, linewidth=2, zorder=5)
    lab = {("C", "R0"): (0.7, 22.6, "left"), ("C", "R2(15)"): (8.8, 16.1, "center"),
           ("C", "R3(2)"): (12.1, 14.2, "center"), ("G", "R0"): (0.7, 31.6, "left"),
           ("G", "R2(15)"): (11.4, 20.6, "center"), ("G", "R3(2)"): (14.1, 18.4, "center"),
           ("G", "R1(10)"): (10.7, 28.2, "center")}
    words = {"R0": "no Lyft", "R2(15)": "predicted wait > 15 min", "R3(2)": "Lyft sooner\nby 2 min",
             "R1(10)": "after 10 min"}
    for (alg, r), (lx, ly, ha) in lab.items():
        ax.text(lx, ly, words[r], ha=ha, va="center", fontsize=12.5, color=BLUE if alg == "C" else GREY,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"), zorder=6, linespacing=1.1)
    ax.set_xlabel("Lyft bookings per 100 requests", fontsize=13, color=INK, labelpad=10)
    ax.set_ylabel("Not reached within 20 min", fontsize=13, color=INK, labelpad=12)
    lower_better(ax)
    # legend and reading, right of the plot
    fig.text(0.75, 0.74, "Optimizer", fontsize=16, fontweight="bold", color=BLUE)
    fig.text(0.75, 0.70, "re-plans every van", fontsize=12, color=GREY)
    fig.text(0.75, 0.62, "Greedy", fontsize=16, fontweight="bold", color=GREY)
    fig.text(0.75, 0.58, "adds each rider once, never re-plans", fontsize=12, color=GREY)
    fig.text(0.75, 0.46, "Greedy + predicted wait > 15 min\n(11.4 Lyft bookings per 100)\nreaches more riders than\n"
             "the optimizer with no Lyft.\n\nGreedy + after 10 min spends\nalmost as much (10.7) and\ndoes not.",
             fontsize=13, color=INK, va="top", linespacing=1.35)
    fig.text(0.09, 0.035, "Five vans, 30 evenings; means. Exploratory test (M9), run after the main results. "
             "Not a cost comparison.", fontsize=11, color=GREY, ha="left")
    fig.text(0.04, 0.92, "With the right Lyft rule, greedy overtakes the optimizer alone", ha="left", va="center",
             fontsize=26, fontweight="bold", color=INK)
    return fig


G_RULES = [("R3(2)", "Lyft sooner by 2 min"), ("R2(15)", "Predicted wait > 15 min"), ("R1(10)", "After 10 min"),
           ("R1(15)", "After 15 min")]
G_EXPECT = {"R3(2)": (8.2, 4.6, 1.0), "R2(15)": (6.3, 3.2, 0.8), "R1(10)": (1.4, -0.2, -0.7), "R1(15)": (1.4, -0.1, -0.2)}


def figure_g():
    """M9 part J next to M7 and M8: riders reached beyond vans only (pp, sign flipped so right is better), per rule:
    base guesses (M7, via M8's base row), impatient riders only (M8), all three bad together (M9 J, with 95% interval)."""
    e8 = pd.read_csv(M8_CSV).set_index(["setting", "rule"])
    j = pd.read_csv(M9_DIR / "part_J_main.csv").set_index("rule")
    vals = {r: (-e8.loc[("base", r), "effect"], -e8.loc[("patience_short", r), "effect"], -j.loc[r, "effect"])
            for r, _ in G_RULES}
    for r, exp in G_EXPECT.items():
        assert tuple(round(v, 1) for v in vals[r]) == exp, (r, vals[r])
    assert j.loc["R3(2)", "effect_hi"] < 0 < j.loc["R2(15)", "effect_hi"]
    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.25, 0.17, 0.70, 0.60])
    _axes_style(ax)
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-3, 10)
    ax.set_ylim(-0.6, 3.6)
    ax.set_yticks(range(4))
    ax.set_yticklabels([lab for _, lab in G_RULES][::-1], fontsize=14)
    for i, lab in enumerate(ax.get_yticklabels()):
        lab.set_color(INK if i >= 2 else GREY)
        lab.set_fontweight("bold" if i >= 2 else "normal")
    ax.set_xticks(range(-2, 11, 2))
    ax.axvline(0, color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=1)
    ax.text(0.15, 3.5, "no better than vans only", fontsize=10.5, color=GREY, va="center")
    styles = [("Base assumptions", BLUE_LIGHT, "o", 150), ("Impatient riders only", GREY, "s", 130),
              ("All three worse together", "#B91C1C", "D", 150)]
    for k, (r, _) in enumerate(G_RULES):
        y = 3 - k
        b, s, a = vals[r]
        ax.plot([min(b, s, a), max(b, s, a)], [y, y], color=GREY_LIGHT, lw=2, zorder=2)
        lo, hi = -j.loc[r, "effect_hi"], -j.loc[r, "effect_lo"]
        ax.plot([lo, hi], [y - 0.18, y - 0.18], color="#B91C1C", lw=2, zorder=3, solid_capstyle="butt")
        for (name, c, mk, sz), v, dy in zip(styles, (b, s, a), (0, 0.14, 0)):   # square lifted so it never hides
            ax.scatter([v], [y + dy], s=sz, color=c, marker=mk, edgecolor="white", linewidth=1.2, zorder=5)
    for i, (name, c, mk, sz) in enumerate(styles):
        ax.scatter([0.27 + i * 0.24], [0.84], s=sz, color=c, marker=mk, transform=fig.transFigure, clip_on=False)
        fig.text(0.285 + i * 0.24, 0.84, name, fontsize=13, color=INK, va="center")
    fig.text(0.27 + 2 * 0.24, 0.805, "line under the diamond: 95% interval", fontsize=10.5, color=GREY, va="center")
    ax.set_xlabel("More riders reached within 20 min than vans only (percentage points)", fontsize=13, color=INK,
                  labelpad=10)
    fig.text(0.25, 0.035, "Five vans, 30 evenings. Impatient: median patience 12 min (base 18). All three: also Lyft "
             "arrives in 12 min (base 8) and 60% accept (base 100%).", fontsize=11, color=GREY, ha="left")
    fig.text(0.04, 0.92, "Every rule's gain shrinks toward zero when all three go wrong", ha="left", va="center",
             fontsize=26, fontweight="bold", color=INK)
    return fig


H_EXPECT = {"R0": (23.7, 0.0), "R2(20)": (19.9, 3.8), "R2(15)": (17.6, 8.8), "R2(10)": (14.7, 17.7),
            "R3(5)": (18.2, 6.3), "R3(2)": (15.7, 12.0), "R3(0)": (14.5, 15.8)}


def figure_h():
    """M9 part S: threshold sweep, 5 vans, rule means over the 29 evenings used (r18 out, plan §5). Exploratory."""
    d = pd.read_csv(M9_DIR / "per_night.csv")
    d = d[(d.part == "S") & (d.night != "r18")]
    m = d.groupby("rule")[["not_reached_20_pp", "lyft_per_100"]].mean()
    assert d.groupby("rule").size().eq(29).all() and len(m) == 7
    for r, (y, x) in H_EXPECT.items():
        got = (m.loc[r, "not_reached_20_pp"], m.loc[r, "lyft_per_100"])
        assert abs(got[0] - y) <= 0.051 and abs(got[1] - x) <= 0.051, (r, got)   # notes round half up
    fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
    ax = fig.add_axes([0.09, 0.15, 0.62, 0.66])
    _axes_style(ax)
    ax.set_xlim(-0.8, 19.5)
    ax.set_ylim(12.5, 25.5)
    ax.set_xticks(range(0, 19, 4))
    ax.set_yticks(range(14, 25, 2))
    ax.set_yticklabels([f"{v}%" for v in range(14, 25, 2)])
    fam = [("R3", ["R0", "R3(5)", "R3(2)", "R3(0)"], BLUE, ["", "5 min", "2 min", "0 min"],
            [(0, 0), (0.3, -0.75), (0.3, -0.75), (0.3, -0.75)]),
           ("R2", ["R0", "R2(20)", "R2(15)", "R2(10)"], BLUE_LIGHT, ["", "20 min", "15 min", "10 min"],
            [(0, 0), (-0.7, -0.7), (-0.3, 0.75), (-0.3, 0.75)])]
    for _, rs, c, labs, offs in fam:
        xs = [m.loc[r, "lyft_per_100"] for r in rs]
        ys = [m.loc[r, "not_reached_20_pp"] for r in rs]
        ax.plot(xs, ys, color=c, lw=2.4, zorder=2)
        ax.scatter(xs[1:], ys[1:], s=170, color=c, edgecolor="white", linewidth=1.5, zorder=5)
        for x, y, lab, (dx, dy) in zip(xs[1:], ys[1:], labs[1:], offs[1:]):
            ax.text(x + dx, y + dy, lab, fontsize=12.5, color=INK, ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), zorder=6)
    ax.scatter([0], [m.loc["R0", "not_reached_20_pp"]], s=200, color="white", edgecolor=GREY, linewidth=2, zorder=6)
    ax.text(0.7, 24.4, "vans only", fontsize=12.5, color=GREY, va="center")
    ax.set_xlabel("Lyft bookings per 100 requests", fontsize=13, color=INK, labelpad=10)
    ax.set_ylabel("Not reached within 20 min", fontsize=13, color=INK, labelpad=12)
    lower_better(ax)
    fig.text(0.75, 0.74, "Lyft sooner by ...", fontsize=16, fontweight="bold", color=BLUE)
    fig.text(0.75, 0.70, "van predicted later than Lyft", fontsize=12, color=GREY)
    fig.text(0.75, 0.62, "Predicted wait over ...", fontsize=16, fontweight="bold", color=BLUE_LIGHT)
    fig.text(0.75, 0.58, "predicted pickup this long after request", fontsize=12, color=GREY)
    fig.text(0.75, 0.46, "Each step to a lower\nthreshold reaches more riders\nbut books more Lyfts, and\n"
             "each extra booking buys less.\nNo threshold is best on both.", fontsize=13, color=INK, va="top",
             linespacing=1.35)
    fig.text(0.09, 0.035, "Five vans, 29 evenings (one dropped after a failed check); means. Exploratory test (M9). "
             "Not a cost comparison.", fontsize=11, color=GREY, ha="left")
    fig.text(0.04, 0.92, "Lower thresholds buy riders at a falling rate per booking", ha="left", va="center",
             fontsize=26, fontweight="bold", color=INK)
    return fig


def main():
    df = pd.read_csv(CSV)
    OUT.mkdir(exist_ok=True)
    only = set(sys.argv[1:])
    for name, make in (("fig_a_gap_by_condition", lambda: figure_a(df)), ("fig_b_every_night", lambda: figure_b(df)),
                       ("fig_c_speed_vs_riders", lambda: figure_c(df)), ("fig_d_lyft_rules", figure_d),
                       ("fig_e_sensitivity", figure_e), ("fig_f_greedy_vs_optimizer", figure_f),
                       ("fig_g_all_at_once", figure_g), ("fig_h_thresholds", figure_h)):
        if only and name[4] not in only:
            continue
        fig = make()
        for ext in ("svg", "png"):
            fig.savefig(OUT / f"{name}.{ext}", dpi=200, facecolor="white")
        plt.close(fig)
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
