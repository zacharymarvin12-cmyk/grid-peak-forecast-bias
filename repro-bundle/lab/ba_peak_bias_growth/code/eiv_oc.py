"""Amendment 2 OC (OUTCOME-BLIND, synthetic Y). DGP as eiv_screen.py: S drawn from its Gaussian conditional
on the REAL roll2 halves; Y = beta*S + e (2016-18 calibrated noise). Evaluates decide_v2 with the primary and
the guards computable from exposure-only arrays: D1, D2, D5, D6, D7a, D7b. D3/D4/D8 are set to the primary's
value (ASSUMPTION: neutral), so this OC is an upper bound on P(GO)/P(KILL). Seed 20261116."""
import sys, json, numpy as np
R='/workspace/lab/ba_peak_bias_growth/'; sys.path.insert(0,R+'code')
from panel_lib import fe_iv, fe_iv_avg, twoway_demean as tw
from decide import decide_v2
A=np.load(R+'outputs/eiv_exposures.npz'); r=json.load(open(R+'outputs/panel_screen_inputs.json')); E=json.load(open(R+'outputs/panel_elig.json'))
E1,E2,S1,S2=A['p10_roll2|h1'],A['p10_roll2|h2'],A['p10|h1'],A['p10|h2']; N,T=E1.shape; dof=(N-1)*(T-1)
w1,w2=tw(E1),tw(E2); v1,v2,c=(w1**2).sum()/dof,(w2**2).sum()/dof,(w1*w2).sum()/dof
k=np.array([c,c])@np.linalg.inv(np.array([[v1,c],[c,v2]])); cv=max(c-k@np.array([c,c]),0)
lev=np.sqrt((tw((E1+E2)/2)**2).mean(1)); lev/=np.sqrt((lev**2).mean())
k1=[i for i,b in enumerate(E) if b not in ('WALC','AECI','SC')]; k6=[i for i,b in enumerate(E) if b not in ('DOPD','SC','WALC')]
rng=np.random.default_rng(20261116); REPS,B=120,200
def ci(fn,arrs):
    est=fn(*arrs); d=[]; n=arrs[0].shape[0]
    for _ in range(B):
        i=rng.integers(0,n,n); d.append(fn(*[x[i] for x in arrs]))
    lo,hi=np.percentile(d,[2.5,97.5]); return (est,lo,hi)
avg=lambda a,b,y: fe_iv_avg(a,b,y)
out={}
for sn,(s,rho,het) in {'main':(r['pre_sigma_twfe'],0.0,False),'cons':(r['pre_sigma_upper95'],0.5,True)}.items():
    for beta in (0.0,-0.125,-0.25,-0.35):
        cp={'GO':0,'KILL':0,'PIVOT':0,'NOT_EVALUABLE':0}; cf=dict(cp)
        for rep in range(REPS):
            S=k[0]*E1+k[1]*E2+np.sqrt(cv)*rng.normal(0,1,(N,T))
            e=np.empty((N,T)); e[:,0]=rng.normal(0,1,N)
            for t in range(1,T): e[:,t]=rho*e[:,t-1]+np.sqrt(1-rho**2)*rng.normal(0,1,N)
            Y=beta*S+e*s*(lev[:,None] if het else 1)
            p=ci(avg,[E1,E2,Y])
            ch={'D1_drop_top3_leverage':ci(avg,[E1[k1],E2[k1],Y[k1]]),'D2_drop_2020_2021':ci(avg,[E1[:,2:],E2[:,2:],Y[:,2:]]),
                'D5_single_year_iv':ci(avg,[S1,S2,Y]),'D6_drop_boundary_flagged':ci(avg,[E1[k6],E2[k6],Y[k6]]),
                'D7a_iv_h2_by_h1':ci(lambda a,b,y:fe_iv(a,b,y),[E1,E2,Y]),'D7b_iv_h1_by_h2':ci(lambda a,b,y:fe_iv(b,a,y),[E1,E2,Y]),
                'D3_weather_covariate':p,'D4_trough_mechanism':p,'D8_lagged_exposure':p}
            cp[decide_v2(p,{k_:p for k_ in ch},N,69.7)[0]]+=1; cf[decide_v2(p,ch,N,69.7)[0]]+=1
        out[f'{sn}|beta={beta}']={'primary_only':{k_:v/REPS for k_,v in cp.items()},'with_guards':{k_:v/REPS for k_,v in cf.items()}}
        print(sn,beta,out[f'{sn}|beta={beta}'],flush=True)
json.dump(out,open(R+'outputs/eiv_oc.json','w'),indent=1)
