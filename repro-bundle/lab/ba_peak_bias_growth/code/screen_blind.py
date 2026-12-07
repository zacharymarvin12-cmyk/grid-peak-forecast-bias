"""Outcome-blind screen inputs for the BA peak-bias vs structural-growth bet.
Saves ONLY: eligibility counts, exposure X (allowed: predictor), its concentration,
and a PRE-PERIOD (2016->2018) SD of the outcome-type change, used only to size SE.
No 2019 or 2025-26 bias value is computed. Seed 20261116."""
import sys, glob, json, numpy as np, pandas as pd
D='/workspace/lab/ba_peak_bias_growth/data/'
COLS=['Balancing Authority','Data Date','Demand Forecast (MW)','Demand (MW)']
def load(files):
    out=[]
    for f in files:
        x=pd.read_csv(D+f,usecols=COLS,thousands=',',low_memory=False)
        x.columns=['ba','date','df','d']; x['date']=pd.to_datetime(x['date'],format='%m/%d/%Y')
        for c in ['df','d']: x[c]=pd.to_numeric(x[c],errors='coerce')
        out.append(x)
    return pd.concat(out,ignore_index=True)
def plaus(x):  # plausibility: positive values, df within 0.5x-2x of d (pre-registered-style data rule)
    ok=(x.d>0)&(x.df>0)&(x.df<2*x.d)&(x.df>0.5*x.d); return x[ok]
win={'pre':['EIA930_BALANCE_2019_Jan_Jun.csv','EIA930_BALANCE_2019_Jul_Dec.csv'],
     'post':['EIA930_BALANCE_2025_Jul_Dec.csv','EIA930_BALANCE_2026_Jan_Jun.csv']}
res={}
cov={}
P10={}
for w,fs in win.items():
    x=load(fs); n_h=x.groupby('ba').size()
    both=x.dropna(subset=['df','d']); both=plaus(both)
    cov[w]=(both.groupby('ba').size()/n_h).fillna(0)
    dd=x.dropna(subset=['d']); dd=dd[dd.d>0]
    P10[w]=dd.groupby('ba').d.quantile(0.10)   # exposure only (demand level), not the outcome
    del x,both,dd
bas=sorted(set(cov['pre'].index)|set(cov['post'].index))
c=pd.DataFrame({'cov_pre':cov['pre'],'cov_post':cov['post']}).reindex(bas).fillna(0)
elig=c[(c.cov_pre>=0.8)&(c.cov_post>=0.8)].index.tolist()
YRS=6.5  # 2019 midpoint -> 2025-07..2026-06 midpoint
X=(np.log(P10['post'][elig]/P10['pre'][elig])/YRS*100)  # %/yr annualised base-load growth
res['n_ba_files']=len(bas); res['n_eligible']=len(elig); res['eligible']=elig
res['X_mean']=float(X.mean()); res['X_sd']=float(X.std(ddof=1)); res['X_quantiles']=X.quantile([0,.1,.5,.9,1]).round(3).to_dict()
res['X_top']=X.sort_values().round(2).to_dict()
# PRE-PERIOD sigma calibration: 2016 vs 2018 change in mean daily-peak relative bias (never 2019+)
def peakbias(files):
    x=plaus(load(files).dropna(subset=['df','d']))
    g=x.groupby(['ba','date']).agg(df=('df','max'),d=('d','max'),n=('d','size'))
    g=g[g.n>=20]; g['b']=(g.df-g.d)/g.d*100
    return g.groupby('ba').b.mean()
b16=peakbias(['EIA930_BALANCE_2016_Jan_Jun.csv','EIA930_BALANCE_2016_Jul_Dec.csv'])
b18=peakbias(['EIA930_BALANCE_2018_Jan_Jun.csv','EIA930_BALANCE_2018_Jul_Dec.csv'])
common=[b for b in elig if b in b16.index and b in b18.index]
dlt=(b18[common]-b16[common])
res['pre_n']=len(common); res['pre_sd_change_2yr']=float(dlt.std(ddof=1))
med=np.median(dlt); mad=np.median(np.abs(dlt-med))*1.4826
res['pre_robust_sd_change_2yr']=float(mad)
res['pre_abs_change_top_share']=float(np.sort(np.abs(dlt-dlt.mean()))[::-1][0]**2/np.sum((dlt-dlt.mean())**2))
json.dump(res,open('/workspace/lab/ba_peak_bias_growth/outputs/screen_inputs.json','w'),indent=1,default=float)
print({k:v for k,v in res.items() if k not in('eligible','X_top')})
