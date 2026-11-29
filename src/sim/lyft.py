"""Lyft transfer rules (scenario_spec §6), evaluated once per epoch after the van solve.

Since M2 the rules act at every epoch (run.policy_for(..., lyft_window="evening")); the M0 harness, in which they act
only before the vans come on duty in L4 (the hand-checkable window), stays selectable with lyft_window="m0".

Each rule reads only the board: request time, how long the request has been without an assigned van, and the
predicted van pickup (the plan's ETA, or the tentative ETA of a pending request; None = no feasible van = infinite).

EXPERIMENTAL_RULES (Phase 3, docs/technical/miles_dispatcher_lyft_budget_design.md §5) is kept separate from RULES
on purpose: RULES is a shared dict other team tools iterate wholesale (batch.py, m2_report.py, intervals.py,
test_sim_engine.py's parametrize) — adding an experimental kind there would make those crash or silently schedule
runs nobody asked for. fires()/spec_for() read both; nothing else should import EXPERIMENTAL_RULES directly.
"""
import math

TYPICAL_LYFT_DELAY_S = 480        # the rule's assumption (spec §6 R3), not the hidden per-request delay

RULES = {"R0": None, "R1(10)": ("elapsed", 600), "R1(15)": ("elapsed", 900), "R1u(10)": ("unassigned", 600),
         "R2(15)": ("predicted", 900), "R3(2)": ("van_vs_lyft", 120)}

# "paced" base_theta=900 (R2(15)'s scale): §5 picks "predicted"'s comparison (pred - t_request > theta) as the
# firing basis, not "elapsed"'s, to inherit "predicted"'s ETA-awareness rather than D-55's known elapsed-time defect.
EXPERIMENTAL_RULES = {"paced": ("paced", 900)}

# T09 (docs/evidence/insights/t09.md), hour buckets 6pm-2am: cumulative share of a night's rides still to come,
# read starting from that hour. Last bucket is 0.0% by construction (floored from a -0.1% rounding artifact,
# same floor-at-1 rule applied below to the demand count itself, not the share).
T09_CUMULATIVE_REMAINING = (1.000, 0.788, 0.623, 0.465, 0.348, 0.238, 0.134, 0.064, 0.000)


def spec_for(rule):
    if rule in RULES:
        return RULES[rule]
    if rule in EXPERIMENTAL_RULES:
        return EXPERIMENTAL_RULES[rule]
    raise KeyError(rule)          # same clear signal as today's RULES[rule] for a real typo


def expected_demand_remaining(now_s, expected_total):
    """remaining_expected_demand at clock time now_s, floored at 1 (§5's zero-division guards)."""
    if expected_total is None:
        return None
    idx = min(int(now_s // 3600), len(T09_CUMULATIVE_REMAINING) - 1)   # clamp past the table's last boundary
    return max(expected_total * T09_CUMULATIVE_REMAINING[idx], 1)


def pace_theta(base_theta, remaining_budget, remaining_expected_demand, f_min=0.5, f_max=3.0):
    """f(ratio) = clip(1/ratio, f_min, f_max); theta flexes tighter as budget runs out faster than expected."""
    assert 0 < f_min <= 1 <= f_max, (f_min, f_max)
    budget = math.inf if remaining_budget is None else remaining_budget
    demand = max(remaining_expected_demand if remaining_expected_demand is not None else 1, 1)
    ratio = budget / demand
    f = f_max if ratio <= 0 else min(max(1.0 / ratio, f_min), f_max)
    return base_theta * f, ratio, f


def fires(rule, tau, t_request, unassigned_since, predicted_pickup, lag_s,
          remaining_budget=None, remaining_expected_demand=None, f_min=0.5, f_max=3.0):
    spec = spec_for(rule)
    if spec is None:
        return False
    kind, theta = spec
    pred = math.inf if predicted_pickup is None else predicted_pickup
    if kind == "elapsed":
        return tau - t_request >= theta
    if kind == "unassigned":
        return unassigned_since is not None and tau - unassigned_since >= theta
    if kind == "predicted":
        return pred - t_request > theta
    if kind == "van_vs_lyft":
        return pred > tau + lag_s + TYPICAL_LYFT_DELAY_S + theta
    if kind == "paced":
        budget = math.inf if remaining_budget is None else remaining_budget
        if budget <= 0:                     # guarded here, inside fires() itself (§5: Phase 2's gate is too late)
            return False
        eff_theta, _, _ = pace_theta(theta, budget, remaining_expected_demand, f_min, f_max)
        return pred - t_request > eff_theta  # "predicted"'s basis, not "elapsed"'s (§5)
    raise ValueError(kind)
