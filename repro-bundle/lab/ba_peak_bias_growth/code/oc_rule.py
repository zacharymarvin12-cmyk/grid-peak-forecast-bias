"""Operating characteristics of the draft rule (analytic normal, seed-free).
GO: CI_hi<0 and beta_hat<=-delta ; KILL: CI_lo>-delta ; else PIVOT."""
from scipy.stats import norm
z=1.959964
def probs(beta,se,d):
    # GO region: bhat < min(-z*se, -d) ; KILL region: bhat > -d + z*se
    g=norm.cdf((min(-z*se,-d)-beta)/se); k=1-norm.cdf((-d+z*se-beta)/se)
    return g,k,1-g-k
for d in (0.25,0.40):
  for se in (0.096,0.13,0.169,0.253):
    row=[f'delta={d} SE={se}']
    for b in (0,-d/2,-d,-0.5):
        g,k,p=probs(b,se,d); row.append(f'b={b:+.2f}: GO {g:.2f} KILL {k:.2f} PIV {p:.2f}')
    print(' | '.join(row))
