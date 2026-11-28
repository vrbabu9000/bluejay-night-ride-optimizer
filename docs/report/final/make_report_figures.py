"""Result figures A-H for the final report, redrawn at print size.

Draft 4 (28 Nov 2026): A, C and E follow the presentation's one sign convention (differences drawn as "more requests
reached", positive = better); D, F, H carry a "lower is better" cue on their level axes; F, G and H are new (M9).
The report says "MILP" where the slides say "optimizer".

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
  F  fig_f_greedy_vs_optimizer  MILP and greedy, each with no Lyft and with Lyft rules, 5 vans (M9 part G)
  G  fig_g_all_at_once       rule gains at base, impatient riders only and all three worse together (M8, M9 part J)
  H  fig_h_thresholds        threshold sweep of the predicted-wait rules, 29 evenings (M9 part S)

Data (git-ignored outputs written by the frozen analyses):
  outputs/sim/m5/m5b/comparison_preview_per_night.csv, outputs/sim/m5/m5c/comparison_m5c_per_night.csv,
  outputs/sim/m5/m5d/comparison_m5d_per_night.csv, outputs/sim/m5/{m5b,m5c,m5d}/*/r*/rep1/manifest.json,
  outputs/sim/m7/per_night.csv, outputs/sim/m7/pair_intervals.csv, outputs/sim/m8/effects.csv,
  outputs/sim/m9/per_night.csv, outputs/sim/m9/part_J_main.csv (m9_results_2026-11-27.md)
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


def lower_better(ax):
    """Small cue above a level axis (round-2 critique, 28 Nov): lower is better."""
    ax.text(1.0, 1.02, "lower is better", transform=ax.transAxes, ha="right", va="bottom", fontsize=FS["small"],
            color=GREY, fontweight="bold")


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
        stats.append((label, hi_lite, -mean, -hi, -lo, n))   # flipped: positive = MILP reaches more requests

    fig = plt.figure(figsize=(TEXTW, 2.6))
    ax = fig.add_axes([0.275, 0.33, 0.705, 0.55])
    xmin, xmax = -6, 16
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-0.9, len(stats) - 0.5)
    ax.invert_yaxis()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=GREY, labelsize=FS["small"], length=0, pad=3)
    ax.set_xticks(range(-5, 16, 5))
    ax.set_xticklabels([f"{MINUS}{abs(t)}" if t < 0 else ("0" if t == 0 else f"+{t}") for t in range(-5, 16, 5)])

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

    for x0, x1, txt, col in ((2.4, 15.5, "MILP better", BLUE), (-2.4, -5.6, "greedy better", GREY)):
        ax.add_patch(FancyArrowPatch((x0, 3.42), (x1, 3.42), arrowstyle="-|>,head_length=4,head_width=2.5",
                                     color=col, lw=1.0, clip_on=False, zorder=3))
        ax.text((x0 + x1) / 2, 3.33, txt, ha="center", va="bottom", color=col, fontsize=FS["body"],
                fontweight="bold", clip_on=False)
    fig.text(0.61, 0.015, "More requests reached within 20 min with the MILP than with greedy (percentage points)",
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
    pts = [("MILP (exact)", t["MILP (exact)"], (0.0, 0.0, 0.0)),
           *[(k, t[k], (-gaps[k][0], -gaps[k][2], -gaps[k][1])) for k in gaps]]   # flipped: positive = more reached

    fig = plt.figure(figsize=(TEXTW, 2.7))
    ax = fig.add_axes([0.10, 0.15, 0.87, 0.82])
    ax.set_xscale("log")
    ax.set_xlim(0.002, 2000)
    ax.set_ylim(-16, 2.5)
    _axes_clean(ax)
    xt = [0.01, 0.1, 1, 10, 60]
    ax.set_xticks(xt)
    ax.set_xticklabels(["0.6 s", "6 s", "1 min", "10 min", "1 h"])
    ax.minorticks_off()
    ax.set_yticks(range(-15, 1, 5))
    ax.set_yticklabels([f"{MINUS}{abs(v)}" for v in range(-15, 0, 5)] + ["0"])
    ax.axhspan(-2, 2, color=GREY_PALE, zorder=0, lw=0)
    ax.axhline(0, color=LINE, lw=0.8, zorder=1)
    ax.axvline(15, color=GREY, lw=0.9, ls=(0, (5, 3)), zorder=1)
    ax.text(15 * 1.1, 1.6, "speed pass mark: 15 min", color=GREY, fontsize=FS["body"], va="center")
    ax.text(0.0024, -1.45, "±2 pp margin", color=GREY, fontsize=FS["small"], va="center")
    ax.text(0.0024, 1.2, "higher is better", color=GREY, fontsize=FS["small"], fontweight="bold", ha="left",
            va="center")
    place = {"MILP (exact)": (0.89, 0.60), "Fixed drop order": (0.47, 0.60),
             "Fixed with 6+ parties": (0.86, 0.30), "Greedy": (0.24, 0.20)}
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
               f"{name}\n< 1 s · {MINUS}{abs(m):.1f} pp" if name == "Greedy" else
               f"{name}\n{x:.1f} min · {MINUS if m < 0 else '+'}{abs(m):.1f} pp")
        _box_text(ax, cx, cy, lab, BLUE if main else "white", col, "white" if main else INK,
                  transform=ax.transAxes, weight="bold" if main else "normal", pad=0.5)
    ax.set_xlabel("Computing time to simulate one busy first hour (median over evenings, log scale)", color=INK)
    ax.set_ylabel("Requests reached within 20 min\nvs the MILP (percentage points)", color=INK)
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
    lower_better(axes[0])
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
    axes[0].set_ylabel("More requests reached within\n20 min than vans only (pp)", color=INK)
    fig.text(x0, 0.01, "Five vans. One assumption changed at a time; base = M7. Bands: paired 95% interval, "
             "30 evenings.", fontsize=FS["small"], color=GREY, ha="left", va="bottom")
    save(fig, "fig_e_sensitivity")


# ------------------------------------------------------------------ F, G, H (M9, exploratory; drawn 28 Nov)
M9_DIR = ROOT / "outputs/sim/m9"
F_EXPECT = {  # 5 vans, 30 evenings (m9_results_2026-11-27.md 2c and 2 means): (alg, rule): (not reached %, bookings/100)
    ("C", "R0"): (23.8, 0.0), ("C", "R2(15)"): (17.5, 8.8), ("C", "R3(2)"): (15.6, 12.1),
    ("G", "R0"): (30.5, 0.0), ("G", "R2(15)"): (19.0, 11.4), ("G", "R3(2)"): (16.8, 14.1),
    ("G", "R1(10)"): (26.7, 10.7)}   # 26.75 rounds to 26.7 here, 26.8 in the note


def figure_f():
    d = pd.read_csv(M9_DIR / "per_night.csv")
    d = d[(d.part == "G") & (d.fleet == 5)]
    assert d.groupby(["alg", "rule"]).size().eq(30).all()
    m = d.groupby(["alg", "rule"])[["not_reached_20_pp", "lyft_per_100"]].mean()
    for k, (y, x) in F_EXPECT.items():
        got = (round(m.loc[k, "not_reached_20_pp"], 1), round(m.loc[k, "lyft_per_100"], 1))
        assert got == (y, x), (k, got)
    fig = plt.figure(figsize=(TEXTW, 2.75))
    ax = fig.add_axes([0.085, 0.16, 0.56, 0.76])
    _axes_clean(ax)
    ax.set_xlim(-0.8, 16)
    ax.set_ylim(12, 33)
    ax.set_xticks(range(0, 17, 4))
    ax.set_yticks(range(15, 31, 5))
    ax.set_yticklabels([f"{v}%" for v in range(15, 31, 5)])
    ax.axhline(F_EXPECT[("C", "R0")][0], color=BLUE, lw=0.9, ls=(0, (4, 3)), zorder=1)
    ax.text(15.8, 24.2, "MILP, no Lyft", ha="right", va="bottom", fontsize=FS["small"], color=BLUE)
    for alg, c in (("G", GREY), ("C", BLUE)):
        xs = [m.loc[(alg, r), "lyft_per_100"] for r in ("R0", "R2(15)", "R3(2)")]
        ys = [m.loc[(alg, r), "not_reached_20_pp"] for r in ("R0", "R2(15)", "R3(2)")]
        ax.scatter(xs, ys, s=40, color=c, edgecolor="white", linewidth=0.8, zorder=5)
    ax.scatter([m.loc[("G", "R1(10)"), "lyft_per_100"]], [m.loc[("G", "R1(10)"), "not_reached_20_pp"]], s=40,
               color="white", edgecolor=GREY, linewidth=1.1, zorder=5)
    lab = {("C", "R0"): (0.7, 22.4, "left"), ("C", "R2(15)"): (8.8, 15.9, "center"),
           ("C", "R3(2)"): (12.1, 13.6, "center"), ("G", "R0"): (0.7, 31.6, "left"),
           ("G", "R2(15)"): (11.4, 20.7, "center"), ("G", "R3(2)"): (14.1, 18.6, "center"),
           ("G", "R1(10)"): (10.7, 28.4, "center")}
    words = {"R0": "no Lyft", "R2(15)": "predicted wait > 15 min", "R3(2)": "Lyft sooner by 2 min",
             "R1(10)": "after 10 min"}
    for (alg, r), (lx, ly, ha) in lab.items():
        ax.text(lx, ly, words[r], ha=ha, va="center", fontsize=FS["small"], color=BLUE if alg == "C" else GREY,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), zorder=6)
    ax.set_xlabel("Lyft bookings per 100 requests", color=INK)
    ax.set_ylabel("Not reached within 20 min", color=INK)
    lower_better(ax)
    fig.text(0.68, 0.86, "MILP", fontsize=FS["title"], fontweight="bold", color=BLUE)
    fig.text(0.68, 0.80, "re-plans every van", fontsize=FS["small"], color=GREY)
    fig.text(0.68, 0.70, "Greedy", fontsize=FS["title"], fontweight="bold", color=GREY)
    fig.text(0.68, 0.64, "adds each request once, never re-plans", fontsize=FS["small"], color=GREY)
    fig.text(0.68, 0.53, "Greedy + predicted wait > 15 min\n(11.4 bookings per 100) reaches\nmore requests than the MILP\n"
             "with no Lyft. Greedy + after\n10 min spends almost as much\n(10.7) and does not.",
             fontsize=FS["body"], color=INK, va="top", linespacing=1.3)
    save(fig, "fig_f_greedy_vs_optimizer")


G_RULES = [("R3(2)", "Lyft sooner by 2 min"), ("R2(15)", "Predicted wait > 15 min"), ("R1(10)", "After 10 min"),
           ("R1(15)", "After 15 min")]
G_EXPECT = {"R3(2)": (8.2, 4.6, 1.0), "R2(15)": (6.3, 3.2, 0.8), "R1(10)": (1.4, -0.2, -0.7), "R1(15)": (1.4, -0.1, -0.2)}
G_RED = "#B91C1C"


def figure_g():
    """M7 base (via M8's base row), M8 impatient riders only, M9 part J all three worse; sign flipped (positive =
    more requests reached than vans only)."""
    e8 = pd.read_csv(M8_CSV).set_index(["setting", "rule"])
    j = pd.read_csv(M9_DIR / "part_J_main.csv").set_index("rule")
    vals = {r: (-e8.loc[("base", r), "effect"], -e8.loc[("patience_short", r), "effect"], -j.loc[r, "effect"])
            for r, _ in G_RULES}
    for r, exp in G_EXPECT.items():
        assert tuple(round(v, 1) for v in vals[r]) == exp, (r, vals[r])
    assert j.loc["R3(2)", "effect_hi"] < 0 < j.loc["R2(15)", "effect_hi"]
    assert (round(-j.loc["R3(2)", "effect_hi"], 2), round(-j.loc["R3(2)", "effect_lo"], 1)) == (0.06, 2.0)
    fig = plt.figure(figsize=(TEXTW, 2.7))
    ax = fig.add_axes([0.20, 0.17, 0.77, 0.66])
    _axes_clean(ax, left=False)
    ax.set_xlim(-3, 10)
    ax.set_ylim(-0.6, 3.6)
    ax.set_yticks(range(4))
    ax.set_yticklabels([lab for _, lab in G_RULES][::-1], fontsize=FS["body"])
    for i, lab in enumerate(ax.get_yticklabels()):
        lab.set_color(INK if i >= 2 else GREY)
        lab.set_fontweight("bold" if i >= 2 else "normal")
    ax.set_xticks(range(-2, 11, 2))
    ax.set_xticklabels([f"{MINUS}{abs(v)}" if v < 0 else str(v) for v in range(-2, 11, 2)])
    ax.axvline(0, color=GREY, lw=0.8, ls=(0, (4, 3)), zorder=1)
    ax.text(0.12, 3.5, "no better than vans only", fontsize=FS["small"], color=GREY, va="center")
    styles = [("Base assumptions", BLUE_LIGHT, "o", 30), ("Impatient riders only", GREY, "s", 26),
              ("All three worse together", G_RED, "D", 30)]
    for k, (r, _) in enumerate(G_RULES):
        y = 3 - k
        b, s_, a = vals[r]
        ax.plot([min(b, s_, a), max(b, s_, a)], [y, y], color=GREY_LIGHT, lw=1.2, zorder=2)
        lo, hi = -j.loc[r, "effect_hi"], -j.loc[r, "effect_lo"]
        ax.plot([lo, hi], [y - 0.2, y - 0.2], color=G_RED, lw=1.3, zorder=3, solid_capstyle="butt")
        for (name, c, mk, sz), v, dy in zip(styles, (b, s_, a), (0, 0.17, 0)):   # square lifted so it never hides
            ax.scatter([v], [y + dy], s=sz, color=c, marker=mk, edgecolor="white", linewidth=0.6, zorder=5)
    for i, (name, c, mk, sz) in enumerate(styles):
        x = 0.21 + i * 0.25
        ax.scatter([x], [0.93], s=sz, color=c, marker=mk, transform=fig.transFigure, clip_on=False)
        fig.text(x + 0.012, 0.93, name, fontsize=FS["body"], color=INK, va="center")
    fig.text(0.21 + 2 * 0.25 + 0.012, 0.875, "line under the diamond: 95% interval", fontsize=FS["small"], color=GREY,
             va="center")
    ax.set_xlabel("More requests reached within 20 min than vans only (percentage points)", color=INK)
    save(fig, "fig_g_all_at_once")


H_EXPECT = {"R0": (23.7, 0.0), "R2(20)": (19.9, 3.8), "R2(15)": (17.6, 8.8), "R2(10)": (14.7, 17.7),
            "R3(5)": (18.2, 6.3), "R3(2)": (15.7, 12.0), "R3(0)": (14.5, 15.8)}


def figure_h():
    """M9 part S: threshold sweep, C, 5 vans, rule means over the 29 evenings used (r18 out, plan 5). Exploratory."""
    d = pd.read_csv(M9_DIR / "per_night.csv")
    d = d[(d.part == "S") & (d.night != "r18")]
    m = d.groupby("rule")[["not_reached_20_pp", "lyft_per_100"]].mean()
    assert d.groupby("rule").size().eq(29).all() and len(m) == 7
    for r, (y, x) in H_EXPECT.items():
        got = (m.loc[r, "not_reached_20_pp"], m.loc[r, "lyft_per_100"])
        assert abs(got[0] - y) <= 0.051 and abs(got[1] - x) <= 0.051, (r, got)   # notes round half up
    fig = plt.figure(figsize=(TEXTW, 2.75))
    ax = fig.add_axes([0.085, 0.16, 0.56, 0.76])
    _axes_clean(ax)
    ax.set_xlim(-0.8, 19.5)
    ax.set_ylim(12.5, 25.5)
    ax.set_xticks(range(0, 19, 4))
    ax.set_yticks(range(14, 25, 2))
    ax.set_yticklabels([f"{v}%" for v in range(14, 25, 2)])
    fam = [("Lyft sooner by", ["R0", "R3(5)", "R3(2)", "R3(0)"], BLUE, ["", "5 min", "2 min", "0 min"],
            [(0, 0), (0.4, -0.8), (0.4, -0.8), (0.4, -0.8)], (8.0, 14.0)),
           ("Predicted wait over", ["R0", "R2(20)", "R2(15)", "R2(10)"], BLUE_LIGHT, ["", "20 min", "15 min", "10 min"],
            [(0, 0), (-0.9, -0.8), (-0.3, 0.8), (-0.3, 0.8)], (13.4, 18.6))]
    for name, rs, c, labs, offs, (nx, ny) in fam:
        xs = [m.loc[r, "lyft_per_100"] for r in rs]
        ys = [m.loc[r, "not_reached_20_pp"] for r in rs]
        ax.plot(xs, ys, color=c, lw=1.6, zorder=2)
        ax.scatter(xs[1:], ys[1:], s=36, color=c, edgecolor="white", linewidth=0.8, zorder=5)
        for x, y, lab, (dx, dy) in zip(xs[1:], ys[1:], labs[1:], offs[1:]):
            ax.text(x + dx, y + dy, lab, fontsize=FS["small"], color=INK, ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"), zorder=6)
        ax.text(nx, ny, name + " ...", fontsize=FS["body"], color=c, fontweight="bold", ha="center", va="center",
                zorder=6)
    ax.scatter([0], [m.loc["R0", "not_reached_20_pp"]], s=40, color="white", edgecolor=GREY, linewidth=1.1, zorder=6)
    ax.text(0.7, 24.4, "vans only", fontsize=FS["small"], color=GREY, va="center")
    ax.set_xlabel("Lyft bookings per 100 requests", color=INK)
    ax.set_ylabel("Not reached within 20 min", color=INK)
    lower_better(ax)
    fig.text(0.68, 0.86, "Lyft sooner by ...", fontsize=FS["title"], fontweight="bold", color=BLUE)
    fig.text(0.68, 0.80, "van predicted later than Lyft", fontsize=FS["small"], color=GREY)
    fig.text(0.68, 0.70, "Predicted wait over ...", fontsize=FS["title"], fontweight="bold", color=BLUE_LIGHT)
    fig.text(0.68, 0.64, "predicted pickup this long after request", fontsize=FS["small"], color=GREY)
    fig.text(0.68, 0.53, "Each step to a lower threshold\nreaches more requests but books\nmore Lyfts, and each extra\n"
             "booking buys less. No threshold\nis best on both counts.", fontsize=FS["body"], color=INK, va="top",
             linespacing=1.3)
    save(fig, "fig_h_thresholds")


def main():
    df = pd.read_csv(CSV)
    figure_a(df)
    better, n = figure_b(df)
    figure_c(df)
    fronts = figure_d()
    figure_e()
    figure_f()
    figure_g()
    figure_h()
    print(f"A-H written to {HERE / 'figures'}; B: better on {better} of {n}; D fronts: {fronts}")


if __name__ == "__main__":
    main()
