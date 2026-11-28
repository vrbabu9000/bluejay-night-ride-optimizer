"""Checks on the M9 runner (plan: docs/technical/research_notes/m9_plan_2026-11.md).

1. Grid: 300 G + 120 J + 120 S runs, night by night within each part.
2. Sweep rules: registered with the same kinds as R2(15) / R3(2); they fire exactly at their thresholds.
3. Joint setting: patience and Lyft delay scaled per rider, consent_p 0.6 reaches the policy, all restored afterwards.
4. Engine wrapper (part G): G with R0 and R1(10) gives event-identical runs with and without the wrapper; G with
   R2(15) and R3(2) runs, passes every check and is labelled.
5. Analysis: synthetic self-comparison gives zero interaction; sweep steps have the right sign.
"""
import dataclasses
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from sim import engine as E
from sim import lyft, m5, m6, m7, m9

ROOT = Path(__file__).resolve().parents[1]
HAVE_L6 = (ROOT / "data" / "scenarios" / "v2" / "FROZEN_v2_L6.json").exists()


def test_grid():
    r = m9.runs()
    assert len(r) == 540
    assert sum(x[0] == "G" for x in r) == 300 and sum(x[0] == "J" for x in r) == 120 and sum(x[0] == "S" for x in r) == 120
    assert [x[0] for x in r] == sorted([x[0] for x in r], key=["G", "J", "S"].index)
    assert m9.cell("G", "R2(15)", 6).name == "base6_G_R2-15_t120" and m9.cell("S", "R3(5)", 5).name == "base5_C_R3-5_t120"


def test_sweep_rules():
    assert "R2(10)" not in lyft.RULES                       # not registered at import (keeps other suites' grids)
    m9._install("S")
    try:
        _check_sweep()
    finally:
        m9._install(None)
    assert "R3(5)" not in lyft.RULES


def _check_sweep():
    assert lyft.RULES["R2(10)"] == ("predicted", 600) and lyft.RULES["R3(5)"] == ("van_vs_lyft", 300)
    assert lyft.RULES["R2(15)"] == ("predicted", 900) and lyft.RULES["R3(2)"] == ("van_vs_lyft", 120)
    t_req, tau, lag = 1000, 1300, 120
    assert lyft.fires("R2(10)", tau, t_req, None, t_req + 601, lag) and not lyft.fires("R2(10)", tau, t_req, None, t_req + 600, lag)
    edge = tau + lag + lyft.TYPICAL_LYFT_DELAY_S
    assert lyft.fires("R3(0)", tau, t_req, None, edge + 1, lag) and not lyft.fires("R3(0)", tau, t_req, None, edge, lag)
    assert not lyft.fires("R3(5)", tau, t_req, None, edge + 300, lag) and lyft.fires("R3(5)", tau, t_req, None, math.inf, lag)


@pytest.mark.skipif(not HAVE_L6, reason="L6 not built")
def test_joint_transform_and_policy():
    scen, _ = m6.full_night(m7.cell("R0", 5), "r00")
    t = m9.transform(scen, "J")
    for rid, h in scen.hidden.items():
        g = t.hidden[rid]
        assert g.noshow_u == h.noshow_u and g.consent_u == h.consent_u
        assert g.patience_s == max(1, round(h.patience_s * 2 / 3)) and g.lyft_delay_s == max(1, round(h.lyft_delay_s * 1.5))
    assert m9.transform(scen, "G") is scen and m9.transform(scen, "S") is scen
    c = m9.cell("J", "R3(2)", 5)
    m9._install("J")
    try:
        assert m5.policy(c).consent_p == 0.6 and m6.config(c)["consent_p"] == 0.6 and E.Engine is m9._BASE_ENGINE
    finally:
        m9._install(None)
    assert m5.policy(c).consent_p == 1.0 and E.Engine is m9._BASE_ENGINE


def _cut(c, night):
    scen, key = m6.full_night(c, night)
    reqs = scen.requests[:40]
    return dataclasses.replace(scen, requests=reqs, hidden={r.rid: scen.hidden[r.rid] for r in reqs}), key


@pytest.mark.skipif(not HAVE_L6, reason="L6 not built")
@pytest.mark.parametrize("rule", ["R0", "R1(10)"])
def test_wrapper_leaves_plain_g_unchanged(rule, tmp_path):
    fp = m5.code_fingerprint()
    c = m9.cell("G", rule, 5)
    m6.run_one((c, "r00", fp), scen_fn=_cut, root=tmp_path / "plain")          # the engine as frozen (G allowed with R0/R1)
    m9.run_one(("G", rule, 5, "r00", fp), root=tmp_path / "m9", scen_fn=_cut)    # through the wrapper
    a = (m6.run_dir(c, "r00", root=tmp_path / "plain") / "events.csv").read_text()
    b = (m9.run_dir("G", rule, 5, "r00", tmp_path / "m9") / "events.csv").read_text()
    assert a == b
    assert E.Engine is m9._BASE_ENGINE


@pytest.mark.skipif(not HAVE_L6, reason="L6 not built")
def test_frozen_engine_still_refuses_g_with_r2():
    scen, _ = _cut(m9.cell("G", "R2(15)", 5), "r00")
    travel = __import__("sim.inputs", fromlist=["Travel"]).Travel(1.2, 1.2)
    with pytest.raises(ValueError, match="not meaningful with G"):
        E.Engine(scen, travel, m5.policy(m9.cell("G", "R2(15)", 5)))


@pytest.mark.skipif(not HAVE_L6, reason="L6 not built")
@pytest.mark.parametrize("part,rule", [("G", "R2(15)"), ("G", "R3(2)"), ("J", "R3(2)"), ("S", "R2(10)")])
def test_short_real_run(part, rule, tmp_path):
    fp = m5.code_fingerprint()
    res = m9.run_one((part, rule, 5, "r00", fp), root=tmp_path, scen_fn=_cut)
    assert res["status"] == "ok", res
    man = json.loads((m9.run_dir(part, rule, 5, "r00", tmp_path) / "manifest.json").read_text())
    assert man["stage"] == f"m9_{part}" and man["m9_plan_sha256"] == m9.plan_sha() and all(man["checks"].values())
    assert man["m9_engine_wrapper"] == (part == "G") and man["config"]["algorithm"] == m9.PARTS[part]["alg"]
    assert man["config"]["consent_p"] == (0.6 if part == "J" else 1.0)
    assert E.Engine is m9._BASE_ENGINE and m5.policy(m7.cell("R0", 5)).consent_p == 1.0


def _synthetic(rng):
    rows = []
    for n in m9.NIGHTS:
        b = 24 + rng.normal(0, 3)
        for f in (5, 6):
            for i, r in enumerate(m9.G_RULES):
                for alg in ("G", "C"):
                    rows.append({"part": "G", "alg": alg, "rule": r, "fleet": f, "night": n, "origin": "m9" if alg == "G" else "m7",
                                 "status": "ok", "finished_at": "2026-11-27T00:00:00-0500",
                                 "not_reached_20_pp": b - 2 * i + (5 if alg == "G" else 0), "lyft_per_100": 3.0 * i})
        for j, r in enumerate(["R3(0)", "R3(2)", "R3(5)", "R2(10)", "R2(15)", "R2(20)", "R0"]):
            k = {"R3(0)": 3, "R3(2)": 2, "R3(5)": 1, "R2(10)": 3, "R2(15)": 2, "R2(20)": 1, "R0": 0}[r]
            rows.append({"part": "S", "alg": "C", "rule": r, "fleet": 5, "night": n, "origin": "m9", "status": "ok",
                         "finished_at": "2026-11-27T00:00:00-0500", "not_reached_20_pp": b - 2 * k, "lyft_per_100": 4.0 * k})
    return pd.DataFrame(rows)


def test_analysis_synthetic():
    d = _synthetic(np.random.default_rng(1))
    t = m9.effects_g(d, m9.NIGHTS)
    x = t[t.rule != "R0"]
    assert np.allclose(x.interaction, 0) and np.allclose(t[t.rule == "R0"].G_rule_minus_C_R0, 5)
    assert m9.used_nights(d, "G")[0] == m9.NIGHTS
    rows, steps = m9.effects_s(d, m9.NIGHTS)
    assert np.allclose(steps.d_not_reached, -2) and np.allclose(steps.d_bookings, 4)
    assert np.allclose(steps.riders_per_extra_booking, 0.5)


def test_need_comes_from_the_plan():
    d = _synthetic(np.random.default_rng(2))
    s = d[(d.part == "S") & d.rule.isin(["R0", "R2(15)", "R3(2)"])]          # only the reused M7 rows present
    assert m9.used_nights(s, "S")[0] == []
    assert len({(p, a, r, f) for p, a, r, f, n, _, _ in m9.sources() if n == "r00"}) == 10 + 10 + 5 + 7
