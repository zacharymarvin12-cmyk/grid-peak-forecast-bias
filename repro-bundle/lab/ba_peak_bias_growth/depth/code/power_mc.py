"""DEPTH plan, OUTCOME-BLIND power Monte Carlo for extensions (a0),(b),(c). Inputs: exposure arrays only (Demand-derived)
+ pre-period (2016-18) residual SDs + the primary's published CI half-width (used only to calibrate k, POWER_SCREEN s8).
No 2019+ forecast/bias value is read. Seed 20261116."""
import json, numpy as np, pandas as pd
from scipy.stats import chi2
R='/workspace/lab/ba_peak_bias_growth/'; O=R+'depth/outputs/'; rng=np.random.default_rng(20261116)
E=json.load(open(R+'outputs/panel_elig.json')); pc=json.load(open(O+'pre_calib.json'))
def up95(s,n,t): dof=(n-1)*(t-1); return s*np.sqrt(dof/chi2.ppf(0.025,dof))
tw=lambda a:a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
def iv_avg(y,a,b): return 0.5*((a*y).sum()/(a*b).sum()+(b*y).sum()/(b*a).sum())
def mc_panel(A,B,sig,reps=4000):
    a,b=tw(A),tw(B); return float(np.std([iv_avg(tw(rng.normal(0,sig,A.shape)),a,b) for _ in range(reps)]))
Z=np.load(R+'outputs/eiv_exposures.npz'); A,B=Z['p10_roll2|h1'],Z['p10_roll2|h2']
out={}
# calibration k: primary realized SE (published CI [-0.557,-0.136]) vs MC SE at pre-period sigma
se_prim_real=(0.557-0.136)/3.92; se_prim_mc=mc_panel(A,B,pc['annual_op']['sigma'])
k=se_prim_real/se_prim_mc; out['calib']=dict(se_primary_published=se_prim_real,se_primary_mc=se_prim_mc,k=k)
# (a0) corrected-forecast slope and difference
for nm in ('annual_corr','annual_corr_minus_op'):
    s=pc[nm]['sigma']; su=up95(s,pc[nm]['n'],pc[nm]['T'])
    m=mc_panel(A,B,s); mu=mc_panel(A,B,su)
    out['a0_'+nm]=dict(sigma=s,sigma_up95=su,se_mc=m,se_mc_cons=mu,se_k=m*k,se_k_cons=mu*k)
# (b) 2026 holdout first-difference cross-section, H1=Jan-Jun, H2=Jul-Oct (same windows every year)
D=R+'data/'; fr=[]
for y,h,f in [(y,h,f'{D}EIA930_BALANCE_{y}_{h}.csv') for y in (2023,2024,2025) for h in ('Jan_Jun','Jul_Dec')]+[(2026,'Jan_Jun',D+'EIA930_BALANCE_2026_Jan_Jun.csv'),(2026,'Jul_Dec',R+'depth/data/EIA930_BALANCE_2026_Jul_Dec.csv')]:
    x=pd.read_csv(f,usecols=['Balancing Authority','Data Date','Demand (MW)'],thousands=',',low_memory=False); x.columns=['ba','date','d']
    x['d']=pd.to_numeric(x.d,errors='coerce'); x=x[x.ba.isin(E)&(x.d>0)]; x['m']=x.date.str[:2].astype(int); x=x[x.m<=10]
    x['h']=np.where(x.m<=6,1,2); x['y']=y; fr.append(x[['ba','y','h','d']])
x=pd.concat(fr); P=x.groupby(['ba','y','h']).d.quantile(.10).unstack(['y','h']).reindex(E)
g=lambda y,h:100*np.log(P[(y,h)]/P[(y-1,h)]); r2=lambda y,h:(g(y,h)+g(y-1,h))/2
dA=(r2(2026,1)-r2(2025,1)).values; dB=(r2(2026,2)-r2(2025,2)).values; ok=np.isfinite(dA)&np.isfinite(dB); dA,dB=dA[ok],dB[ok]
ca,cb=dA-dA.mean(),dB-dB.mean()
def Fcs(z,xx):
    bb=(z*xx).sum()/(z*z).sum(); r=xx-bb*z; return float(bb*bb/(((z*r)**2).sum()/(z*z).sum()**2))
s=pc['annual_op']['sigma']*np.sqrt(2*12/10); su=up95(pc['annual_op']['sigma'],45,3)*np.sqrt(2*12/10)
def mc_cs(sig,reps=4000): return float(np.std([iv_avg((lambda e:e-e.mean())(rng.normal(0,sig,ca.size)),ca,cb) for _ in range(reps)]))
seb,sebu=mc_cs(s),mc_cs(su)
np.save(O+'b2026_dE.npy',np.c_[dA,dB])
out['b_2026_holdout']=dict(n=int(ok.sum()),r_halves=float(np.corrcoef(dA,dB)[0,1]),F_robust_min=min(Fcs(ca,cb),Fcs(cb,ca)),
    sd_dE_H1=float(dA.std(ddof=1)),sd_dE_H2=float(dB.std(ddof=1)),sigma_dY=s,se_mc=seb,se_mc_cons=sebu,se_k=seb*k,se_k_cons=sebu*k)
# (c) monthly distributed lag, odd/even-day split IV, lags 0..6
C=np.load(O+'c_G.npz'); G0,G1=C['G0'],C['G1']; L=6; N,T=G0.shape
lagm=lambda G,kk:G[:,L-kk:T-kk]
X1=[tw(lagm(G1,kk)) for kk in range(L+1)]; X0=[tw(lagm(G0,kk)) for kk in range(L+1)]
M=lambda P,Q:np.array([[(p*q).sum() for q in Q] for p in P])
S01,S10=M(X0,X1),M(X1,X0); I01,I10=np.linalg.inv(S01),np.linalg.inv(S10)
def est(y): 
    v0=np.array([(p*y).sum() for p in X0]); v1=np.array([(p*y).sum() for p in X1]); return 0.5*(I01@v0+I10@v1)
sm=pc['monthly_op']['sigma']; smu=up95(sm,pc['monthly_op']['n'],pc['monthly_op']['T'])
def mc_c(sig,reps=2000):
    bs=np.array([est(tw(rng.normal(0,sig,(N,T-L)))) for _ in range(reps)]); return float(bs[:,0].std()),float(bs[:,1:].sum(1).std())
c0,cL=mc_c(sm); c0u,cLu=mc_c(smu)
lagcorr=float(np.corrcoef(X1[0].ravel(),X1[1].ravel())[0,1])
out['c_monthly_DL']=dict(n_ba=int(N),months=int(T-L),sigma_month=sm,sigma_month_up95=smu,ar1_within_E=lagcorr,
    se_beta0_mc=c0,se_lagsum_mc=cL,se_beta0_mc_cons=c0u,se_lagsum_mc_cons=cLu,
    se_beta0_k=c0*k,se_lagsum_k=cL*k,se_beta0_k_cons=c0u*k,se_lagsum_k_cons=cLu*k)
json.dump(out,open(O+'power_mc.json','w'),indent=1); print(json.dumps(out,indent=1))
