"""Outcome-blind SE of the two-way-FE within slope beta on the REAL exposure X (46 BA x 6 yr),
synthetic noise only, BA-cluster bootstrap. Seed 20261116."""
import json, numpy as np
O='/workspace/lab/ba_peak_bias_growth/outputs/'
X=np.load(O+'panel_X.npy'); N,T=X.shape; r=json.load(open(O+'panel_screen_inputs.json'))
def tw(a): return a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
def beta(x,y): xw=tw(x); return (xw*tw(y)).sum()/(xw**2).sum()
rng=np.random.default_rng(20261116)
xw=tw(X); levz=np.sqrt((xw**2).mean(1)); levz=levz/np.sqrt((levz**2).mean())
def noise(s,rho,het):
    e=np.empty((N,T)); e[:,0]=rng.normal(0,1,N)
    for t in range(1,T): e[:,t]=rho*e[:,t-1]+np.sqrt(1-rho**2)*rng.normal(0,1,N)
    sc=s*(levz[:,None] if het else 1.0); return e*sc
sc={'main':(r['pre_sigma_twfe'],0.0,False),'cons':(r['pre_sigma_upper95'],0.5,True),
    'extra_rho0.8':(r['pre_sigma_upper95'],0.8,True),'robust':(r['pre_sigma_robust'],0.0,False)}
out={}
for k,(s,rho,het) in sc.items():
    bs_sd=[];b0=[]
    for rep in range(200):
        e=noise(s,rho,het); b0.append(beta(X,e)); bb=[]
        for b in range(300):
            i=rng.integers(0,N,N); bb.append(beta(X[i],e[i]))
        bs_sd.append(np.std(bb))
    out[k]=dict(sigma=s,rho=rho,het=het,boot_se=float(np.median(bs_sd)),mc_sd=float(np.std(b0)))
    out[k]['se_used']=max(out[k]['boot_se'],out[k]['mc_sd']); out[k]['mde']=2.8*out[k]['se_used']
json.dump(out,open(O+'panel_se_sim.json','w'),indent=1)
for k,v in out.items(): print(k,{a:(round(b,4) if isinstance(b,float) else b) for a,b in v.items()})
