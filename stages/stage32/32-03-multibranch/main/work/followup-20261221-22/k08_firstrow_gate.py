#!/usr/bin/env python3
"""K08 first-row gate: valuation and leading coefficient of M^p row 0.

Self-contained since 2026-12-21: imports detp/const_pt/t_pt from
k08_series.py in this directory (formerly exec'd /tmp/k08_lead3.py).
Sampling and assertions unchanged; expected output
'first row gate ok 1182 / 1182'.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from k08_series import const_pt, detp, t_pt
import random,math
random.seed(3); ok=0; tot=0
for p in [7,11,13,17,19,23]:
 for trial in range(100):
  r=random.choice([5,6])
  while True:
   cuts=sorted(random.sample(range(1,2*p-2),r-1)); parts=[cuts[0]]+[cuts[i+1]-cuts[i] for i in range(r-2)]+[2*p-2-cuts[-1]]
   if max(parts)<=p-1: break
  a_fin=parts[1:]
  if a_fin[0]+a_fin[-1]>p-2: continue
  others=random.sample(range(2,p),r-4)
  pts=[const_pt(0),const_pt(1)]+[const_pt(x) for x in others]+[t_pt]
  d,M=detp(p,a_fin,pts)
  u0=1; u10=1
  for x,a in zip([1]+others,a_fin[1:-1]): u0=u0*pow((-x)%p,a,p)%p; u10=u10*pow((-x)%p,a-1,p)%p
  v=p-1-(a_fin[0]+a_fin[-1])
  for j in range(r-3):
   e=M[0][j]; tot+=1
   if j>a_fin[0]:
    assert not e.any(),(p,a_fin,j,e); ok+=1; continue
   lead=int(e[v+j])%p
   pred=((-1)**a_fin[-1])*math.comb(a_fin[-1]+a_fin[0]-j,a_fin[0]-j)*pow(u0,p-2,p)*pow(u10,-(p-1),p)%p
   assert lead==pred,(p,a_fin,others,j,lead,pred,e[:v+j+2])
   assert not e[:v+j].any()
   ok+=1
print('first row gate ok',ok,'/',tot)
