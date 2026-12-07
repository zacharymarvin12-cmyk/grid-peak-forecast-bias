"""ONE official run (or --shuffle timing run) for ba_peak_bias_growth, AMENDMENT 2 primary (+ Amendment 3 D9 check):
split-half IV (average of E2|E1 and E1|E2) of annual peak bias on 2-year rolling P10 growth, BA+year FE.
Refuses to run unless CRITIC_CLEARED exists and PREREG + Amendments 1-3 hashes verify.
  nice -n 19 python3 code/run_outcomes.py --shuffle   # timed null run (exposures permuted across BAs within year)
  nice -n 19 python3 code/run_outcomes.py             # official run, once (needs results_shuffle.json)
"""
import sys, os, json, time, argparse, subprocess, numpy as np, pandas as pd
R = '/workspace/lab/ba_peak_bias_growth/'; D = R + 'data/'; O = R + 'outputs/'
sys.path.insert(0, R + 'code')
from panel_lib import fe_slope, cluster_boot_ci, fe_iv, fe_iv_avg, min_cluster_F, cluster_boot, twoway_demean, fe_iv_crossfit
from decide import decide_v3, final_call, WORDING_V2
ap = argparse.ArgumentParser(); ap.add_argument('--shuffle', action='store_true'); a = ap.parse_args()
assert os.path.exists(R + 'CRITIC_CLEARED'), 'no CRITIC_CLEARED'
for v in ('verify_prereg_hash.py', 'verify_amendment1_hash.py', 'verify_amendment2_hash.py', 'verify_amendment3_hash.py'):
    assert subprocess.run([sys.executable, R + 'code/' + v]).returncode == 0, v
out_name = O + ('results_shuffle.json' if a.shuffle else 'results.json')
if not a.shuffle:
    assert not os.path.exists(out_name), 'official run already done'
    assert os.path.exists(O + 'results_shuffle.json'), 'Amendment 1 N2: shuffled timing run must come first'
t0 = time.time(); c0 = time.process_time()
COLS = ['Balancing Authority', 'Data Date', 'Demand Forecast (MW)', 'Demand (MW)']
ELIG = json.load(open(O + 'panel_elig.json'))          # frozen, 46 BAs
TOP3_LEV = ['WALC', 'AECI', 'SC']                        # Amendment 2: leverage of the roll2 exposure
FLAGGED = ['DOPD', 'SC', 'WALC']                         # frozen rule |single-year X| > 15%
def load(files):
    xs = []
    for f in files:
        x = pd.read_csv(D + f, usecols=COLS, thousands=',', low_memory=False); x.columns = ['ba', 'date', 'df', 'd']
        for c in ['df', 'd']: x[c] = pd.to_numeric(x[c], errors='coerce')
        x['half'] = 'h1' if 'Jan_Jun' in f else 'h2'; xs.append(x[x.ba.isin(ELIG)])
    x = pd.concat(xs, ignore_index=True); x['date'] = pd.to_datetime(x['date'], format='%m/%d/%Y'); return x
def period(files, min_days, outcomes=True):
    x = load(files); dd = x[x.d > 0]
    o = pd.DataFrame({'p10': dd.groupby('ba').d.quantile(0.10), 'p99': dd.groupby('ba').d.quantile(0.99)})
    for h in ('h1', 'h2'): o['p10_' + h] = dd[dd.half == h].groupby('ba').d.quantile(0.10)
    if outcomes:
        v = x.dropna(subset=['df', 'd']); v = v[(v.d > 0) & (v.df > 0) & (v.df < 2 * v.d) & (v.df > 0.5 * v.d)]
        g = v.groupby(['ba', 'date']).agg(dfx=('df', 'max'), dx=('d', 'max'), dfn=('df', 'min'), dn=('d', 'min'), n=('d', 'size'))
        g = g[g.n >= 20]; g['pk'] = 100 * (g.dfx - g.dx) / g.dx; g['tr'] = 100 * (g.dfn - g.dn) / g.dn
        s = g.groupby('ba').agg(pk=('pk', 'mean'), tr=('tr', 'mean'), nd=('pk', 'size'))
        s.loc[s.nd < min_days, ['pk', 'tr']] = np.nan; o = o.join(s)
        g = g.reset_index(); g['half'] = np.where(g.date.dt.month <= 6, 'h1', 'h2')          # Amendment 3: half-year bias
        for h in ('h1', 'h2'):
            q = g[g.half == h].groupby('ba').agg(pk=('pk', 'mean'), nd=('pk', 'size'))
            o['pk_' + h] = q.pk.where(q.nd >= min_days // 2)
    return o.reindex(ELIG)
F = lambda y: [f'EIA930_BALANCE_{y}_Jan_Jun.csv', f'EIA930_BALANCE_{y}_Jul_Dec.csv']
P = {y: period(F(y), 300, outcomes=(y >= 2020)) for y in range(2017, 2026)}   # DF read only for 2020+ outcomes
H25 = period(['EIA930_BALANCE_2025_Jan_Jun.csv'], 150, outcomes=False)
H26 = period(['EIA930_BALANCE_2026_Jan_Jun.csv'], 150)
T = list(range(2020, 2026))
M = lambda col, ys: np.array([[P[y].loc[b, col] for y in ys] for b in ELIG], float)
def growth(col):   # 100*ln growth for 2018..2025 (8 cols)
    p = M(col, range(2017, 2026)); return 100 * np.log(p[:, 1:] / p[:, :-1])
gF, g1, g2 = growth('p10'), growth('p10_h1'), growth('p10_h2')   # col j -> year 2018+j
roll = lambda g, lag=0: (g[:, 2 - lag:8 - lag] + g[:, 1 - lag:7 - lag]) / 2   # (g_t + g_{t-1})/2, t=2020..2025 (lagged by `lag`)
E1, E2 = roll(g1), roll(g2); E1L, E2L = roll(g1, 1), roll(g2, 1)
S1, S2 = g1[:, 2:], g2[:, 2:]                                      # single-year halves (D5)
XF = gF[:, 2:]                                                     # original single-year full-year exposure (descriptive OLS)
Y = M('pk', T); Ytr = M('tr', T); Z = np.log(M('p99', T) / M('p10', T)); Yh1 = M('pk_h1', T); Yh2 = M('pk_h2', T)
keep = np.isfinite(Y).all(1) & np.isfinite(Ytr).all(1) & np.isfinite(E1L).all(1) & np.isfinite(E2L).all(1)
idx = np.where(keep)[0]; bas = [ELIG[i] for i in idx]
E1, E2, E1L, E2L, S1, S2, XF, Y, Ytr, Z, Yh1, Yh2 = (m[idx] for m in (E1, E2, E1L, E2L, S1, S2, XF, Y, Ytr, Z, Yh1, Yh2))
if a.shuffle:
    rng = np.random.default_rng(20261119)
    perm = np.array([rng.permutation(len(bas)) for _ in T]).T          # same permutation for every exposure
    E1, E2, E1L, E2L, S1, S2, XF = (np.take_along_axis(m, perm, 0) for m in (E1, E2, E1L, E2L, S1, S2, XF))
Fmin = min_cluster_F(E1, E2)
bt = lambda fn, arrs: cluster_boot(fn, arrs, B=5000, seed=20261119)
ivp = lambda e1, e2, y: fe_iv_avg(e1, e2, y)
prim = bt(ivp, [E1, E2, Y])
sub = lambda drop: [i for i, b in enumerate(bas) if b not in drop]
k1, k6 = sub(TOP3_LEV), sub(FLAGGED)
checks = {
  "D1_drop_top3_leverage": bt(ivp, [E1[k1], E2[k1], Y[k1]]),
  "D2_drop_2020_2021": bt(ivp, [E1[:, 2:], E2[:, 2:], Y[:, 2:]]),
  "D3_weather_covariate": bt(lambda e1, e2, y, z: fe_iv_avg(e1, e2, y, z), [E1, E2, Y, Z]),
  "D4_trough_mechanism": bt(ivp, [E1, E2, Ytr]),
  "D5_single_year_iv": bt(ivp, [S1, S2, Y]),
  "D6_drop_boundary_flagged": bt(ivp, [E1[k6], E2[k6], Y[k6]]),
  "D7a_iv_h2_by_h1": bt(lambda e1, e2, y: fe_iv(e1, e2, y), [E1, E2, Y]),
  "D7b_iv_h1_by_h2": bt(lambda e1, e2, y: fe_iv(e2, e1, y), [E1, E2, Y]),
  "D8_lagged_exposure": bt(ivp, [E1L, E2L, Y]),
}
k9 = np.where(np.isfinite(Yh1).all(1) & np.isfinite(Yh2).all(1))[0]   # D9 sample (BAs with both half-year biases)
checks["D9_crossfit_iv"] = bt(lambda e1, e2, y1, y2: fe_iv_crossfit(e1, e2, y1, y2), [E1[k9], E2[k9], Yh1[k9], Yh2[k9]])
call, reasons = decide_v3(prim[:3], {k: v[:3] for k, v in checks.items()}, len(bas), Fmin)
# descriptive secondaries (NOT in the decision)
ols_single = cluster_boot_ci(XF, Y, B=5000, seed=20261119)
ols_roll_full = cluster_boot_ci((E1 + E2) / 2, Y, B=5000, seed=20261119)
g26 = 100 * np.log(H26.p10.values / H25.p10.values)[idx]; y26 = H26.pk.values[idx]; ok26 = np.isfinite(g26) & np.isfinite(y26)
if a.shuffle: g26[ok26] = np.random.default_rng(1).permutation(g26[ok26])
ols_2026 = cluster_boot_ci(np.c_[XF, g26][ok26], np.c_[Y, y26][ok26], B=5000, seed=20261119)
Ea = (E1 + E2) / 2; rr = Y - prim[0] * Ea; tau = rr.mean(0) - rr.mean(); tau = tau - tau[0]
bx = prim[0] * (Ea.mean(0) - Ea.mean(0)[0])
shuffle_call = None if a.shuffle else json.load(open(O + 'results_shuffle.json'))['call']
final = call if a.shuffle else final_call(call, shuffle_call)
res = dict(mode='shuffle' if a.shuffle else 'official', amendment=3, n_ba_D9=int(len(k9)), n_ba=len(bas), dropped=[b for b in ELIG if b not in bas],
           first_stage_F_cluster_min=Fmin, primary=prim, checks=checks, call=call, reasons=reasons,
           shuffle_call=shuffle_call, final_call=final, wording=WORDING_V2[final],
           skipped_draws={'primary': prim[3], **{k: v[3] for k, v in checks.items()}},
           D8_ci=checks['D8_lagged_exposure'][:3],
           descriptive={'ols_single_year_full_p10 (v0 primary)': ols_single, 'ols_roll2_avg_halves': ols_roll_full,
                        'ols_single_year_with_2026H1': ols_2026, 'n_2026H1': int(ok26.sum())},
           year_fe_vs_betaXbar={'years': T, 'tau_rel_2020': [float(v) for v in tau], 'beta_iv_x_mean_rel_2020': [float(v) for v in bx]},
           cpu_s=time.process_time() - c0, wall_s=time.time() - t0)
json.dump(res, open(out_name, 'w'), indent=1, default=float); print(json.dumps(res, default=float, indent=1))
