"""Amendment-2 screen, step 2 (OUTCOME-BLIND). Synthetic Y only; real exposures X; noise calibrated on 2016-18.
Model (ASSUMPTION): halves E_h = S + u_h with u1,u2 independent; Y = beta*S + e.  S is drawn from its
Gaussian conditional given the REAL (E1,E2), so the real leverage structure is kept.
Estimators: OLS on full-year E (reading = attenuated), split-half IV average (E2|E1 and E1|E2).
Rule: GO hi<0 & est<=-0.25; KILL lo>-0.125. Seed 20261116."""
import json, sys, numpy as np
O='/workspace/lab/ba_peak_bias_growth/outputs/'
A=np.load(O+'eiv_exposures.npz'); r=json.load(open(O+'panel_screen_inputs.json'))
tw=lambda a:a-a.mean(1,keepdims=True)-a.mean(0,keepdims=True)+a.mean()
N,T=46,6; dof=(N-1)*(T-1)
def ols(x,y): xw=tw(x); return (xw*tw(y)).sum()/(xw*xw).sum()
def iv(z,x,y): zw=tw(z); return (zw*tw(y)).sum()/(zw*tw(x)).sum()
def ivavg(e1,e2,y): return 0.5*(iv(e1,e2,y)+iv(e2,e1,y))
def first_stage(z,x):
    zw,xw=tw(z),tw(x); b=(zw*xw).sum()/(zw*zw).sum(); res=xw-b*zw
    v=(res**2).sum()/(dof-1)/(zw*zw).sum()
    vc=((zw*res).sum(1)**2).sum()/(zw*zw).sum()**2*N/(N-1)
    return b**2/v, b**2/vc
fams=['p10','p25','mean','shoulder_p10','p10_roll2','p25_roll2','mean_roll2','shoulder_p10_roll2']
rng=np.random.default_rng(20261116)
REPS,BOOT=150,200
scen={'main':(r['pre_sigma_twfe'],0.0,False),'cons':(r['pre_sigma_upper95'],0.5,True)}
res={}
for f in fams:
    E1,E2,EF=A[f+'|h1'],A[f+'|h2'],A[f+'|full']
    w1,w2,wf=tw(E1),tw(E2),tw(EF)
    v1,v2=(w1**2).sum()/dof,(w2**2).sum()/dof; c=(w1*w2).sum()/dof
    rr=c/np.sqrt(v1*v2); sb=2*rr/(1+rr)
    F12=first_stage(E1,E2); F21=first_stage(E2,E1)
    out=dict(split_half_r=float(rr),spearman_brown=float(sb),
             F_conv_min=float(min(F12[0],F21[0])),F_cluster_min=float(min(F12[1],F21[1])))
    if c<=0: res[f]=out; continue
    Sig=np.array([[v1,c],[c,v2]]); k=np.array([c,c])@np.linalg.inv(Sig); cv=max(c-k@np.array([c,c]),0)
    vf=(wf**2).sum()/dof; out['lambda_full_expected']=float(((k[0]*w1+k[1]*w2)*wf).sum()/dof/vf)  # cov(S,EF)/var(EF)
    lev=np.sqrt((wf**2).mean(1)); lev=lev/np.sqrt((lev**2).mean())
    for sn,(s,rho,het) in scen.items():
        for beta in (0.0,-0.25):
            est={'ols':[],'iv':[]}; br={'ols':[],'iv':[]}; bsd={'ols':[],'iv':[]}
            for rep in range(REPS):
                S=k[0]*E1+k[1]*E2+np.sqrt(cv)*rng.normal(0,1,(N,T))
                e=np.empty((N,T)); e[:,0]=rng.normal(0,1,N)
                for t in range(1,T): e[:,t]=rho*e[:,t-1]+np.sqrt(1-rho**2)*rng.normal(0,1,N)
                e*=s*(lev[:,None] if het else 1); Y=beta*S+e
                pt={'ols':ols(EF,Y),'iv':ivavg(E1,E2,Y)}; bb={'ols':[],'iv':[]}
                for b in range(BOOT):
                    i=rng.integers(0,N,N); bb['ols'].append(ols(EF[i],Y[i])); bb['iv'].append(ivavg(E1[i],E2[i],Y[i]))
                for m in pt:
                    lo,hi=np.percentile(bb[m],[2.5,97.5]); est[m].append(pt[m]); bsd[m].append(np.std(bb[m]))
                    br[m].append('GO' if (hi<0 and pt[m]<=-0.25) else ('KILL' if lo>-0.125 else 'PIVOT'))
            for m in est:
                key=f'{m}|{sn}|beta={beta}'; a=np.array(est[m])
                out[key]=dict(mean_est=float(a.mean()),median_est=float(np.median(a)),mc_sd=float(a.std()),
                    boot_se_median=float(np.median(bsd[m])),P_GO=br[m].count('GO')/REPS,P_KILL=br[m].count('KILL')/REPS)
    res[f]=out; print(f,json.dumps({kk:(vv if not isinstance(vv,dict) else {a:round(b,3) for a,b in vv.items()}) for kk,vv in out.items()}),flush=True)
json.dump(res,open(O+'eiv_screen.json','w'),indent=1)
