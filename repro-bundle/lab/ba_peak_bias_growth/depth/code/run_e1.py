"""E1 official procedure (frozen by depth/E1_PREREG.md). NOT RUN before Critic clearance.
  nice -n 19 python3 depth/code/run_e1.py
Refuses unless depth/CRITIC_CLEARED_E1 exists, verify_e1_prereg_hash.py passes and no e1_results.json exists.
Step 1 gate: full pipeline on a within-BA shuffle (seed 20261121); if decide_e1 returns GO -> NOT_EVALUABLE, stop.
Step 2: the official estimate ONCE: primary + guards S1-S4 (BA-cluster bootstrap B=5000, seed 20261119), decide_e1,
descriptive delta-beta (corrected minus published-forecast slope, same 45 BAs, paired bootstrap; descriptive only)."""
import os, sys, json, time, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'code'))
from e1_pipeline import load_hourly, panel, exposures, elig, DEPTH, VARIANTS, DAY0, DAYN, YRS
from e1_lib import permute_within_ba, plausible, annual_mean
from panel_lib import fe_iv_avg, cluster_boot, min_cluster_F
from decide_e1 import decide_e1, WORDING_E1, GUARDS
import pandas as pd
OUTF = os.path.join(DEPTH, 'outputs', 'e1_results.json')
assert os.path.exists(os.path.join(DEPTH, 'CRITIC_CLEARED_E1')), 'no CRITIC_CLEARED_E1'
assert subprocess.run([sys.executable, os.path.join(HERE, 'verify_e1_prereg_hash.py')]).returncode == 0, 'E1 prereg hash'
assert not os.path.exists(OUTF), 'official E1 run already done'
t0, c0 = time.time(), time.process_time()
H = load_hourly(); bt = lambda arrs: cluster_boot(lambda a, b, y: fe_iv_avg(a, b, y), arrs, B=5000, seed=20261119)
def full(shuffle_seed=None):
    bas, E1, E2, Y = panel(H, 'main'); rng = None if shuffle_seed is None else np.random.default_rng(shuffle_seed)
    if rng is not None: E1, E2 = permute_within_ba([E1, E2], rng)
    prim = bt([E1, E2, Y]); g = {}
    for v in VARIANTS[1:]:
        b2, e1, e2, y = panel(H, v)
        if rng is not None: e1, e2 = permute_within_ba([e1, e2], np.random.default_rng(shuffle_seed + 1))
        g[v] = bt([e1, e2, y])
    F = min_cluster_F(E1, E2); return bas, E1, E2, Y, prim, g, F
sb, _, _, _, sp, sg, sF = full(shuffle_seed=20261121)
gate_call, gate_q, _ = decide_e1(sp[:3], {k: v[:3] for k, v in sg.items()}, len(sb), sF)
res = dict(gate=dict(call=gate_call, qualifier=gate_q, primary=sp, guards=sg))
if gate_call == 'GO':
    res.update(call='NOT_EVALUABLE', wording=WORDING_E1[('NOT_EVALUABLE', None)])
else:
    bas, E1, E2, Y, prim, g, F = full()
    call, q, reasons = decide_e1(prim[:3], {k: v[:3] for k, v in g.items()}, len(bas), F, shuffle_call=gate_call)
    # descriptive: published-forecast (uncorrected) annual daily-peak bias on the same BAs and hours 1-24
    days = pd.date_range(DAY0, DAYN); yrs = days.year.values; Yop = []
    for b in bas:
        df, d = H[b]; ok = plausible(df, d); n = ok.sum(1)
        mx_f = np.where(ok, df, -np.inf).max(1); mx_d = np.where(ok, d, -np.inf).max(1)
        pk = np.where(n >= 20, 100 * (mx_f - mx_d) / np.where(n >= 20, mx_d, 1), np.nan); Yop.append(annual_mean(pk, yrs, YRS))
    Yop = np.array(Yop)
    dbeta = cluster_boot(lambda a, b, yc, yo: fe_iv_avg(a, b, yc) - fe_iv_avg(a, b, yo), [E1, E2, Y, Yop], B=5000, seed=20261119)
    res.update(n_ba=len(bas), dropped=[b for b in elig() if b not in bas], first_stage_F_cluster_min=F, primary=prim, guards=g,
               call=call, qualifier=q, reasons=reasons, wording=WORDING_E1[(call, q)],
               descriptive_delta_beta_corr_minus_op=dbeta, descriptive_note='Delta-beta is descriptive only; never say the slope halves.')
res.update(cpu_s=time.process_time() - c0, wall_s=time.time() - t0)
json.dump(res, open(OUTF, 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
