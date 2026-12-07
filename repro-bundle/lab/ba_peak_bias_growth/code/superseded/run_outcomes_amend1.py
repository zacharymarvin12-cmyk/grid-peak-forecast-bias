"""ONE official run (or --shuffle timing run) for ba_peak_bias_growth. Refuses to run unless
CRITIC_CLEARED exists and the PREREG hash verifies. Usage:
  nice -n 19 python3 code/run_outcomes.py --shuffle   # timed null run: X permuted across BAs within year
  nice -n 19 python3 code/run_outcomes.py             # official run, once
"""
import sys, os, json, time, argparse, subprocess, numpy as np, pandas as pd
R = '/workspace/lab/ba_peak_bias_growth/'; D = R + 'data/'; O = R + 'outputs/'
sys.path.insert(0, R + 'code')
from panel_lib import fe_slope, cluster_boot_ci, twoway_demean
from decide import decide, final_call, WORDING
from panel_lib import year_effects
ap = argparse.ArgumentParser(); ap.add_argument('--shuffle', action='store_true'); a = ap.parse_args()
assert os.path.exists(R + 'CRITIC_CLEARED'), 'no CRITIC_CLEARED'
assert subprocess.run([sys.executable, R + 'code/verify_prereg_hash.py']).returncode == 0, 'hash'
assert subprocess.run([sys.executable, R + 'code/verify_amendment1_hash.py']).returncode == 0, 'amendment1 hash'
out_name = O + ('results_shuffle.json' if a.shuffle else 'results.json')
if not a.shuffle:
    assert not os.path.exists(out_name), 'official run already done'
    assert os.path.exists(O + 'results_shuffle.json'), 'Amendment 1 N2: shuffled timing run must come first'
t0 = time.time(); c0 = time.process_time()
COLS = ['Balancing Authority', 'Data Date', 'Demand Forecast (MW)', 'Demand (MW)']
ELIG = json.load(open(O + 'panel_elig.json'))  # frozen, 46 BAs
TOP3_LEV = ['WALC', 'DOPD', 'AECI']; FLAGGED = ['DOPD', 'SC', 'WALC']
def load(files):
    xs = []
    for f in files:
        x = pd.read_csv(D + f, usecols=COLS, thousands=',', low_memory=False); x.columns = ['ba', 'date', 'df', 'd']
        for c in ['df', 'd']: x[c] = pd.to_numeric(x[c], errors='coerce')
        xs.append(x[x.ba.isin(ELIG)])
    x = pd.concat(xs, ignore_index=True); x['date'] = pd.to_datetime(x['date'], format='%m/%d/%Y'); return x
def period(files, min_days):
    x = load(files); dd = x[x.d > 0]
    p10 = dd.groupby('ba').d.quantile(0.10); p99 = dd.groupby('ba').d.quantile(0.99)
    v = x.dropna(subset=['df', 'd']); v = v[(v.d > 0) & (v.df > 0) & (v.df < 2 * v.d) & (v.df > 0.5 * v.d)]
    g = v.groupby(['ba', 'date']).agg(dfx=('df', 'max'), dx=('d', 'max'), dfn=('df', 'min'), dn=('d', 'min'), n=('d', 'size'))
    g = g[g.n >= 20]; g['pk'] = 100 * (g.dfx - g.dx) / g.dx; g['tr'] = 100 * (g.dfn - g.dn) / g.dn
    s = g.groupby('ba').agg(pk=('pk', 'mean'), tr=('tr', 'mean'), nd=('pk', 'size'))
    s.loc[s.nd < min_days, ['pk', 'tr']] = np.nan
    return pd.DataFrame({'p10': p10, 'p99': p99}).join(s).reindex(ELIG)
F = lambda y: [f'EIA930_BALANCE_{y}_Jan_Jun.csv', f'EIA930_BALANCE_{y}_Jul_Dec.csv']
YRS = list(range(2018, 2026)); P = {y: period(F(y), 300) for y in YRS}
H25 = period(['EIA930_BALANCE_2025_Jan_Jun.csv'], 150); H26 = period(['EIA930_BALANCE_2026_Jan_Jun.csv'], 150)
T = list(range(2020, 2026))
M = lambda col, ys: np.array([[P[y].loc[b, col] for y in ys] for b in ELIG], float)
p10 = M('p10', YRS)                                    # cols 2018..2025
G = 100 * np.log(p10[:, 1:] / p10[:, :-1])            # growth for 2019..2025
X = G[:, 1:]; Xlag = G[:, :-1]; Xsm = (G[:, 1:] + G[:, :-1]) / 2
Y = M('pk', T); Ytr = M('tr', T); Z = np.log(M('p99', T) / M('p10', T))
keep = np.isfinite(Y).all(1) & np.isfinite(Ytr).all(1)  # balanced panel; BAs with a failed year dropped (reported)
idx = np.where(keep)[0]; bas = [ELIG[i] for i in idx]
X, Xlag, Xsm, Y, Ytr, Z = (m[idx] for m in (X, Xlag, Xsm, Y, Ytr, Z))
if a.shuffle:
    rng = np.random.default_rng(20261119)
    perm = np.array([rng.permutation(len(bas)) for _ in T]).T
    X, Xlag, Xsm = (np.take_along_axis(m, perm, 0) for m in (X, Xlag, Xsm))
ci = lambda x, y, z=None: cluster_boot_ci(x, y, z, B=5000, seed=20261119)
prim = ci(X, Y)
def sub(drop): k = [i for i, b in enumerate(bas) if b not in drop]; return k
k1 = sub(TOP3_LEV); k6 = sub(FLAGGED)
g26 = 100 * np.log(H26.p10.values / H25.p10.values)[idx]; y26 = H26.pk.values[idx]
ok26 = np.isfinite(g26) & np.isfinite(y26)
X7 = np.c_[X, g26][ok26]; Y7 = np.c_[Y, y26][ok26]
if a.shuffle: X7[:, -1] = np.random.default_rng(1).permutation(X7[:, -1])
checks = {"D1_drop_top3_leverage": ci(X[k1], Y[k1]), "D2_drop_2020_2021": ci(X[:, 2:], Y[:, 2:]),
          "D3_weather_covariate": ci(X, Y, Z), "D4_trough_mechanism": ci(X, Ytr),
          "D5_smoothed_exposure": ci(Xsm, Y), "D6_drop_boundary_flagged": ci(X[k6], Y[k6]),
          "D7_add_2026H1": ci(X7, Y7), "D8_lagged_exposure": ci(Xlag, Y)}
call, reasons = decide(prim[:3], {k: v[:3] for k, v in checks.items()}, len(bas))
shuffle_call = None if a.shuffle else json.load(open(O + 'results_shuffle.json'))['call']
final = call if a.shuffle else final_call(call, shuffle_call)
b_ye, tau, bx = year_effects(X, Y)  # N1 descriptive
res = dict(mode='shuffle' if a.shuffle else 'official', n_ba=len(bas), dropped=[b for b in ELIG if b not in bas],
           n_2026H1=int(ok26.sum()), primary=prim, checks=checks, call=call, reasons=reasons,
           shuffle_call=shuffle_call, final_call=final, wording=WORDING[final],
           skipped_draws={'primary': prim[3], **{k: v[3] for k, v in checks.items()}},          # N3
           D8_ci=checks['D8_lagged_exposure'][:3],                                               # N3
           year_fe_vs_betaXbar={'years': T, 'tau_rel_2020': tau, 'beta_x_mean_rel_2020': bx},  # N1
           cpu_s=time.process_time() - c0, wall_s=time.time() - t0)
json.dump(res, open(out_name, 'w'), indent=1, default=float); print(json.dumps(res, default=float, indent=1))
