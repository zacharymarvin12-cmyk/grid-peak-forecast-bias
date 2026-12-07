"""Outcome-blind screen for the BAxyear panel rescope.
Saves: eligibility counts, exposure X (annual P10 growth) and its within-variation/concentration,
and PRE-PERIOD (2016-2018) two-way-FE residual SD of the annual peak-bias metric.
NO bias value for 2019+ is computed. Seed 20261116."""
import json, numpy as np, pandas as pd
D='/workspace/lab/ba_peak_bias_growth/data/'; O='/workspace/lab/ba_peak_bias_growth/outputs/'
COLS=['Balancing Authority','Data Date','Demand Forecast (MW)','Demand (MW)']
def load(y):
    out=[]
    for h in ('Jan_Jun','Jul_Dec'):
        x=pd.read_csv(f'{D}EIA930_BALANCE_{y}_{h}.csv',usecols=COLS,thousands=',',low_memory=False)
        x.columns=['ba','date','df','d']
        for c in ['df','d']: x[c]=pd.to_numeric(x[c],errors='coerce')
        out.append(x)
    x=pd.concat(out,ignore_index=True); x['date']=pd.to_datetime(x['date'],format='%m/%d/%Y'); return x
def plaus(x): return x[(x.d>0)&(x.df>0)&(x.df<2*x.d)&(x.df>0.5*x.d)]
cov={};p10={}
for y in range(2019,2026):
    x=load(y); n=x.groupby('ba').size(); b=plaus(x.dropna(subset=['df','d']))
    cov[y]=(b.groupby('ba').size()/n); dd=x[x.d>0]; p10[y]=dd.groupby('ba').d.quantile(0.10); del x,b,dd
C=pd.DataFrame(cov).fillna(0); elig=sorted(C.index[(C>=0.8).all(axis=1)])
P=pd.DataFrame(p10).loc[elig]
X=(100*np.log(P[list(range(2020,2026))].values/P[list(range(2019,2025))].values))  # N x 6, %/yr
def tw(a): return a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
Xw=tw(X); N,T=X.shape
lev=(Xw**2).sum(1); levs=np.sort(lev/lev.sum())[::-1]
ar=np.corrcoef(Xw[:,1:].ravel(),Xw[:,:-1].ravel())[0,1]
res=dict(n_ba=N,T=T,years='2020-2025',eligible=elig,X_raw_sd=float(X.std(ddof=1)),X_within_sd=float(np.sqrt((Xw**2).sum()/((N-1)*(T-1)))),
  X_within_ar1=float(ar),lev_top1=float(levs[0]),lev_top5=float(levs[:5].sum()),lev_top10=float(levs[:10].sum()),
  lev_kish=float(lev.sum()**2/(lev**2).sum()),lev_top_bas=[elig[i] for i in np.argsort(-lev)[:5]])
np.save(O+'panel_X.npy',X); json.dump(elig,open(O+'panel_elig.json','w'))
# PRE-PERIOD noise calibration (2016-2018 only)
B={}
for y in (2016,2017,2018):
    x=plaus(load(y).dropna(subset=['df','d']))
    g=x.groupby(['ba','date']).agg(df=('df','max'),d=('d','max'),n=('d','size')); g=g[g.n>=20]
    g['b']=(g.df-g.d)/g.d*100; B[y]=g.groupby('ba').b.mean(); del x,g
Bm=pd.DataFrame(B).reindex(elig).dropna(); Bp=Bm.values; Np,Tp=Bp.shape
r=tw(Bp); dof=(Np-1)*(Tp-1); sig=float(np.sqrt((r**2).sum()/dof))
from scipy.stats import chi2
res.update(pre_n=Np,pre_T=Tp,pre_sigma_twfe=sig,pre_sigma_upper95=float(sig*np.sqrt(dof/chi2.ppf(0.025,dof))),
  pre_sigma_robust=float(1.4826*np.median(np.abs(r-np.median(r)))*np.sqrt(Tp/(Tp-1))),
  pre_resid_top_share=float(np.sort((r**2).sum(1))[::-1][0]/(r**2).sum()))
json.dump(res,open(O+'panel_screen_inputs.json','w'),indent=1)
print({k:v for k,v in res.items() if k!='eligible'})
