"""Pre-registered decision rule for ba_peak_bias_growth. PURE function, no I/O.
Inputs are (est, lo, hi) tuples on the observed scale (pp peak bias per %/yr growth).
GO  : primary hi < 0 AND est <= -DELTA, and every GO-guard passes.
KILL: primary lo > -KILL_GUARD (attenuation guard, = DELTA/2), and every KILL-guard passes.
PIVOT otherwise. NOT_EVALUABLE if n_ba < MIN_BA or the primary is missing/non-finite.
Downgrade-only: guards can turn GO or KILL into PIVOT, never create GO or KILL.
A missing or non-finite guard counts as failed."""
import math
DELTA = 0.25
KILL_GUARD = 0.125
MIN_BA = 30
CI_CHECKS = ("D1_drop_top3_leverage", "D2_drop_2020_2021", "D3_weather_covariate",
             "D5_smoothed_exposure", "D6_drop_boundary_flagged", "D7_add_2026H1")
SIGN_CHECKS = ("D4_trough_mechanism", "D8_lagged_exposure")

def _ok(t):
    return t is not None and len(t) == 3 and all(isinstance(v, (int, float)) and math.isfinite(v) for v in t)

def decide(primary, checks, n_ba):
    """Return (call, reasons). checks: dict name -> (est, lo, hi)."""
    if n_ba < MIN_BA or not _ok(primary):
        return "NOT_EVALUABLE", ["n_ba<%d or primary missing" % MIN_BA]
    est, lo, hi = primary
    if hi < 0 and est <= -DELTA:
        base = "GO"
    elif lo > -KILL_GUARD:
        base = "KILL"
    else:
        return "PIVOT", ["primary in neither GO nor KILL region"]
    fails = []
    for k in CI_CHECKS:
        t = checks.get(k)
        if not _ok(t): fails.append(k + ":missing"); continue
        if base == "GO" and not t[2] < 0: fails.append(k + ":ci_hi>=0")
        if base == "KILL" and not t[1] > -KILL_GUARD: fails.append(k + ":ci_lo<=-%.3f" % KILL_GUARD)
    for k in SIGN_CHECKS:
        t = checks.get(k)
        if not _ok(t): fails.append(k + ":missing"); continue
        if base == "GO" and not t[0] < 0: fails.append(k + ":est>=0")
        if base == "KILL" and k == "D8_lagged_exposure" and not t[1] > -KILL_GUARD:
            fails.append(k + ":ci_lo<=-%.3f" % KILL_GUARD)
    if fails:
        return "PIVOT", ["%s downgraded" % base] + fails
    return base, ["all guards pass"]


# ---- Amendment 1 (N2): shuffled-null gate. Pure. ----
def final_call(official_call, shuffle_call):
    """Official call after the pre-stated shuffled-null gate.
    If the shuffled timing run is missing or returned GO, the official result is NOT_EVALUABLE
    (pipeline artifact). Otherwise the official call stands."""
    if shuffle_call is None or shuffle_call == "GO":
        return "NOT_EVALUABLE"
    return official_call

# ---- Amendment 1 (B1, N1): pre-stated wording. Observed scale only. ----
WORDING = {
    "GO": ("BA-specific growth acceleration is associated with more negative day-ahead peak bias "
           "(observed within-BA slope <= -0.25 pp per %/yr, CI below 0). Year FE absorb the fleet-wide trend: "
           "this does not explain the fleet-wide rise in peak under-forecasting, and does not test the "
           "BA-specific part of the asymmetric-loss alternative."),
    "KILL": ("The data exclude an observed within-BA slope steeper than -0.125 pp peak bias per %/yr of base-load "
             "growth; this makes no claim about the true slope (exposure noise may attenuate it)."),
    "PIVOT": "Neither GO nor KILL region (or a decisive check downgraded the call); no mechanism claim.",
    "NOT_EVALUABLE": "Not evaluable (too few BAs, missing primary, or the shuffled-null run returned GO).",
}


# ---- Amendment 2: rule for the split-half-IV primary. Pure. Lines unchanged (DELTA 0.25, KILL guard 0.125). ----
MIN_F = 10.0
CI_CHECKS_V2 = ("D1_drop_top3_leverage", "D2_drop_2020_2021", "D3_weather_covariate",
                "D5_single_year_iv", "D6_drop_boundary_flagged", "D7a_iv_h2_by_h1", "D7b_iv_h1_by_h2")
SIGN_CHECKS_V2 = ("D4_trough_mechanism", "D8_lagged_exposure")

def decide_v2(primary, checks, n_ba, first_stage_F):
    """As decide(), for the Amendment-2 primary. NOT_EVALUABLE if the min cluster first-stage F < MIN_F.
    GO: hi<0 & est<=-DELTA & guards (CI checks hi<0; sign checks est<0).
    KILL: lo>-KILL_GUARD & guards (CI checks and D8 lo>-KILL_GUARD; D4 not in KILL path).
    Missing/non-finite guard = failed. Guards only downgrade."""
    if not (isinstance(first_stage_F, (int, float)) and math.isfinite(first_stage_F)) or first_stage_F < MIN_F:
        return "NOT_EVALUABLE", ["first-stage F < %.0f or missing" % MIN_F]
    if n_ba < MIN_BA or not _ok(primary):
        return "NOT_EVALUABLE", ["n_ba<%d or primary missing" % MIN_BA]
    est, lo, hi = primary
    if hi < 0 and est <= -DELTA: base = "GO"
    elif lo > -KILL_GUARD: base = "KILL"
    else: return "PIVOT", ["primary in neither GO nor KILL region"]
    fails = []
    for k in CI_CHECKS_V2:
        t = checks.get(k)
        if not _ok(t): fails.append(k + ":missing"); continue
        if base == "GO" and not t[2] < 0: fails.append(k + ":ci_hi>=0")
        if base == "KILL" and not t[1] > -KILL_GUARD: fails.append(k + ":ci_lo<=-%.3f" % KILL_GUARD)
    for k in SIGN_CHECKS_V2:
        t = checks.get(k)
        if not _ok(t): fails.append(k + ":missing"); continue
        if base == "GO" and not t[0] < 0: fails.append(k + ":est>=0")
        if base == "KILL" and k == "D8_lagged_exposure" and not t[1] > -KILL_GUARD:
            fails.append(k + ":ci_lo<=-%.3f" % KILL_GUARD)
    if fails: return "PIVOT", ["%s downgraded" % base] + fails
    return base, ["all guards pass"]

WORDING_V2 = dict(WORDING)
WORDING_V2["GO"] = ("BA-specific growth acceleration is associated with more negative day-ahead peak bias "
    "(split-half-IV within-BA slope <= -0.25 pp per %/yr, CI below 0; corrects exposure noise that is independent "
    "between Jan-Jun and Jul-Dec, not noise common to both halves). Year FE absorb the fleet-wide trend: this does "
    "not explain the fleet-wide rise in peak under-forecasting, and does not test the BA-specific part of the "
    "asymmetric-loss alternative.")
WORDING_V2["KILL"] = ("The data exclude a split-half-IV within-BA slope steeper than -0.125 pp peak bias per %/yr of "
    "2-year base-load growth. This corrects only exposure noise independent between half-years; it makes no claim "
    "about the true slope if noise common to both halves is large.")
WORDING_V2["NOT_EVALUABLE"] = ("Not evaluable (first-stage F < 10, too few BAs, missing primary, or the shuffled-null "
    "run returned GO).")


# ---- Amendment 3 (Critic C1): D9 half-matched cross-fit IV, GO-only sign check. Pure. ----
SIGN_CHECKS_GO_ONLY_V3 = ("D9_crossfit_iv",)

def decide_v3(primary, checks, n_ba, first_stage_F):
    """decide_v2 plus D9: a GO additionally requires D9 est < 0 (missing/non-finite D9 = failed).
    D9 is not in the KILL path and can never create GO or KILL."""
    call, reasons = decide_v2(primary, checks, n_ba, first_stage_F)
    if call != "GO":
        return call, reasons
    t = checks.get("D9_crossfit_iv")
    if not _ok(t):
        return "PIVOT", ["GO downgraded", "D9_crossfit_iv:missing"]
    if not t[0] < 0:
        return "PIVOT", ["GO downgraded", "D9_crossfit_iv:est>=0"]
    return call, reasons
