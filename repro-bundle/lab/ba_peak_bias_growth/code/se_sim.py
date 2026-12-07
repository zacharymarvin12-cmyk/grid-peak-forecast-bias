"""Outcome-blind SE of the OLS slope beta (Y on X) by pairs bootstrap on synthetic Y.
X = real exposure (allowed). Y = synthetic noise only. Seed 20261116."""
import json, numpy as np
r=json.load(open('outputs/screen_inputs.json')); X=np.array(list(r['X_top'].values()))
n=len(X); rng=np.random.default_rng(20261116)
def slope(x,y): xc=x-x.mean(); return (xc*(y-y.mean())).sum()/(xc**2).sum()
z=(X-X.mean())/X.std(ddof=1)
out={}
for lab,s in [('primary_sd1.43',1.4329),('rw_sd2.58',2.5832)]:
  for noise in ['normal','t3','hetero_lev']:
    sds=[];bl=[]
    for rep in range(200):
        if noise=='normal': e=rng.normal(0,s,n)
        elif noise=='t3': e=rng.standard_t(3,n)*s/np.sqrt(3)
        else: e=rng.normal(0,1,n)*s*np.sqrt((1+z**2)/2)
        bs=[]
        for b in range(300):
            i=rng.integers(0,n,n); bs.append(slope(X[i],e[i]))
        sds.append(np.std(bs)); bl.append(slope(X,e))
    out[f'{lab}|{noise}']={'boot_se_median':float(np.median(sds)),'mc_sd_beta':float(np.std(bl))}
json.dump(out,open('outputs/se_sim.json','w'),indent=1)
for k,v in out.items(): print(k,{a:round(b,4) for a,b in v.items()})
