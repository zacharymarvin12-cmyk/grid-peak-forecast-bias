"""E1 pre-registered decision rule. PURE, no I/O. Inputs (est, lo, hi) on the observed scale
(pp of corrected-forecast daily-peak bias per %/yr of 2-yr rolling P10 growth).
GO   fires if CI_hi < 0            ("growth-linked bias survives recency correction")
KILL fires if CI_lo > KILL_LINE    (KILL_LINE = -0.17 ~ half the accepted beta_IV -0.312)
Both fire (CI inside (-0.17, 0))  -> call GO, qualifier PERSISTS_HALF_REMOVED.
Neither                            -> INCONCLUSIVE.
Guards S1-S4 (Note 1 erratum) are downgrade-only: a GO part needs every guard CI_hi < 0, a KILL part needs every
guard CI_lo > KILL_LINE; a missing/non-finite guard fails. NOT_EVALUABLE: n_ba < MIN_BA, primary missing,
first-stage F < MIN_F, or the within-BA shuffle gate returned GO (or GO with a qualifier)."""
import math
KILL_LINE = -0.17
ACCEPTED_BETA = -0.312
MIN_BA = 30
MIN_F = 10.0
GUARDS = ("S1_pjm_df_lag1h", "S2_caiso_d_plus1h", "S3_caiso_d_minus1h", "S4_drop_pjm_caiso")

def _ok(t):
    return t is not None and len(t) == 3 and all(isinstance(v, (int, float)) and math.isfinite(v) for v in t)

def decide_e1(primary, guards, n_ba, f_min, shuffle_call=None):
    """Return (call, qualifier, reasons)."""
    if shuffle_call is not None and shuffle_call.startswith("GO"):
        return "NOT_EVALUABLE", None, ["within-BA shuffle gate returned GO"]
    if n_ba < MIN_BA or not _ok(primary) or not (isinstance(f_min, (int, float)) and math.isfinite(f_min)) or f_min < MIN_F:
        return "NOT_EVALUABLE", None, ["n_ba<%d, primary missing, or first-stage F<%g" % (MIN_BA, MIN_F)]
    est, lo, hi = primary
    go, kill = hi < 0, lo > KILL_LINE
    if not go and not kill:
        return "INCONCLUSIVE", None, ["primary CI in neither region"]
    go_fail = [k for k in GUARDS if not (_ok(guards.get(k)) and guards[k][2] < 0)]
    kill_fail = [k for k in GUARDS if not (_ok(guards.get(k)) and guards[k][1] > KILL_LINE)]
    go_ok = go and not go_fail
    kill_ok = kill and not kill_fail
    reasons = (["GO guards failed: " + ",".join(go_fail)] if go and go_fail else []) + \
              (["KILL guards failed: " + ",".join(kill_fail)] if kill and kill_fail else [])
    if go_ok and kill_ok: return "GO", "PERSISTS_HALF_REMOVED", reasons or ["GO and KILL both fire; all guards pass"]
    if go_ok: return "GO", None, reasons or ["CI_hi<0; all guards pass"]
    if kill_ok: return "KILL", None, reasons or ["CI_lo>-0.17; all guards pass"]
    return "INCONCLUSIVE", None, reasons

WORDING_E1 = {
    ("GO", None): "After a trailing 60-day self-correction of each BA's published forecast (median hourly relative error over days d-61..d-2), the observed within-BA association between contemporaneous 2-year base-load growth and day-ahead peak bias remains negative (95% CI excludes 0). Growth-linked peak bias is not removed by recency correction. BA-specific association only; no mechanism; no claim about the true slope.",
    ("GO", "PERSISTS_HALF_REMOVED"): "After a trailing 60-day self-correction, the observed within-BA association remains negative (95% CI excludes 0) but is shallower than -0.17 pp per %/yr (95% CI inside (-0.17, 0)), less than about half the accepted uncorrected slope of -0.312. The growth-linked peak bias persists, but recency correction removes roughly half or more of it on the observed scale. Do not quote a share removed or say 'the slope halves' (the difference is not tested).",
    ("KILL", None): "The trailing 60-day self-correction leaves no observed within-BA slope steeper than -0.17 pp per %/yr (95% CI lower end > -0.17), about half the accepted -0.312. On the observed scale, recency correction removes roughly half or more of the growth-linked peak bias; the CI does not exclude 0. No claim about the true slope.",
    ("INCONCLUSIVE", None): "E1 is inconclusive: the corrected-forecast slope's 95% CI neither excludes 0 nor excludes slopes steeper than -0.17 (or a downgrade-only guard failed). No statement on whether recency correction removes the growth-linked bias.",
    ("NOT_EVALUABLE", None): "E1 is not evaluable (sample/first-stage gate or the within-BA shuffle gate returned GO). No E1 statement may be made.",
}
