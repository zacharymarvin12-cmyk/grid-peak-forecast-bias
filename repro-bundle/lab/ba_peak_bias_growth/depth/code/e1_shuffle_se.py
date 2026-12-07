"""B1 (Critic REVIEW_PLAN_DEPTH): realized SE of the frozen E1 IV under the registered within-BA shuffle.
Builds Y_corr (main variant) in memory and runs ONLY permuted estimates: exposures (E1,E2 jointly) permuted across
years within each BA. The unshuffled estimate is never computed; Y_corr is never saved or summarised.
Saves: n replicates, SD (= SE used for the MDE), null quantiles, and a BA-cluster bootstrap SD on one shuffled
replicate as a cross-check. Seed 20261119."""
import os, sys, json, time, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'code'))
from e1_pipeline import load_hourly, panel, DEPTH, elig
from e1_lib import permute_within_ba
from panel_lib import fe_iv_avg, cluster_boot
t0, c0 = time.time(), time.process_time()
H = load_hourly(); bas, E1, E2, Y = panel(H, 'main'); del H
rng = np.random.default_rng(20261119); NREP = 2000
null = np.array([fe_iv_avg(*permute_within_ba([E1, E2], rng), Y) for _ in range(NREP)])
p1, p2 = permute_within_ba([E1, E2], np.random.default_rng(20261120))
_, blo, bhi, bsk = cluster_boot(lambda a, b, y: fe_iv_avg(a, b, y), [p1, p2, Y], B=2000, seed=20261119)
del Y
res = dict(n_ba=len(bas), dropped=[b for b in elig() if b not in bas], n_rep=NREP, se_shuffle=float(null.std(ddof=1)),
           null_q025=float(np.quantile(null, .025)), null_q975=float(np.quantile(null, .975)),
           n_nonfinite=int((~np.isfinite(null)).sum()),
           crosscheck_cluster_boot_on_one_shuffle=dict(B=2000, ci_halfwidth_over_1_96=float((bhi - blo) / 3.92), skipped=int(bsk)),
           cpu_s=time.process_time() - c0, wall_s=time.time() - t0,
           maxrss_MB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
json.dump(res, open(os.path.join(DEPTH, 'outputs', 'e1_shuffle_se.json'), 'w'), indent=1); print(json.dumps(res, indent=1))
