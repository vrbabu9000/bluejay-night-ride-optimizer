"""M10 runner and analysis: a Lyft cap on full evenings (plan: research_notes/m10_plan_2026-11.md).

    cd src && ../.venv/bin/python -m sim.m10 run --workers 8        # 9 equivalence runs, then 60 capped runs
    ../.venv/bin/python -m sim.m10 equiv                            # compare the 9 runs' events with M7's
    ../.venv/bin/python -m sim.m10 explain                          # diagnose failed checks (M7 §3c)
    ../.venv/bin/python -m sim.m10 compare                          # P1-P3 and D1 (plan §6)
    ../.venv/bin/python -m sim.m10 status

Re-runs Miles's MP-1 headline (equal Lyft cap, R1(10) vs R2(15)) under M7's settings: L6 base_5, nights r00-r29,
the optimizer C as in M7, full evenings. Every run goes through sim.m6.run_one (same full-night checks); the only
change is Policy.lyft_budget, applied by wrapping sim.m5.policy inside the worker process. Layout:
outputs/sim/m10/<stage>/<arm>/<cell>/<night>/rep1/ with arm "nocap" (equivalence) or "cap11" (main).
"""
import argparse
import dataclasses
import hashlib
import json
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from . import inputs, m5, m6, m7
from .m8 import _md
from .batch import metrics
from .run import OUT

M10 = OUT / "m10"
M7_MAIN = OUT / "m7" / "main"
PLAN = inputs.ROOT / "docs" / "technical" / "research_notes" / "m10_plan_2026-11.md"
CODE_FINGERPRINT = "d86a748df9bd"            # M7's code plus Miles's budget commits (plan §4)
CAP = 11
FLEET = 5
NIGHTS = list(m7.MAIN30)                      # r00..r29
CAPPED = ("R1(10)", "R2(15)")
EQUIV_RULES = ("R0", "R1(10)", "R2(15)")
EQUIV_NIGHTS = ("r00", "r01", "r02")
MAX_WORKERS = 8
M7_EXPLAINED = {("r00", 5, "R1(10)"), ("r02", 5, "R0"), ("r04", 5, "R2(15)")}   # m7_run_record, 5-van cells used here
MEASURES = ("not_reached_20_pp", "not_reached_15_pp", "wait_pax_p90_min", "lyft_per_100")


def cell(rule):
    return m5._c("base", FLEET, "C", rule=rule)


def arm(cap):
    return "nocap" if cap is None else f"cap{cap}"


def label(rule, cap):
    return rule if cap is None else f"{rule}+cap{cap}"


def plan_frozen():
    return PLAN.exists() and "**Status: FROZEN" in PLAN.read_text()


def plan_sha():
    return hashlib.sha256(PLAN.read_bytes()).hexdigest()


def runs():
    """Plan §5: equivalence first, then the capped arms night by night."""
    eq = [("equiv", r, None, n) for n in EQUIV_NIGHTS for r in EQUIV_RULES]
    main = [("main", r, CAP, n) for n in NIGHTS for r in CAPPED]
    return eq + main


def stage_root(stage, cap):
    return M10 / stage / arm(cap)


def run_dir(stage, rule, cap, night):
    return m6.run_dir(cell(rule), night, root=stage_root(stage, cap))


def capped_policy(base, cap):
    """sim.m5.policy with the cap set; cap None returns the base policy unchanged."""
    def pol(c):
        p = base(c)
        return p if cap is None else dataclasses.replace(p, lyft_budget=cap)
    return pol


def run_one(args):
    stage, rule, cap, night, fp = args
    orig = m5.policy
    m5.policy = capped_policy(orig, cap)              # this worker process only; restored below
    try:
        res = m6.run_one((cell(rule), night, fp), root=stage_root(stage, cap))
    finally:
        m5.policy = orig
    f = run_dir(stage, rule, cap, night) / "manifest.json"
    if f.exists():
        man = json.loads(f.read_text())
        man.update({"stage": f"m10_{stage}", "lyft_budget": cap, "m10_plan_sha256": plan_sha()})
        man["config"]["lyft_budget"] = cap
        man.pop("plan_sha256", None)                  # that key is the M6 plan's
        f.write_text(json.dumps(man, indent=1, default=str))
    res.update({"stage": stage, "arm": label(rule, cap)})
    return res


def done(stage, rule, cap, night, fp):
    f = run_dir(stage, rule, cap, night) / "manifest.json"
    if not f.exists():
        return False
    man = json.loads(f.read_text())
    if man["code_fingerprint"] != fp or man.get("lyft_budget") != cap:
        raise SystemExit(f"m10 {stage} {label(rule, cap)} {night}: existing run has another fingerprint or cap")
    if man.get("m10_plan_sha256") != plan_sha():
        raise SystemExit(f"m10 {stage} {label(rule, cap)} {night}: run made under a different plan file")
    return True


def cmd_run(workers):
    if not plan_frozen():
        raise SystemExit(f"m10: the plan must be frozen in {PLAN.name} first")
    fp = m5.code_fingerprint()
    if not fp.startswith(CODE_FINGERPRINT):
        raise SystemExit(f"m10: code fingerprint {fp[:12]} is not {CODE_FINGERPRINT}; refusing to run")
    for n in NIGHTS:
        m6.full_night(cell("R0"), n)                  # every night exists and matches its frozen hash
    todo = [(s, r, c, n, fp) for s, r, c, n in runs() if not done(s, r, c, n, fp)]
    M10.mkdir(parents=True, exist_ok=True)
    workers = min(workers, MAX_WORKERS)
    print(f"m10: code fingerprint {fp[:12]}; {len(todo)} runs to do; {workers} workers", flush=True)
    log = open(M10 / "run_log.jsonl", "a")
    failed = False
    with Pool(workers, maxtasksperchild=1) as pool:
        it, pending = iter(todo), []
        for _ in range(workers):
            a = next(it, None)
            if a:
                pending.append(pool.apply_async(run_one, (a,)))
        while pending:
            while not any(p.ready() for p in pending):
                time.sleep(1)
            res = pending.pop(next(i for i, p in enumerate(pending) if p.ready())).get()
            res["t"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
            log.write(json.dumps(res) + "\n"); log.flush()
            print(res, flush=True)
            failed |= res["status"] == "failed"
            if not failed:
                a = next(it, None)
                if a:
                    pending.append(pool.apply_async(run_one, (a,)))
    print("PAUSED after a crash: find the cause before resuming" if failed else "m10 complete", flush=True)


# ---------- equivalence (plan §4) ----------
def equiv():
    rows = []
    for n in EQUIV_NIGHTS:
        for r in EQUIV_RULES:
            new, old = run_dir("equiv", r, None, n) / "manifest.json", M7_MAIN / cell(r).name / n / "rep1" / "manifest.json"
            if not new.exists():
                rows.append({"night": n, "rule": r, "same_events": None}); continue
            a, b = json.loads(new.read_text()), json.loads(old.read_text())
            rows.append({"night": n, "rule": r, "same_events": a["events_sha256"] == b["events_sha256"],
                         "status_new": a["status"], "status_m7": b["status"]})
    d = pd.DataFrame(rows)
    passed = bool(len(d) == 9 and d.same_events.fillna(False).astype(bool).all())
    return d, passed


# ---------- measures ----------
def night_row(d):
    out, ev = pd.read_csv(d / "outcomes.csv"), pd.read_csv(d / "events.csv")
    met = metrics(out, ev, m5._epochs(d), inputs.Travel(1.2, 1.2))
    tr = met["transfers_standard"] + met["transfers_xl"]
    return {**m7.measures(d), "cancel_after_transfer_pct": 100 * met["cancel_after_transfer"] / tr if tr else np.nan}


def per_night():
    rows = []
    for n in NIGHTS:
        for r in CAPPED:
            d = run_dir("main", r, CAP, n)
            if not (d / "manifest.json").exists():
                continue
            man = json.loads((d / "manifest.json").read_text())
            rows.append({"night": n, "rule": label(r, CAP), "status": man["status"], "wall_min": man["wall_s"] / 60,
                         "failed_checks": "; ".join(k for k, v in man["checks"].items() if not v), **night_row(d)})
    return pd.DataFrame(rows)


def baselines():
    b = pd.read_csv(OUT / "m7" / "per_night.csv")
    b = b[(b.fleet == FLEET) & b.rule.isin(EQUIV_RULES) & b.night.isin(NIGHTS)].copy()
    return b[["night", "rule", "status", "failed_checks", *MEASURES, "lyft_bookings"]]


def interval(x, k, delta, a, b):
    mean, lo, hi = m7.ci(x, m7.boot_index(k))
    return {"A": a, "B": b, "nights": k, "mean": mean, "lo": lo, "hi": hi, "delta": delta,
            "verdict": m7.verdict(lo, hi, delta, a, b) if delta is not None else ""}


def compare(d, nights, with_baselines):
    w = {m: d.pivot(index="night", columns="rule", values=m).reindex(index=nights) for m in MEASURES}
    a, b = label("R2(15)", CAP), label("R1(10)", CAP)
    rows = [{"part": "P1" if m == "not_reached_20_pp" else "P2" if m == "lyft_per_100" else "sens",
             "measure": m, **interval((w[m][a] - w[m][b]).to_numpy(), len(nights), m7.DELTA[m], a, b)}
            for m in MEASURES]
    if with_baselines:
        for capped, base in ((a, "R2(15)"), (b, "R1(10)"), (a, "R0"), (b, "R0")):
            for m in ("not_reached_20_pp", "lyft_per_100"):
                rows.append({"part": "D1", "measure": m, **interval((w[m][capped] - w[m][base]).to_numpy(),
                                                                    len(nights), None, capped, base)})
    return pd.DataFrame(rows)


def dominance(iv):
    """D-50 amendment 1 between the two capped arms (plan §6 P3)."""
    t = iv[iv.part != "D1"].set_index("measure")
    out = []
    for delta_b in (1.0, 2.0):
        delta = {"not_reached_20_pp": 2.0, "wait_pax_p90_min": 1.0, "lyft_per_100": delta_b}
        for sign, (x, y) in ((1, (t.A.iloc[0], t.B.iloc[0])), (-1, (t.B.iloc[0], t.A.iloc[0]))):
            u = {m: (t.loc[m].hi if sign == 1 else -t.loc[m].lo) for m in delta}
            ni = all(u[m] < delta[m] for m in delta)
            better = [m for m in delta if u[m] < 0]
            out.append({"delta_b": delta_b, "A": x, "B": y, "A_noninferior_all": ni, "A_better_on": ";".join(better),
                        "A_dominates_B": bool(ni and better)})
    return pd.DataFrame(out)


def explained():
    f = M10 / "explained.json"
    return {tuple(e) for e in json.loads(f.read_text())} if f.exists() else set()


def nights_used(d, base):
    """Plan §5: main drops nights with an unexplained failure (capped arms here, M7 baselines by the M7 record);
    strict drops every night with any failed check."""
    ok = explained()
    bad = d[d.status != "ok"]
    unexpl = {r.night for r in bad.itertuples() if (r.night, r.rule) not in ok}
    bb = base[base.status != "ok"]
    unexpl |= {r.night for r in bb.itertuples() if (r.night, FLEET, r.rule) not in M7_EXPLAINED}
    main = [n for n in NIGHTS if n not in unexpl]
    strict = [n for n in NIGHTS if n not in set(bad.night) | set(bb.night)]
    return main, strict


def cmd_compare():
    d = per_night()
    if len(d) < len(NIGHTS) * len(CAPPED):
        raise SystemExit(f"m10 compare: {len(d)} of {len(NIGHTS) * len(CAPPED)} main runs done; no look before all")
    eqd, passed = equiv()
    base = baselines()
    allr = pd.concat([d, base], ignore_index=True)
    main, strict = nights_used(d, base)
    res = {"equivalence_passed": passed, "nights_main": main, "nights_strict": strict}
    lines = [f"# M10 comparison (plan sha {plan_sha()[:12]}; {time.strftime('%Y-%m-%d %H:%M %Z')})", "",
             f"Equivalence (plan §4): **{'pass' if passed else 'FAIL'}**", "", _md(eqd.set_index("night")), ""]
    for name, nights in (("main", main), ("strict", strict)):
        iv = compare(allr, nights, passed)
        dom = dominance(iv)
        iv.to_csv(M10 / f"intervals_{name}.csv", index=False)
        dom.to_csv(M10 / f"dominance_{name}.csv", index=False)
        lines += [f"## {name} ({len(nights)} nights)", "", _md(iv.round(2).set_index("part")), "",
                  _md(dom.set_index("delta_b")), ""]
    sub = d[d.night.isin(main)]
    means = sub.groupby("rule")[[*MEASURES, "lyft_bookings", "cancel_after_transfer_pct", "wall_min"]].mean().round(2)
    binds = sub.assign(bind=sub.lyft_bookings >= CAP).groupby("rule").bind.mean().round(3)
    lines += ["## Means over the main nights (capped arms)", "", _md(means), "",
              "Share of evenings on which the cap binds (bookings = 11):", "", _md(binds.to_frame()), "",
              "Uncapped M7 means, same nights:", "",
              base[base.night.isin(main)].groupby("rule")[[*MEASURES, "lyft_bookings"]].mean().round(2).pipe(_md), ""]
    d.to_csv(M10 / "per_night.csv", index=False)
    (M10 / "summary.json").write_text(json.dumps(res, indent=1))
    (M10 / "comparison_m10.md").write_text("\n".join(lines))
    print("\n".join(lines))


def cmd_explain():
    from . import m7_explain
    d = per_night()
    rows = []
    for r in d[d.status != "ok"].itertuples():
        rule = r.rule.split("+")[0]
        res = m7_explain.explain(run_dir("main", rule, CAP, r.night))
        rows.append({"night": r.night, "rule": r.rule, "explained": bool(res) and all(x["explained"] for x in res),
                     "detail": res})
    (M10 / "explain_failures.json").write_text(json.dumps(rows, indent=1, default=str))
    (M10 / "explained.json").write_text(json.dumps([[x["night"], x["rule"]] for x in rows if x["explained"]]))
    print(json.dumps(rows, indent=1, default=str))


def cmd_status():
    fp = m5.code_fingerprint()
    n = sum(done(s, r, c, k, fp) for s, r, c, k in runs())
    print(f"m10: {n} of {len(runs())} runs done; fingerprint {fp[:12]}; plan frozen: {plan_frozen()}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "equiv", "explain", "compare", "status"])
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    if a.cmd == "run":
        cmd_run(a.workers)
    elif a.cmd == "equiv":
        d, ok = equiv()
        print(_md(d.set_index("night"))); print("pass" if ok else "FAIL")
    elif a.cmd == "explain":
        cmd_explain()
    elif a.cmd == "compare":
        cmd_compare()
    else:
        cmd_status()


if __name__ == "__main__":
    main()
