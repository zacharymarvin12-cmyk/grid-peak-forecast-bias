"""DEPTH plan, OUTCOME-BLIND (reads Demand only, never DF). Builds exposure-side inputs for extensions (b) and (c):
(b) quarter-split 2-yr rolling P10 growth for the 2026H1 holdout first difference (2025H1 -> 2026H1);
(c) monthly odd/even-day split P10 YoY growth, 2020-01..2025-12, for a distributed-lag split-sample IV.
Saves only exposure arrays + first-stage stats. Seed 20261116."""
import json, numpy as np, pandas as pd
R='/workspace/lab/ba_peak_bias_growth/'; D=R+'data/'; O=R+'depth/outputs/'
E=json.load(open(R+'outputs/panel_elig.json'))
fr=[]
for y in range(2018,2027):
    for h in ('Jan_Jun','Jul_Dec'):
        if y==2026 and h=='Jul_Dec': continue
        x=pd.read_csv(f'{D}EIA930_BALANCE_{y}_{h}.csv',usecols=['Balancing Authority','Data Date','Demand (MW)'],thousands=',',low_memory=False)
        x.columns=['ba','date','d']; x['d']=pd.to_numeric(x.d,errors='coerce'); x=x[x.ba.isin(E)&(x.d>0)]
        fr.append(x)
x=pd.concat(fr,ignore_index=True); del fr
x['y']=x.date.str[6:10].astype(int); x['m']=x.date.str[:2].astype(int); x['dd']=x.date.str[3:5].astype(int); x['par']=x.dd%2
x['q']=(x.m-1)//3+1
# (b) quarter P10 per BA-year for Q1,Q2
qp=x[x.q<=2].groupby(['ba','y','q']).d.quantile(.10).unstack(['y','q'])
def qg(q,y): return 100*np.log(qp[(y,q)]/qp[(y-1,q)])
roll=lambda q,y:(qg(q,y)+qg(q,y-1))/2
dE={q:(roll(q,2026)-roll(q,2025)).reindex(E).values for q in (1,2)}
ok=np.isfinite(dE[1])&np.isfinite(dE[2]); a,b=dE[1][ok],dE[2][ok]
def fs_cs(z,xx):
    zc,xc=z-z.mean(),xx-xx.mean(); bb=(zc*xc).sum()/(zc*zc).sum(); r=xc-bb*zc
    vh=((zc*r)**2).sum()/(zc*zc).sum()**2; return float(bb*bb/vh), float(np.corrcoef(z,xx)[0,1])
res={'b':dict(n=int(ok.sum()),sd_dE_q1=float(a.std(ddof=1)),sd_dE_q2=float(b.std(ddof=1)),
     F_robust_min=min(fs_cs(a,b)[0],fs_cs(b,a)[0]),r_q1_q2=fs_cs(a,b)[1])}
np.save(O+'b_dE.npy',np.c_[a,b])
# (c) monthly odd/even P10, YoY growth
mp=x[x.y>=2019].groupby(['ba','y','m','par']).d.quantile(.10)
mp=mp.unstack('par')
months=[(y,m) for y in range(2020,2026) for m in range(1,13)]
G={p:np.full((len(E),len(months)),np.nan) for p in (0,1)}
for j,(y,m) in enumerate(months):
    for p in (0,1):
        try: cur=mp[p].xs((y,m),level=('y','m')); prv=mp[p].xs((y-1,m),level=('y','m'))
        except KeyError: continue
        G[p][:,j]=(100*np.log(cur/prv)).reindex(E).values
okc=np.isfinite(G[0]).all(1)&np.isfinite(G[1]).all(1)
G0,G1=G[0][okc],G[1][okc]
tw=lambda a:a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
w0,w1=tw(G0),tw(G1); r=float((w0*w1).sum()/np.sqrt((w0**2).sum()*(w1**2).sum()))
N,T=G0.shape; bb=(w0*w1).sum()/(w0*w0).sum(); rr=w1-bb*w0
vc=((w0*rr).sum(1)**2).sum()/(w0*w0).sum()**2*N/(N-1)
res['c']=dict(n_ba=int(N),T_months=int(T),split_r_within=r,spearman_brown=2*r/(1+r),F_cluster=float(bb*bb/vc),
              sd_within=float(np.sqrt((w0**2).sum()/((N-1)*(T-1)))))
np.savez(O+'c_G.npz',G0=G0,G1=G1)
json.dump(res,open(O+'blind_exposures.json','w'),indent=1); print(json.dumps(res,indent=1))
