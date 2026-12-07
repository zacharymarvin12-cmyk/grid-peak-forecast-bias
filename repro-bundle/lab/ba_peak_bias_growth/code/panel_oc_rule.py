"""Analytic OC of the panel rule: GO hi<0 & est<=-0.25 ; KILL lo>-0.125 ; else PIVOT (primary only)."""
from scipy.stats import norm
z=1.959964; D=0.25; K=0.125
for se in (0.016,0.0259,0.0518):
    row=[f'SE={se}']
    for b in (0.0,-0.06,-0.125,-0.18,-0.25,-0.35):
        g=norm.cdf((min(-z*se,-D)-b)/se); k=1-norm.cdf((-K+z*se-b)/se)
        row.append(f'b={b:+.3f}: GO {g:.3f} KILL {k:.3f}')
    print(' | '.join(row))
