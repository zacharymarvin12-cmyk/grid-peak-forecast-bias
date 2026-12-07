"""Amendment-2 screen, step 1 (OUTCOME-BLIND: reads Demand only, never DF).
Builds candidate exposures for 46 BAs x 2020-2025 and their split halves; saves arrays."""
import json, numpy as np, pandas as pd
D='/workspace/lab/ba_peak_bias_growth/data/'; O='/workspace/lab/ba_peak_bias_growth/outputs/'
E=json.load(open(O+'panel_elig.json')); YRS=range(2018,2026)
stats={}  # (stat, part) -> N x 8 (years 2018..2025)
def put(k,y,s): stats.setdefault(k,np.full((len(E),len(YRS)),np.nan))[:,y-2018]=s.reindex(E).values
for y in YRS:
    xs=[]
    for h in ('Jan_Jun','Jul_Dec'):
        x=pd.read_csv(f'{D}EIA930_BALANCE_{y}_{h}.csv',usecols=['Balancing Authority','Data Date','Demand (MW)'],thousands=',',low_memory=False)
        x.columns=['ba','date','d']; x['d']=pd.to_numeric(x.d,errors='coerce'); x=x[x.ba.isin(E)&(x.d>0)]
        x['m']=x.date.str[:2].astype(int); x['h']=h; xs.append(x[['ba','d','m','h']])
    x=pd.concat(xs); g=x.groupby('ba').d
    put(('p10','full'),y,g.quantile(.10)); put(('mean','full'),y,g.mean()); put(('p25','full'),y,g.quantile(.25))
    for h,part in (('Jan_Jun','h1'),('Jul_Dec','h2')):
        gh=x[x.h==h].groupby('ba').d
        put(('p10',part),y,gh.quantile(.10)); put(('mean',part),y,gh.mean()); put(('p25',part),y,gh.quantile(.25))
    sp=x[x.m.isin([3,4,5])].groupby('ba').d.quantile(.10); fa=x[x.m.isin([9,10,11])].groupby('ba').d.quantile(.10)
    sh=x[x.m.isin([3,4,5,9,10,11])].groupby('ba').d.quantile(.10)
    put(('shoulder_p10','full'),y,sh); put(('shoulder_p10','h1'),y,sp); put(('shoulder_p10','h2'),y,fa)
    del x
out={}
for (s,part),a in stats.items():
    g=100*np.log(a[:,1:]/a[:,:-1])          # growth 2019..2025
    out[f'{s}|{part}']=g[:,1:]               # 2020..2025
    out[f'{s}_roll2|{part}']=(g[:,1:]+g[:,:-1])/2
np.savez(O+'eiv_exposures.npz',**out); print(sorted(out), {k:bool(np.isfinite(v).all()) for k,v in out.items()})
