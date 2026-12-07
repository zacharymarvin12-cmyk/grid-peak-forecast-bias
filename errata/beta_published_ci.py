"""ERRATUM E-1 (DEPTH_GAPS #2, Critic-cleared): CI for beta_published on the same 45 BAs, using the
same cluster_boot draws as run_e1's dbeta (same arrays, B=5000, seed 20261119). Reads frozen code; writes only here."""
import os, sys, json, numpy as np, pandas as pd
DEP = '/workspace/lab/ba_peak_bias_growth/depth/code'; sys.path.insert(0, DEP); sys.path.insert(0, '/workspace/lab/ba_peak_bias_growth/code')
from e1_pipeline import load_hourly, panel, DAY0, DAYN, YRS
from e1_lib import plausible, annual_mean
from panel_lib import fe_iv_avg, cluster_boot
H = load_hourly(); bas, E1, E2, Y = panel(H, 'main')
days = pd.date_range(DAY0, DAYN); yrs = days.year.values; Yop = []
for b in bas:
    df, d = H[b]; ok = plausible(df, d); n = ok.sum(1)
    mx_f = np.where(ok, df, -np.inf).max(1); mx_d = np.where(ok, d, -np.inf).max(1)
    pk = np.where(n >= 20, 100 * (mx_f - mx_d) / np.where(n >= 20, mx_d, 1), np.nan); Yop.append(annual_mean(pk, yrs, YRS))
Yop = np.array(Yop); A = [E1, E2, Y, Yop]
bp = cluster_boot(lambda a, b, yc, yo: fe_iv_avg(a, b, yo), A, B=5000, seed=20261119)
db = cluster_boot(lambda a, b, yc, yo: fe_iv_avg(a, b, yc) - fe_iv_avg(a, b, yo), A, B=5000, seed=20261119)
fro = json.load(open('/workspace/lab/ba_peak_bias_growth/depth/outputs/e1_results.json'))['descriptive_delta_beta_corr_minus_op']
out = dict(n_ba=len(bas), beta_published=bp, dbeta_recomputed=db, dbeta_frozen=fro, B=5000, seed=20261119)
json.dump(out, open('beta_published_ci.json', 'w'), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
