"""MP-1 Lyft budget/pacing (design doc Phases 2-5: hard cap, pacing, demand flex, month-spread), run against
Phase 1's R0-R3 baseline.

Personal, additive-only work (docs/technical/miles_dispatcher_lyft_budget_design.md). Never writes into
outputs/sim/batch_L5_v1/ and never touches src/sim/batch.py, m5.py or m6.py. Requires the baseline already
run via `python -m sim.batch run && python -m sim.batch summary`.

    cd src && ../.venv/bin/python -m sim.miles_lyft_budget run
    ../.venv/bin/python -m sim.miles_lyft_budget compare

Layout: outputs/sim/miles_lyft_budget_v1/<rNN>/<rule-tag>/ {events.csv, epochs.jsonl, outcomes.csv, metrics.json,
manifest.json}, plus outputs/sim/miles_lyft_budget_v1/{per_night_measures.csv, pair_intervals.csv, dominance.csv,
comparison.md} from `compare`.
"""
import dataclasses
import itertools
import json
import shutil
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import engine as E
from . import inputs
from .batch import BATCH as BASELINE_BATCH, NIGHTS, metrics
from .intervals import DELTA, ROLE, verdict
from .run import OUT, policy_for, rule_tag

OUT_DIR = OUT / "miles_lyft_budget_v1"
BASELINE_RULES = ["R0", "R1(10)", "R1(15)", "R1u(10)", "R2(15)", "R3(2)"]

# Phase 2 (design doc §4): tag -> (base rule whose fires() basis is reused, fixed per-night cap)
BUDGET_RULES = {
    "R1(10)+B3": ("R1(10)", 3),
    "R1(10)+B1": ("R1(10)", 1),
    "R1(10)+B5": ("R1(10)", 5),
    "R2(15)+B5": ("R2(15)", 5),
}

# Phase 3 (design doc §5): tag -> ("paced", fixed hard backstop or None for pure pacing, pace_f_max override or
# None for lyft.py's own default (3.0)). At L5 scale remaining_budget/remaining_expected_demand stays ~5/28=0.18
# all night (demand constant within L5's single T09 hour-bucket), so f=1/ratio~5.6 saturates at whatever f_max
# is set to the whole night regardless — f_max=3.0 made Paced+B5 more conservative than a flat cap at the same
# budget (eff_theta=2700 vs R2(15)'s 900). Retuned f_max=1.5 (eff_theta=1350, half the inflation) for Paced+B5.
PACED_RULES = {
    "Paced": ("paced", None, None),         # pure pacing: lyft_budget=None, f_max irrelevant (ratio=inf saturates f_min)
    "Paced+B5": ("paced", 5, 1.5),          # pacing plus Phase 2's hard backstop at 5/night, retuned f_max
}

# Phase 5 (design doc §7): tag -> (base rule, one monthly total spread over L5's 30 nights by T07 weekday weight).
# r00 aligned with April 1, 2026 (a Wednesday) — the "trap-free" mapping (§7) that reproduces April's real
# 4/4/5/5/4/4/4 weekday day-counts exactly, so T07's own 10,821 denominator applies with no recompute.
APRIL_1_2026_WEEKDAY = 2                                           # Mon=0 .. Sun=6; 2026-04-01 is a Wednesday
T07_RATE = {0: 393, 1: 309, 2: 378, 3: 315, 4: 496, 5: 412, 6: 229}  # Lyft riders/day, t07.md (Mon..Sun)
MONTH_RULES = {"R1(10)+Month90": ("R1(10)", 90)}   # tag -> (base rule, monthly_total)

# Phase 4 (design doc §6): tag -> (base rule, per-request rate). Honesty point (§6): at L5 scale every night
# has exactly 28 requests (generator_v2.py's L5_N, not random), so "that night's actual demand" is the same
# fixed number every night — this is expected to reproduce R1(10)+B3's flat cap exactly, not a bug.
PHASE4_RULES = {"R1(10)+DemandFlex": ("R1(10)", 3 / 28)}

ALL_RULES = BASELINE_RULES + list(BUDGET_RULES) + list(PACED_RULES) + list(MONTH_RULES) + list(PHASE4_RULES)


def night_weekday(night_idx):
    return (APRIL_1_2026_WEEKDAY + night_idx) % 7


def month_budget_for_night(night_idx, monthly_total):
    denom = sum(T07_RATE[(APRIL_1_2026_WEEKDAY + i) % 7] for i in range(len(NIGHTS)))
    return round(monthly_total * T07_RATE[night_weekday(night_idx)] / denom)


def run_dir(night, rule):
    return (BASELINE_BATCH if rule in BASELINE_RULES else OUT_DIR) / night / rule_tag(rule)


def run_one(night, tag, base_rule, budget, pace_f_max=None):
    level = f"L5/{night}"
    final = run_dir(night, tag)
    tmp = final.with_name(final.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    scen = inputs.load(level)
    m = scen.params["travel_multiplier"]
    travel = inputs.Travel(m, m)
    pol = dataclasses.replace(policy_for(scen, base_rule), lyft_budget=budget)
    if pace_f_max is not None:
        pol = dataclasses.replace(pol, pace_f_max=pace_f_max)
    eng = E.Engine(scen, travel, pol)
    t0 = time.perf_counter()
    eng.run()
    wall = time.perf_counter() - t0
    pd.DataFrame(eng.events).to_csv(tmp / "events.csv", index=False)
    with open(tmp / "epochs.jsonl", "w") as f:
        for ep in eng.epochs:
            f.write(json.dumps(ep, default=str) + "\n")
    out = pd.DataFrame(eng.outcomes())
    out.to_csv(tmp / "outcomes.csv", index=False)
    met = metrics(out, pd.DataFrame(eng.events), eng.epochs, travel)
    met["wall_s"] = round(wall, 2)
    (tmp / "metrics.json").write_text(json.dumps(met, indent=1))
    man = {"night": night, "rule": tag, "base_rule": base_rule, "lyft_budget": budget, "level": level,
           "content_hash": scen.content_hash, "status": "ok", "wall_s": round(wall, 2),
           "lyft_remaining_at_end": eng._lyft_remaining}
    (tmp / "manifest.json").write_text(json.dumps(man, indent=1, default=str))
    shutil.rmtree(final, ignore_errors=True)
    tmp.rename(final)
    return met, man


def _run_if_needed(night, tag, base_rule, budget, pace_f_max=None):
    d = run_dir(night, tag)
    if (d / "manifest.json").exists():
        return
    met, man = run_one(night, tag, base_rule, budget, pace_f_max)
    rem = man["lyft_remaining_at_end"]
    if rem is not None and rem < 0:
        raise SystemExit(f"{night} {tag}: _lyft_remaining went negative ({rem})")
    print({"night": night, "rule": tag, "lyft_bookings": met["bookings_standard"] + met["bookings_xl"],
           "lyft_remaining_at_end": rem, "reached_20_share": met["reached_20_share"]}, flush=True)


def cmd_run():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for tag, (base_rule, budget) in BUDGET_RULES.items():                # Phase 2: same cap every night
        for night in NIGHTS:
            _run_if_needed(night, tag, base_rule, budget)
    for tag, (base_rule, budget, f_max) in PACED_RULES.items():          # Phase 3: pacing, optional f_max override
        for night in NIGHTS:
            _run_if_needed(night, tag, base_rule, budget, f_max)
    for tag, (base_rule, monthly_total) in MONTH_RULES.items():         # Phase 5: T07-weighted per-night split
        for i, night in enumerate(NIGHTS):
            _run_if_needed(night, tag, base_rule, month_budget_for_night(i, monthly_total))
    for tag, (base_rule, rate) in PHASE4_RULES.items():                 # Phase 4: rate x that night's actual count
        for night in NIGHTS:
            n = len(inputs.load(f"L5/{night}").requests)
            _run_if_needed(night, tag, base_rule, round(rate * n))
    print("budget runs complete", flush=True)


def per_night_rows():
    rows = []
    for night in NIGHTS:
        for rule in ALL_RULES:
            d = run_dir(night, rule)
            met = json.loads((d / "metrics.json").read_text())
            n = met["n_requests"]
            rows.append({"night": night, "rule": rule, "n_requests": n,
                         "not_reached_15_pp": 100 * (1 - met["reached_15_share"]),
                         "not_reached_20_pp": 100 * (1 - met["reached_20_share"]),
                         "wait_pax_p90_min": met["wait_pax_p90_min"],
                         "lyft_bookings": met["bookings_standard"] + met["bookings_xl"],
                         "lyft_bookings_per100": 100 * (met["bookings_standard"] + met["bookings_xl"]) / n})
    return pd.DataFrame(rows)


def intervals(d, rules, seed=20261110, b=10_000):
    idx = np.random.default_rng(seed).integers(0, len(NIGHTS), size=(b, len(NIGHTS)))
    rows = []
    for meas in DELTA:
        w = d.pivot(index="night", columns="rule", values=meas).reindex(index=NIGHTS, columns=rules)
        for a, bb in itertools.combinations(rules, 2):
            diff = (w[a] - w[bb]).to_numpy()
            boot = np.nanmean(diff[idx], axis=1)
            lo, hi = np.nanpercentile(boot, [2.5, 97.5])
            rows.append({"measure": meas, "role": ROLE[meas], "level": 95.0, "A": a, "B": bb,
                         "nights": int(np.isfinite(diff).sum()), "mean_A_minus_B": float(np.nanmean(diff)),
                         "lo": float(lo), "hi": float(hi), "delta": DELTA[meas],
                         "verdict": verdict(lo, hi, DELTA[meas], a, bb)})
    return pd.DataFrame(rows)


def dominance(iv, rules, primary, delta_b):
    """D-50 amendment 1, generalized to this rule set (same rule as src/sim/intervals.py:90-106)."""
    t = iv.set_index(["measure", "A", "B"])
    delta = {primary: DELTA[primary], "wait_pax_p90_min": DELTA["wait_pax_p90_min"], "lyft_bookings_per100": delta_b}

    def hi(meas, a, b):
        return t.loc[(meas, a, b)].hi if (meas, a, b) in t.index else -t.loc[(meas, b, a)].lo

    rows = []
    for a, b in itertools.permutations(rules, 2):
        u = {m: hi(m, a, b) for m in delta}
        ni = all(u[m] < delta[m] for m in delta)
        better = [m for m in delta if u[m] < 0]
        rows.append({"A": a, "B": b, "primary": primary, "delta_bookings_per100": delta_b,
                     "A_noninf_all_three": ni, "A_better_on": ";".join(better), "A_dominates_B": bool(ni and better)})
    return pd.DataFrame(rows)


def fmt(r):
    return f"{r.mean_A_minus_B:+.1f} [{r.lo:+.1f}, {r.hi:+.1f}]"


def report(d, iv, dom):
    g = d.groupby("rule")
    budget_desc = "; ".join(f"`{tag}` ({base} capped at {budget}/night)" for tag, (base, budget) in BUDGET_RULES.items())
    paced_desc = "; ".join(f"`{tag}` ({'pure pacing, no backstop' if b is None else f'pacing + hard backstop {b}/night'}"
                           f"{f', f_max={fm}' if fm is not None else ''})"
                           for tag, (_, b, fm) in PACED_RULES.items())
    month_desc = "; ".join(f"`{tag}` ({base}, monthly total {total} split by T07 weekday weight, r00=Apr 1 2026)"
                           for tag, (base, total) in MONTH_RULES.items())
    phase4_desc = "; ".join(f"`{tag}` ({base}, cap = round({rate:.4f} x that night's actual request count))"
                            for tag, (base, rate) in PHASE4_RULES.items())
    lines = ["# L5: all MP-1 Lyft budget/pacing strategies vs. the R0-R3 fixed baseline", "",
             "**What this is.** Phase 1's baseline (`sim.batch`, D-57) plus every MP-1 phase built so far "
             "(`docs/technical/miles_dispatcher_lyft_budget_design.md`), run over the same 30 frozen L5 nights "
             "(r00-r29; 28 requests each), compared using the project's D-50 methodology "
             "(`src/sim/intervals.py`'s `verdict`/`dominance`, generalized to this rule set). "
             "`src/sim/batch.py`, `m5.py`, `m6.py` and `outputs/sim/batch_L5_v1/` are untouched.", "",
             f"- **Phase 2 (hard per-night cap, §4):** {budget_desc}",
             f"- **Phase 3 (pacing, flexible theta, §5):** {paced_desc}",
             f"- **Phase 4 (per-night demand flex, §6):** {phase4_desc}",
             f"- **Phase 5 (month-spread, §7):** {month_desc}", "",
             "## Rule means (per night)", "",
             "| Rule | Not reached in 20 min (primary, %) | Not reached in 15 min (sensitivity, %) | "
             "Passenger P90 wait (min) | Lyft bookings |", "|---|---|---|---|---|"]
    for r in ALL_RULES:
        lines.append(f"| {r} | {g.not_reached_20_pp.mean()[r]:.1f} | {g.not_reached_15_pp.mean()[r]:.1f} | "
                     f"{g.wait_pax_p90_min.mean()[r]:.1f} | {g.lyft_bookings.mean()[r]:.1f} |")
    t = iv[iv.level == 95.0]
    for budget_rule in [r for r in ALL_RULES if r not in BASELINE_RULES]:
        lines += ["", f"## {budget_rule} against each fixed rule", "",
                  "Read: a negative difference means the budgeted rule does better on that measure.", "",
                  "| vs. | Primary: not reached in 20 min, pp | Verdict | P90 wait, min | Verdict | "
                  "Lyft bookings | Verdict |", "|---|---|---|---|---|---|---|"]
        for r in BASELINE_RULES:
            cells = []
            for meas in ("not_reached_20_pp", "wait_pax_p90_min", "lyft_bookings"):
                row = t[(t.measure == meas) & (t.A == budget_rule) & (t.B == r)]
                if len(row) == 0:
                    row = t[(t.measure == meas) & (t.A == r) & (t.B == budget_rule)].iloc[0]
                    x = row.copy()
                    x.mean_A_minus_B, x.lo, x.hi = -row.mean_A_minus_B, -row.hi, -row.lo
                else:
                    x = row.iloc[0]
                v = verdict(x.lo, x.hi, DELTA[meas], budget_rule, r)
                cells += [fmt(x), v]
            lines.append(f"| {r} | " + " | ".join(cells) + " |")
    lines += ["", "## Dominance (D-50 amendment 1, 95% intervals)", "",
              "A dominates B if A is non-inferior on all three measures (primary share, passenger P90 wait, "
              "Lyft bookings per 100 requests) and better on at least one.", "",
              "| Primary | Bookings margin (per 100 requests) | A dominates B |", "|---|---|---|"]
    for dd in dom:
        pairs = dd[dd.A_dominates_B]
        txt = ", ".join(f"{a} over {b}" for a, b in zip(pairs.A, pairs.B)) or "none"
        lines.append(f"| {dd.primary.iloc[0]} | {dd.delta_bookings_per100.iloc[0]:g} | {txt} |")
    lines += ["", "Full tables: `pair_intervals.csv`, `dominance.csv`. Limits carried over from L5 itself "
              "(`src/sim/intervals.py`): two vans, 28 requests a night, placeholder patience, provisional "
              "presence — pipeline-scale, not evidence about the real service."]
    (OUT_DIR / "comparison.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def cmd_compare():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    d = per_night_rows()
    d.to_csv(OUT_DIR / "per_night_measures.csv", index=False)
    iv = intervals(d, ALL_RULES)
    iv.to_csv(OUT_DIR / "pair_intervals.csv", index=False)
    dom = [dominance(iv, ALL_RULES, p, db) for p in ("not_reached_20_pp", "not_reached_15_pp") for db in (1.0, 2.0)]
    pd.concat(dom).to_csv(OUT_DIR / "dominance.csv", index=False)
    report(d, iv, dom)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "compare"])
    a = ap.parse_args()
    (cmd_run if a.cmd == "run" else cmd_compare)()


if __name__ == "__main__":
    main()
