"""E1 (recency-corrected published forecast): PURE helpers, no I/O. Frozen by depth/E1_PREREG.md.
Hourly arrays are (n_days, 24): row = calendar day (consecutive, no gaps), column = EIA-930 'Hour Number' 1..24.
Hour Number 25 (DST fall-back) is dropped upstream; spring-forward days simply lack Hour Number 24 (NaN)."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

WIN, LAG, MIN_COV, MIN_HOURS = 60, 2, 30, 20     # window d-61..d-2 (60 days); >=30 valid days; >=20 valid hours/day

def plausible(df, d):
    """Same plausibility rule as the frozen primary: d>0, df>0, 0.5*d < df < 2*d (NaN-safe)."""
    with np.errstate(invalid='ignore'):
        return np.isfinite(df) & np.isfinite(d) & (d > 0) & (df > 0) & (df < 2 * d) & (df > 0.5 * d)

def rel_err(df, d):
    """Relative error r = DF/D - 1 = (DF - D)/D (same sign as the bias: + = over-forecast). NaN if implausible."""
    ok = plausible(df, d)
    out = np.full(np.shape(d), np.nan)
    out[ok] = df[ok] / d[ok] - 1.0
    return out

def trailing_offset(r, win=WIN, lag=LAG, min_cov=MIN_COV):
    """m[d,h] = median of r[d-lag-win+1 .. d-lag, h] over finite values (default d-61..d-2), NaN if fewer than
    min_cov finite values or if the window starts before day 0. Never uses day d or d-1 (lag=2)."""
    r = np.asarray(r, float); n = r.shape[0]; m = np.full(r.shape, np.nan)
    if n < win + lag: return m
    W = sliding_window_view(r, win, axis=0)                    # W[s] = rows s..s+win-1, shape (n-win+1, 24, win)
    cnt = np.isfinite(W).sum(-1)
    with np.errstate(all='ignore'):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            med = np.nanmedian(W, axis=-1)
    med[cnt < min_cov] = np.nan
    # day d uses window starting s = d - lag - win + 1
    d0 = win + lag - 1
    m[d0:] = med[: n - d0]
    return m

def corrected_daily_peak_bias(df, d, m, min_hours=MIN_HOURS):
    """Daily peak bias (pp) of the corrected forecast DFc = DF/(1+m): 100*(max DFc - max D)/max D over hours where
    DF,D are plausible and m is finite. NaN for days with fewer than min_hours such hours."""
    ok = plausible(df, d) & np.isfinite(m)
    dfc = np.where(ok, df / (1 + np.where(np.isfinite(m), m, 0.0)), -np.inf)
    dd = np.where(ok, d, -np.inf)
    n = ok.sum(1); mx_c = dfc.max(1); mx_d = dd.max(1)
    out = np.full(df.shape[0], np.nan)
    g = n >= min_hours
    out[g] = 100 * (mx_c[g] - mx_d[g]) / mx_d[g]
    return out

def shift_hours(a, k, start_row):
    """Erratum sensitivity: shift a (n_days, 24) series by k hours along the (day, Hour Number) sequence, applied
    from row start_row on: out_flat[t] = a_flat[t-k] for t >= start_row*24 (NaN where the source is missing)."""
    a = np.asarray(a, float); f = a.ravel().copy(); src = a.ravel()
    t0 = start_row * 24; idx = np.arange(t0, f.size) - k
    good = (idx >= 0) & (idx < f.size)
    f[t0:] = np.nan; f[t0:][good] = src[idx[good]]
    return f.reshape(a.shape)

def annual_mean(daily, years, yrs, min_days=300):
    """Mean of daily values per calendar year; NaN if fewer than min_days finite days (frozen primary rule)."""
    out = np.full(len(yrs), np.nan)
    for j, y in enumerate(yrs):
        v = daily[(years == y) & np.isfinite(daily)]
        if v.size >= min_days: out[j] = v.mean()
    return out

def permute_within_ba(arrs, rng):
    """Permute the year columns independently within each BA (row); the SAME permutation for every array."""
    N, T = arrs[0].shape
    p = np.array([rng.permutation(T) for _ in range(N)])
    return [np.take_along_axis(a, p, 1) for a in arrs]
