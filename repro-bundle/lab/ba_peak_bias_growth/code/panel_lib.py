"""Pure estimation helpers for ba_peak_bias_growth (no I/O)."""
import numpy as np

def twoway_demean(a):
    """Two-way (unit, time) within transform of a balanced N x T array."""
    a = np.asarray(a, float)
    return a - a.mean(1, keepdims=True) - a.mean(0, keepdims=True) + a.mean()

def fe_slope(x, y, z=None):
    """Within slope of y on x with unit+time FE (balanced). Optional covariate z (N x T): FWL partial."""
    xw, yw = twoway_demean(x), twoway_demean(y)
    if z is not None:
        zw = twoway_demean(z)
        xw = xw - (xw * zw).sum() / (zw * zw).sum() * zw
        yw = yw - (yw * zw).sum() / (zw * zw).sum() * zw
    return float((xw * yw).sum() / (xw * xw).sum())

def cluster_boot_ci(x, y, z=None, B=5000, seed=20261119, alpha=0.05):
    """Percentile CI from a unit(BA)-cluster bootstrap; FE re-estimated in every draw.
    Draws whose exposure has zero within-variance are skipped and counted."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng = np.random.default_rng(seed); N = x.shape[0]
    est = fe_slope(x, y, z); d = []; skipped = 0
    for _ in range(B):
        i = rng.integers(0, N, N)
        xi = x[i]
        if (twoway_demean(xi) ** 2).sum() == 0: skipped += 1; continue
        d.append(fe_slope(xi, y[i], None if z is None else np.asarray(z, float)[i]))
    lo, hi = np.percentile(d, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(est), float(lo), float(hi), skipped


def year_effects(x, y):
    """Amendment 1 (N1), descriptive: year fixed effects tau_t (relative to the first year) from the
    two-way model y = a_b + tau_t + beta*x, beside beta*(mean x_t - mean x_first). Balanced panel."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    b = fe_slope(x, y)
    r = y - b * x
    tau = r.mean(0) - r.mean()          # year effects net of unit means (balanced)
    tau = tau - tau[0]
    bx = b * (x.mean(0) - x.mean(0)[0])
    return float(b), [float(v) for v in tau], [float(v) for v in bx]


# ---- Amendment 2: errors-in-variables-corrected primary (split-half IV). Pure. ----
def _partial(a, w):
    if w is None: return a
    return a - (a * w).sum() / (w * w).sum() * w

def fe_iv(z, x, y, w=None):
    """Just-identified IV slope of y on x instrumented by z, BA+year FE; optional exogenous covariate w (FWL)."""
    W = None if w is None else twoway_demean(w)
    zw, xw, yw = (_partial(twoway_demean(a), W) for a in (z, x, y))
    return float((zw * yw).sum() / (zw * xw).sum())

def fe_iv_avg(e1, e2, y, w=None):
    """Average of the two split-half IVs: E2 instrumented by E1, and E1 instrumented by E2."""
    return 0.5 * (fe_iv(e1, e2, y, w) + fe_iv(e2, e1, y, w))

def first_stage_F(z, x):
    """Within-FE first stage x on z: (conventional F, BA-cluster-robust F)."""
    zw, xw = twoway_demean(z), twoway_demean(x); N, T = zw.shape
    b = (zw * xw).sum() / (zw * zw).sum(); r = xw - b * zw
    v = (r ** 2).sum() / ((N - 1) * (T - 1) - 1) / (zw * zw).sum()
    vc = ((zw * r).sum(1) ** 2).sum() / (zw * zw).sum() ** 2 * N / (N - 1)
    return float(b * b / v), float(b * b / vc)

def min_cluster_F(e1, e2):
    return min(first_stage_F(e1, e2)[1], first_stage_F(e2, e1)[1])

def cluster_boot(estfn, arrays, B=5000, seed=20261119, alpha=0.05):
    """BA-cluster percentile bootstrap of estfn(*arrays) (each N x T or None). FE re-estimated per draw.
    Non-finite draws or draws with |first-stage denominator| == 0 are skipped and counted."""
    rng = np.random.default_rng(seed); N = arrays[0].shape[0]
    est = float(estfn(*arrays)); d = []; skipped = 0
    with np.errstate(divide='ignore', invalid='ignore'):
        for _ in range(B):
            i = rng.integers(0, N, N)
            v = estfn(*[None if a is None else a[i] for a in arrays])
            if not np.isfinite(v): skipped += 1; continue
            d.append(v)
    lo, hi = np.percentile(d, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return est, float(lo), float(hi), skipped


# ---- Amendment 3 (Critic C1): half-matched cross-fit IV. Pure. ----
def fe_iv_crossfit(e1, e2, y1, y2, w=None):
    """D9: average of [Y^H2 on E^H2 instrumented by E^H1] and [Y^H1 on E^H1 instrumented by E^H2], BA+year FE.
    The instrument never shares half-year D measurements with the outcome half."""
    return 0.5 * (fe_iv(e1, e2, y2, w) + fe_iv(e2, e1, y1, w))
