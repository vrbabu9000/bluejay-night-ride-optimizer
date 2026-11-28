"""M9: three follow-up tests of the Lyft-rule findings (plan: docs/technical/research_notes/m9_plan_2026-11.md).

    cd src && ../.venv/bin/python -m sim.m9 run --workers 8
    ../.venv/bin/python -m sim.m9 status
    ../.venv/bin/python -m sim.m9 compare [--explained JSON list of [part, night, rule, fleet]]

Parts (plan §2-§4):
  G  greedy dispatcher with R0, R1(10), R1(15), R2(15), R3(2) at 5 and 6 vans (C counterparts: M7 main runs);
  J  joint_worst: patience x 2/3, Lyft delay x 3/2, p_c = 0.6, C at 5 vans, four transfer rules (R0: M8 patience_short);
  S  threshold sweep R2(10), R2(20), R3(0), R3(5), C at 5 vans (R0, R2(15), R3(2): M7 main runs).
Runs reuse sim.m6.run_one (same checks). Runtime additions only, inside this module: the four sweep thresholds are
registered in lyft.RULES while a part S run executes; for part G the engine is built with C's constructor and G's solver is installed afterwards
(the engine refuses G with R2/R3 because G gives a pending request no tentative ETA; under C an insertion-infeasible
request has none either, plan §2). No fingerprinted file is changed. Layout: outputs/sim/m9/<part>/<cell>/<night>/rep1/.
"""
import argparse
import dataclasses
import hashlib
import json
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from . import engine as E
from . import inputs, lyft, m5, m6, m7, m8
from .run import OUT

M9 = OUT / "m9"
PLAN = inputs.ROOT / "docs" / "technical" / "research_notes" / "m9_plan_2026-11.md"
CODE_FINGERPRINT = m6.CODE_FINGERPRINT
NIGHTS = m7.MAIN30
CUTOFF = "2026-11-29T12:00:00-05:00"
MIN_NIGHTS = 10
MAX_WORKERS = 8

SWEEP_RULES = {"R2(10)": ("predicted", 600), "R2(20)": ("predicted", 1200),
               "R3(0)": ("van_vs_lyft", 0), "R3(5)": ("van_vs_lyft", 300)}


def _register(on):
    """Runtime registration of the sweep thresholds in lyft.RULES (plan §4), only while part S runs."""
    for k, v in SWEEP_RULES.items():
        if on:
            lyft.RULES[k] = v
        else:
            lyft.RULES.pop(k, None)

G_RULES = ["R0", "R1(10)", "R1(15)", "R2(15)", "R3(2)"]
TRANSFER = ["R1(10)", "R1(15)", "R2(15)", "R3(2)"]
JOINT = {"patience_x": 2 / 3, "lyft_delay_x": 3 / 2, "consent_p": 0.6}
PARTS = {"G": {"alg": "G", "fleets": (5, 6), "rules": G_RULES},
         "J": {"alg": "C", "fleets": (5,), "rules": TRANSFER},
         "S": {"alg": "C", "fleets": (5,), "rules": list(SWEEP_RULES)}}


def runs():
    return [(p, r, f, n) for p, s in PARTS.items() for n in NIGHTS for f in s["fleets"] for r in s["rules"]]


def cell(part, rule, fleet):
    return m5._c("base", fleet, PARTS[part]["alg"], rule=rule)


def plan_frozen():
    return PLAN.exists() and "**Status: FROZEN" in PLAN.read_text()


def plan_sha():
    return hashlib.sha256(PLAN.read_bytes()).hexdigest()


def transform(scen, part):
    if part != "J":
        return scen
    hidden = {rid: dataclasses.replace(h, patience_s=max(1, int(round(h.patience_s * JOINT["patience_x"]))),
                                       lyft_delay_s=max(1, int(round(h.lyft_delay_s * JOINT["lyft_delay_x"]))))
              for rid, h in scen.hidden.items()}
    return dataclasses.replace(scen, hidden=hidden)


class _EngineGWithEta(E.Engine):
    """Part G only: build with C's constructor (no G/R2-R3 refusal), then install G's solver (plan §2)."""
    def __init__(self, scen, travel, policy=E.Policy()):
        if policy.algorithm == "G":
            super().__init__(scen, travel, dataclasses.replace(policy, algorithm="C"))
            self.pol = policy
            from .greedy import Greedy
            self._solve = Greedy(travel, policy.dispatcher).solve
        else:
            super().__init__(scen, travel, policy)


_BASE_ENGINE = E.Engine
_BASE_POLICY = getattr(m5.policy, "_m8_base", m5.policy)


def _install(part):
    """Within this worker: the engine wrapper (part G) and consent_p (part J); restored by _install(None)."""
    E.Engine = _EngineGWithEta if part == "G" else _BASE_ENGINE
    _register(part == "S")
    if part == "J":
        def policy(c):
            return dataclasses.replace(_BASE_POLICY(c), consent_p=JOINT["consent_p"])
        policy._m8_base = _BASE_POLICY
        m5.policy = policy
    else:
        m5.policy = _BASE_POLICY


def run_dir(part, rule, fleet, night, root=None):
    return m6.run_dir(cell(part, rule, fleet), night, root=(root or M9) / part)


def run_one(args, root=None, scen_fn=m6.full_night):
    part, rule, fleet, night, fp = args
    _install(part)
    try:
        def load(c, n):
            scen, key = scen_fn(c, n)
            return transform(scen, part), key
        res = m6.run_one((cell(part, rule, fleet), night, fp), scen_fn=load, root=(root or M9) / part)
        f = run_dir(part, rule, fleet, night, root) / "manifest.json"
        if f.exists():
            man = json.loads(f.read_text())
            scen, _ = load(cell(part, rule, fleet), night)
            man.update({"stage": f"m9_{part}", "m9_part": part, "m9_transform": JOINT if part == "J" else {},
                        "m9_engine_wrapper": part == "G", "hidden_sha256_after_transform": m8.hidden_sha(scen),
                        "m9_rule_spec": list(lyft.RULES[rule]) if lyft.RULES[rule] else None,
                        "m9_plan_sha256": plan_sha() if PLAN.exists() else None})
            man.pop("plan_sha256", None)
            f.write_text(json.dumps(man, indent=1, default=str))
    finally:
        _install(None)
    res.update({"part": part, "rule": rule, "fleet": fleet})
    return res


def done(part, rule, fleet, night, fp, root=None):
    f = run_dir(part, rule, fleet, night, root) / "manifest.json"
    if not f.exists():
        return False
    man = json.loads(f.read_text())
    if man["code_fingerprint"] != fp or man.get("m9_plan_sha256") != plan_sha():
        raise SystemExit(f"m9 {part} {rule} {fleet} {night}: existing run has another fingerprint or plan; refusing to mix")
    return True


def cmd_run(workers, root=None):
    if not plan_frozen():
        raise SystemExit(f"m9: the plan must be frozen in {PLAN.name} first")
    fp = m5.code_fingerprint()
    if not fp.startswith(CODE_FINGERPRINT):
        raise SystemExit(f"m9: code fingerprint {fp[:12]} is not {CODE_FINGERPRINT}; refusing to run")
    for n in NIGHTS:
        for f in (5, 6):
            m6.full_night(m7.cell("R0", f), n)
    workers = min(workers, MAX_WORKERS)
    todo = [(p, r, f, n, fp) for p, r, f, n in runs() if not done(p, r, f, n, fp, root)]
    (root or M9).mkdir(parents=True, exist_ok=True)
    print(f"m9: code fingerprint {fp[:12]}; {len(todo)} runs to do; {workers} workers", flush=True)
    log = open((root or M9) / "run_log.jsonl", "a")
    failed = False
    with Pool(workers, maxtasksperchild=1) as pool:
        it, pending = iter(todo), []
        for _ in range(workers):
            a = next(it, None)
            if a:
                pending.append(pool.apply_async(run_one, (a, root)))
        while pending:
            while not any(p.ready() for p in pending):
                time.sleep(2)
            for p in [p for p in pending if p.ready()]:
                pending.remove(p)
                res = p.get()
                res["t"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
                print(res, flush=True)
                log.write(json.dumps(res, default=str) + "\n"); log.flush()
                failed |= res["status"] == "failed"
                if not failed:
                    a = next(it, None)
                    if a:
                        pending.append(pool.apply_async(run_one, (a, root)))
    print("PAUSED after a crash: find the cause before resuming" if failed else "m9 complete", flush=True)


# ---------- analysis (plan §2-§5) ----------
M7_EXPLAINED = {(n, r, 5) for n, r in m8.M7_EXPLAINED}


def _row(d, part, alg, rule, fleet, night, origin):
    man = json.loads((d / "manifest.json").read_text())
    o = pd.read_csv(d / "outcomes.csv")
    t = o[o.transfer_s.notna()]
    return {"part": part, "alg": alg, "rule": rule, "fleet": fleet, "night": night, "origin": origin,
            "status": man["status"], "finished_at": man["finished_at"], "wall_min": man["wall_s"] / 60,
            "failed_checks": "; ".join(k for k, v in man["checks"].items() if not v),
            "cancel_after_transfer_pct": 100 * (t.outcome == "cancel_after_transfer").mean() if len(t) else np.nan,
            **m7.measures(d)}


def sources(root=None, m7_root=None, m8_root=None):
    """(part, alg, rule, fleet, night, dir, origin) for every row the analysis reads."""
    out = []
    for n in NIGHTS:
        for f in (5, 6):
            for r in G_RULES:
                out.append(("G", "G", r, f, n, run_dir("G", r, f, n, root), "m9"))
                out.append(("G", "C", r, f, n, m7.run_dir("main", m7.cell(r, f), n, m7_root), "m7"))
        out.append(("J", "C", "R0", 5, n, m8.run_dir("patience_short", "R0", n, m8_root), "m8"))
        for r in TRANSFER:
            out.append(("J", "C", r, 5, n, run_dir("J", r, 5, n, root), "m9"))
        for r in ["R0", "R2(15)", "R3(2)"]:
            out.append(("S", "C", r, 5, n, m7.run_dir("main", m7.cell(r, 5), n, m7_root), "m7"))
        for r in SWEEP_RULES:
            out.append(("S", "C", r, 5, n, run_dir("S", r, 5, n, root), "m9"))
    return out


def per_night(root=None, m7_root=None, m8_root=None):
    rows = [_row(d, p, a, r, f, n, o) for p, a, r, f, n, d, o in sources(root, m7_root, m8_root)
            if (d / "manifest.json").exists()]
    return pd.DataFrame(rows)


def _m8_explained():
    f = OUT / "m8" / "explained.json"
    return {(n, r) for s, n, r in (json.loads(f.read_text()) if f.exists() else []) if s == "patience_short"}


def used_nights(d, part, cutoff=CUTOFF, explained=()):
    """Longest prefix of nights with every M9 run of the part finished before the cutoff; then the M7 §3c rule."""
    x = d[d.part == part]
    need = {(a, r, f) for p, a, r, f, n, _, _ in sources() if p == part and n == NIGHTS[0]}   # from the plan, not the data
    cut = pd.Timestamp(cutoff)
    prefix = []
    for n in NIGHTS:
        y = x[x.night == n]
        have = {(a.alg, a.rule, a.fleet) for a in y.itertuples()
                if a.origin != "m9" or pd.Timestamp(a.finished_at) <= cut}
        if not need <= have:
            break
        prefix.append(n)
    ok = {tuple(e) for e in explained}
    m8x = _m8_explained()

    def kept(a):
        if a.origin == "m7":
            return (a.night, a.rule, a.fleet) in M7_EXPLAINED
        if a.origin == "m8":
            return (a.night, a.rule) in m8x
        return (part, a.night, a.rule, a.fleet) in ok
    bad = x[(x.status != "ok") & x.night.isin(prefix)]
    unexplained = {a.night for a in bad.itertuples() if not kept(a)}
    return prefix, [n for n in prefix if n not in unexplained], [n for n in prefix if n not in set(bad.night)]


def _w(d, part, alg, fleet, measure, nights):
    x = d[(d.part == part) & (d.alg == alg) & (d.fleet == fleet)]
    return x.pivot(index="night", columns="rule", values=measure).reindex(index=nights)


def _gpb(gain, book, idx):
    ratio = gain[idx].mean(axis=1) / book[idx].mean(axis=1)
    return (gain.mean() / book.mean() if book.mean() else np.nan, *np.percentile(ratio, [2.5, 97.5]))


def effects_g(d, nights, measure="not_reached_20_pp"):
    idx = m7.boot_index(len(nights))
    rows = []
    for f in (5, 6):
        g, c = _w(d, "G", "G", f, measure, nights), _w(d, "G", "C", f, measure, nights)
        bg = _w(d, "G", "G", f, "lyft_per_100", nights)
        for a in TRANSFER:
            e_g = (g[a] - g["R0"]).to_numpy()
            inter = e_g - (c[a] - c["R0"]).to_numpy()
            vs_c0 = (g[a] - c["R0"]).to_numpy()
            gpb = _gpb(-e_g, bg[a].to_numpy(), idx)
            rows.append({"fleet": f, "rule": a, "effect_G": e_g.mean(), "effect_G_lo": m7.ci(e_g, idx)[1],
                         "effect_G_hi": m7.ci(e_g, idx)[2], "bookings_G": bg[a].mean(),
                         "gain_per_booking_G": gpb[0], "gpb_lo": gpb[1], "gpb_hi": gpb[2],
                         "interaction": inter.mean(), "interaction_lo": m7.ci(inter, idx)[1],
                         "interaction_hi": m7.ci(inter, idx)[2],
                         "G_rule_minus_C_R0": vs_c0.mean(), "vs_C0_lo": m7.ci(vs_c0, idx)[1],
                         "vs_C0_hi": m7.ci(vs_c0, idx)[2]})
        r0 = (g["R0"] - c["R0"]).to_numpy()
        rows.append({"fleet": f, "rule": "R0", "G_rule_minus_C_R0": r0.mean(), "vs_C0_lo": m7.ci(r0, idx)[1],
                     "vs_C0_hi": m7.ci(r0, idx)[2], "bookings_G": 0.0})
    t = pd.DataFrame(rows)
    t["matches_C_alone"] = t.vs_C0_hi <= 0
    return t


def effects_j(d, nights, base, measure="not_reached_20_pp"):
    """base: per-night M7 five-van table (rule columns) for the shift from base."""
    idx = m7.boot_index(len(nights))
    w = _w(d, "J", "C", 5, measure, nights)
    b = _w(d, "J", "C", 5, "lyft_per_100", nights)
    rows = []
    for a in TRANSFER:
        e = (w[a] - w["R0"]).to_numpy()
        sh = e - (base[a] - base["R0"]).reindex(nights).to_numpy()
        gpb = _gpb(-e, b[a].to_numpy(), idx)
        rows.append({"rule": a, "effect": e.mean(), "effect_lo": m7.ci(e, idx)[1], "effect_hi": m7.ci(e, idx)[2],
                     "shift": sh.mean(), "shift_lo": m7.ci(sh, idx)[1], "shift_hi": m7.ci(sh, idx)[2],
                     "bookings_per_100": b[a].mean(), "gain_per_booking": gpb[0], "gpb_lo": gpb[1], "gpb_hi": gpb[2]})
    t = pd.DataFrame(rows)
    t["J1_holds"] = t.rule.isin(["R2(15)", "R3(2)"]) & (t.effect_hi < 0)
    return t


SWEEP_ORDER = {"R2": ["R2(10)", "R2(15)", "R2(20)"], "R3": ["R3(0)", "R3(2)", "R3(5)"]}


def effects_s(d, nights, measure="not_reached_20_pp"):
    idx = m7.boot_index(len(nights))
    w = _w(d, "S", "C", 5, measure, nights)
    b = _w(d, "S", "C", 5, "lyft_per_100", nights)
    rows, steps = [], []
    for fam, order in SWEEP_ORDER.items():
        for a in order:
            e = (w[a] - w["R0"]).to_numpy()
            gpb = _gpb(-e, b[a].to_numpy(), idx)
            rows.append({"family": fam, "rule": a, "not_reached": w[a].mean(), "bookings_per_100": b[a].mean(),
                         "effect": e.mean(), "effect_lo": m7.ci(e, idx)[1], "effect_hi": m7.ci(e, idx)[2],
                         "gain_per_booking": gpb[0], "gpb_lo": gpb[1], "gpb_hi": gpb[2]})
        for lo_r, hi_r in zip(order, order[1:]):          # more aggressive (lower threshold) first
            dn = (w[lo_r] - w[hi_r]).to_numpy()
            db = (b[lo_r] - b[hi_r]).to_numpy()
            steps.append({"family": fam, "from": hi_r, "to": lo_r, "d_not_reached": dn.mean(),
                          "dn_lo": m7.ci(dn, idx)[1], "dn_hi": m7.ci(dn, idx)[2], "d_bookings": db.mean(),
                          "db_lo": m7.ci(db, idx)[1], "db_hi": m7.ci(db, idx)[2],
                          "riders_per_extra_booking": -dn.mean() / db.mean() if db.mean() else np.nan})
    return pd.DataFrame(rows), pd.DataFrame(steps)


def _md(df):
    df = df.reset_index(drop=True)
    rows = [list(map(str, df.columns)), ["---"] * len(df.columns)] + \
        [[f"{v:.2f}" if isinstance(v, float) else str(v) for v in r] for r in df.itertuples(index=False)]
    return "\n".join("| " + " | ".join(r) + " |" for r in rows)


def cmd_compare(root=None, explained=(), cutoff=CUTOFF):
    d = per_night(root)
    out = root or M9
    out.mkdir(parents=True, exist_ok=True)
    d.to_csv(out / "per_night.csv", index=False)
    L = ["# M9: three follow-up tests of the Lyft-rule findings", "",
         f"Generated {time.strftime('%Y-%m-%d %H:%M %Z')}. Plan `{PLAN.name}` (sha256 {plan_sha()[:12]}). Cutoff {cutoff}. "
         "Paired percentile bootstrap over nights, 10,000 resamples, seed 20261110. **Exploratory: no test.**", ""]
    m7rows = pd.read_csv(OUT / "m7" / "per_night.csv") if (OUT / "m7" / "per_night.csv").exists() else None
    for part, fn in (("G", effects_g), ("J", effects_j), ("S", effects_s)):
        prefix, nights, strict = used_nights(d, part, cutoff, explained)
        L += [f"## Part {part}", "", f"Nights complete / used / strict: {len(prefix)} / {len(nights)} / {len(strict)}.", ""]
        if len(nights) < MIN_NIGHTS:
            x = d[(d.part == part) & d.night.isin(prefix)]
            L += [f"**Fewer than {MIN_NIGHTS} nights: means only.**", "",
                  _md(x.groupby(["alg", "rule", "fleet"])[["not_reached_20_pp", "lyft_per_100"]].mean().reset_index()), ""]
            continue
        for tag, ns in (("main", nights), ("strict", strict)):
            if tag == "strict" and ns == nights:
                continue
            if part == "J":
                base = m7rows[m7rows.fleet == 5].pivot(index="night", columns="rule", values="not_reached_20_pp")
                res = effects_j(d, ns, base)
            else:
                res = fn(d, ns)
            if part == "S":
                res[0].to_csv(out / f"sweep_{tag}.csv", index=False)
                res[1].to_csv(out / f"sweep_steps_{tag}.csv", index=False)
                L += [f"### {tag} ({len(ns)} nights)", "", _md(res[0]), "", _md(res[1]), ""]
            else:
                res.to_csv(out / f"part_{part}_{tag}.csv", index=False)
                L += [f"### {tag} ({len(ns)} nights)", "", _md(res), ""]
        means = d[(d.part == part) & d.night.isin(nights)].groupby(["alg", "rule", "fleet"])[
            ["not_reached_20_pp", "not_reached_15_pp", "wait_pax_p90_min", "lyft_per_100", "cancel_after_transfer_pct",
             "wall_min"]].mean().round(2).reset_index()
        L += ["### Means over the used nights", "", _md(means), ""]
    (out / "comparison_m9.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


def cmd_status(root=None):
    fp = m5.code_fingerprint()
    for p in PARTS:
        rr = [x for x in runs() if x[0] == p]
        print(f"m9 part {p}: {sum(done(*x, fp, root) for x in rr)} / {len(rr)} runs done")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "status", "compare"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--explained", default=None)
    a = ap.parse_args()
    if a.cmd == "run":
        cmd_run(a.workers)
    elif a.cmd == "status":
        cmd_status()
    else:
        cmd_compare(explained=[tuple(x) for x in json.loads(a.explained or "[]")])
