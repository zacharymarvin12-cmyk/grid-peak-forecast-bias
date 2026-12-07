"""DEPTH plan, PRE-PERIOD ONLY (2016-2018) noise calibration, POWER_SCREEN.md s8 ('pre-period SDs allowed').
Only residual SDs are saved; no point estimates, no 2019+ forecast (DF) values are read.
(a0) annual mean daily-peak bias of the published forecast after a trailing 60-day hour-of-day median-offset
     correction (days d-61..d-2, cutoff-safe; Cardinal Grid Note 3 'published, corrected'); and of (corrected - published).
(c)  monthly mean daily-peak bias of the published forecast (BA x month two-way FE residual SD)."""
import json, numpy as np, pandas as pd
R='/workspace/lab/ba_peak_bias_growth/'; D=R+'data/'; O=R+'depth/outputs/'
E=json.load(open(R+'outputs/panel_elig.json'))
fr=[]
for y in (2016,2017,2018):
    for h in ('Jan_Jun','Jul_Dec'):
        x=pd.read_csv(f'{D}EIA930_BALANCE_{y}_{h}.csv',usecols=['Balancing Authority','Data Date','Hour Number','Demand Forecast (MW)','Demand (MW)'],thousands=',',low_memory=False)
        x.columns=['ba','date','hr','df','d']
        for c in ('df','d','hr'): x[c]=pd.to_numeric(x[c],errors='coerce')
        fr.append(x[x.ba.isin(E)])
x=pd.concat(fr,ignore_index=True); del fr
x=x[(x.d>0)&(x.df>0)&(x.df<2*x.d)&(x.df>0.5*x.d)].dropna()
x['date']=pd.to_datetime(x.date,format='%m/%d/%Y'); x['e']=x.df/x.d-1
# trailing 60-day median of hourly relative error, per BA x hour, lagged 2 days
x=x.sort_values(['ba','hr','date'])
def trail(g):
    s=g.set_index('date').e
    m=s.rolling('60D',min_periods=30).median().shift(1,freq='2D')  # window ends 2 days before target
    return m.reindex(s.index,method='ffill').values
x['med']=np.concatenate([trail(g) for _,g in x.groupby(['ba','hr'],sort=False)])
x['dfc']=x.df/(1+x.med)
g=x.dropna(subset=['dfc']).groupby(['ba','date']).agg(df=('df','max'),dfc=('dfc','max'),d=('d','max'),n=('d','size'))
g=g[g.n>=20]; g['b']=(g.df-g.d)/g.d*100; g['bc']=(g.dfc-g.d)/g.d*100; g['dd']=g.bc-g.b
g=g.reset_index(); g['y']=g.date.dt.year; g['ym']=g.date.dt.year*100+g.date.dt.month
tw=lambda a:a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
def rsd(col,key):
    M=g.groupby(['ba',key])[col].mean().unstack().reindex(E).dropna(); A=M.values; r=tw(A); n,t=A.shape
    return float(np.sqrt((r**2).sum()/((n-1)*(t-1)))), int(n), int(t)
out={}
for nm,col,key in [('annual_op','b','y'),('annual_corr','bc','y'),('annual_corr_minus_op','dd','y'),('monthly_op','b','ym')]:
    s,n,t=rsd(col,key); out[nm]=dict(sigma=s,n=n,T=t)
json.dump(out,open(O+'pre_calib.json','w'),indent=1); print(json.dumps(out,indent=1))
