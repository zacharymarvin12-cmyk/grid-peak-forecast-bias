"""E1 data pipeline (frozen by depth/E1_PREREG.md). Builds, for the frozen 46-BA panel and 2020-2025:
E1, E2 = frozen 2-yr rolling P10 growth halves (outputs/eiv_exposures.npz, hashed in MANIFEST_amendment3) and
Y_corr = annual mean daily-peak bias of the 60-day self-corrected published forecast, for a given variant.
Paths are relative to this file (no hard-coded lab path)."""
import os, json, numpy as np, pandas as pd
from e1_lib import rel_err, trailing_offset, corrected_daily_peak_bias, shift_hours, annual_mean
HERE = os.path.dirname(os.path.abspath(__file__)); DEPTH = os.path.dirname(HERE); PROJ = os.path.dirname(DEPTH)
DATA = os.path.join(PROJ, 'data'); OUT = os.path.join(PROJ, 'outputs')
YRS = list(range(2020, 2026)); DAY0 = pd.Timestamp('2019-07-01'); DAYN = pd.Timestamp('2025-12-31')
FILES = ['EIA930_BALANCE_2019_Jul_Dec.csv'] + [f'EIA930_BALANCE_{y}_{h}.csv' for y in YRS for h in ('Jan_Jun', 'Jul_Dec')]
PJM_DF_FROM = pd.Timestamp('2019-02-01'); CAISO_D_FROM = pd.Timestamp('2022-06-14')   # Cardinal Note 1 v1.3 erratum
VARIANTS = ('main', 'S1_pjm_df_lag1h', 'S2_caiso_d_plus1h', 'S3_caiso_d_minus1h', 'S4_drop_pjm_caiso')

def elig(): return json.load(open(os.path.join(OUT, 'panel_elig.json')))

def exposures():
    z = np.load(os.path.join(OUT, 'eiv_exposures.npz')); return z['p10_roll2|h1'], z['p10_roll2|h2']

def load_hourly():
    """dict ba -> (DF, D) arrays (n_days, 24), Hour Number 1..24 (25 dropped), NaN where missing."""
    E = set(elig()); nd = (DAYN - DAY0).days + 1; H = {}
    for f in FILES:
        x = pd.read_csv(os.path.join(DATA, f), usecols=['Balancing Authority', 'Data Date', 'Hour Number', 'Demand Forecast (MW)', 'Demand (MW)'],
                        thousands=',', low_memory=False)
        x.columns = ['ba', 'date', 'hr', 'df', 'd']; x = x[x.ba.isin(E)]
        for c in ('hr', 'df', 'd'): x[c] = pd.to_numeric(x[c], errors='coerce')
        x = x[(x.hr >= 1) & (x.hr <= 24)]
        di = ((pd.to_datetime(x.date, format='%m/%d/%Y') - DAY0).dt.days).values; hi = x.hr.values.astype(int) - 1
        for b, idx in x.groupby('ba').indices.items():
            if b not in H: H[b] = (np.full((nd, 24), np.nan), np.full((nd, 24), np.nan))
            H[b][0][di[idx], hi[idx]] = x.df.values[idx]; H[b][1][di[idx], hi[idx]] = x.d.values[idx]
        del x
    return H

def ycorr(H, variant='main'):
    """N x 6 Y_corr for the frozen BA order (NaN rows for BAs without data / dropped)."""
    assert variant in VARIANTS
    days = pd.date_range(DAY0, DAYN); years = days.year.values; out = np.full((len(elig()), len(YRS)), np.nan)
    for i, b in enumerate(elig()):
        if b not in H: continue
        if variant == 'S4_drop_pjm_caiso' and b in ('PJM', 'CISO'): continue
        df, d = H[b]
        if variant == 'S1_pjm_df_lag1h' and b == 'PJM': df = shift_hours(df, 1, max(0, (PJM_DF_FROM - DAY0).days))
        if variant == 'S2_caiso_d_plus1h' and b == 'CISO': d = shift_hours(d, 1, (CAISO_D_FROM - DAY0).days)
        if variant == 'S3_caiso_d_minus1h' and b == 'CISO': d = shift_hours(d, -1, (CAISO_D_FROM - DAY0).days)
        m = trailing_offset(rel_err(df, d))
        out[i] = annual_mean(corrected_daily_peak_bias(df, d, m), years, YRS)
    return out

def panel(H, variant='main'):
    """(bas, E1, E2, Y) restricted to BAs with finite E1, E2, Y in all six years."""
    e1, e2 = exposures(); y = ycorr(H, variant)
    keep = np.isfinite(e1).all(1) & np.isfinite(e2).all(1) & np.isfinite(y).all(1)
    return [b for b, k in zip(elig(), keep) if k], e1[keep], e2[keep], y[keep]
