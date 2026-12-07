"""Amendment 1, DESCRIPTIVE ONLY (not used by decide): split-half reliability of exposure X.
X^H1, X^H2 = annual P10 growth computed from Jan-Jun and Jul-Dec separately (D only; no DF).
Within (two-way demeaned) correlation r and Spearman-Brown 2r/(1+r). 1-SB is a rough lower bound
on the noise share of X that differs between halves (sampling + seasonal weather); noise common
to both halves (e.g. annual weather, reporting) is not captured."""
import json, numpy as np, pandas as pd
D='/workspace/lab/ba_peak_bias_growth/data/'; O='/workspace/lab/ba_peak_bias_growth/outputs/'
E=json.load(open(O+'panel_elig.json'))
def p10(f):
    x=pd.read_csv(D+f,usecols=['Balancing Authority','Demand (MW)'],thousands=',',low_memory=False)
    x.columns=['ba','d']; x['d']=pd.to_numeric(x.d,errors='coerce'); x=x[x.ba.isin(E)&(x.d>0)]
    return x.groupby('ba').d.quantile(0.10).reindex(E)
P={h:np.array([p10(f'EIA930_BALANCE_{y}_{h}.csv').values for y in range(2019,2026)]).T for h in ('Jan_Jun','Jul_Dec')}
tw=lambda a:a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
X1=100*np.log(P['Jan_Jun'][:,1:]/P['Jan_Jun'][:,:-1]); X2=100*np.log(P['Jul_Dec'][:,1:]/P['Jul_Dec'][:,:-1])
ok=np.isfinite(X1).all(1)&np.isfinite(X2).all(1); a,b=tw(X1[ok]),tw(X2[ok])
r=float(np.corrcoef(a.ravel(),b.ravel())[0,1]); sb=2*r/(1+r)
res=dict(n_ba=int(ok.sum()),T=6,r_within_halves=r,spearman_brown=sb,noise_share_lower_bound=1-sb,
         note='descriptive only; not an input to decide(); lambda remains unidentified')
json.dump(res,open(O+'x_split_half.json','w'),indent=1); print(res)
