"""M10 tests: the cap wrapper, the run order, a real capped run, and known answers for the analysis."""
import pandas as pd
import pytest

from sim import engine as E
from sim import inputs, m5, m10, run


def test_capped_policy_sets_only_the_budget():
    c = m10.cell("R2(15)")
    base, capped = m5.policy(c), m10.capped_policy(m5.policy, 11)(c)
    assert base.lyft_budget is None and capped.lyft_budget == 11
    assert {k: v for k, v in vars(base).items() if k != "lyft_budget"} == \
           {k: v for k, v in vars(capped).items() if k != "lyft_budget"}
    assert m10.capped_policy(m5.policy, None)(c) == base


def test_run_order_equivalence_first_then_night_by_night():
    r = m10.runs()
    assert len(r) == 9 + 60
    assert all(s == "equiv" and cap is None for s, _, cap, _ in r[:9])
    assert r[9:13] == [("main", "R1(10)", 11, "r00"), ("main", "R2(15)", 11, "r00"),
                       ("main", "R1(10)", 11, "r01"), ("main", "R2(15)", 11, "r01")]


def test_wrapper_restores_policy(monkeypatch):
    seen = {}

    def fake(args, root=None):
        c, night, fp = args
        seen["budget"] = m5.policy(c).lyft_budget
        return {"status": "ok"}

    monkeypatch.setattr(m10.m6, "run_one", fake)
    orig = m5.policy
    m10.run_one(("main", "R2(15)", 11, "r00", "fp"))
    assert seen["budget"] == 11 and m5.policy is orig


def _outcomes(pol):
    scen = inputs.load("L4")
    m = scen.params["travel_multiplier"]
    eng = E.Engine(scen, inputs.Travel(m, m), pol)
    eng.run()
    return pd.DataFrame(eng.outcomes())


@pytest.mark.parametrize("cap", [1, 2])
def test_cap_limits_lyft_handovers(cap):
    scen = inputs.load("L4")
    pol = run.policy_for(scen, "R3(2)", lyft_window="m0")
    free, capped = _outcomes(pol), _outcomes(E.Policy(**{**vars(pol), "lyft_budget": cap}))
    col = next(c for c in free.columns if c in ("xfer_s", "transfer_s", "transferred_s"))
    assert free[col].notna().sum() > cap
    assert capped[col].notna().sum() == cap


def _fake(rows):
    return pd.DataFrame(rows)


def test_compare_known_answer():
    nights = [f"r{i:02d}" for i in range(6)]
    a, b = m10.label("R2(15)", 11), m10.label("R1(10)", 11)
    rows = []
    for i, n in enumerate(nights):
        rows.append({"night": n, "rule": a, "not_reached_20_pp": 20.0, "not_reached_15_pp": 25.0,
                     "wait_pax_p90_min": 15.0, "lyft_per_100": 6.5})
        rows.append({"night": n, "rule": b, "not_reached_20_pp": 25.0 + (i % 2), "not_reached_15_pp": 30.0,
                     "wait_pax_p90_min": 17.0, "lyft_per_100": 6.0})
    iv = m10.compare(_fake(rows), nights, with_baselines=False)
    p1 = iv[iv.part == "P1"].iloc[0]
    assert p1["mean"] == pytest.approx(-5.5) and p1["hi"] < 0 and p1["verdict"] == f"{a} better"
    p2 = iv[iv.part == "P2"].iloc[0]
    assert p2["mean"] == pytest.approx(0.5) and p2["verdict"] == f"{b} better"  # constant +0.5: R1 books fewer, interval has zero width
    dom = m10.dominance(iv)
    assert dom[(dom.A == a)].A_dominates_B.all() and not dom[(dom.A == b)].A_dominates_B.any()
