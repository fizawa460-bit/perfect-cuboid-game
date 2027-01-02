# Sharpness of the threshold 2n+1 in (N_n)': find layers S_t (certified data) such that some V4-class
# {b, b'} has no double points (all 2n points over b,b' simple) and some gamma in Stab_A(t) \ V4 fixes
# that class setwise.  Then h = gamma o f is in S_t, h != delta o f for every delta in V4, yet with mu = id
# all 2n odd points of the class match with the same delta.  (pure combinatorics + existence of the layer)
import sys, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_samelayer')
from samelayer import OCT, stab
from load2 import load_m
CLS=[(0,1),(2,3),(4,5)]
V4=[p for p in OCT if all({p[a],p[b]}=={a,b} for a,b in CLS)]
assert len(V4)==4
for m in (3,4,5,6):
    layers,_=load_m(m,OCT); hits=[]
    for tt,L in layers.items():
        for j,(a,b) in enumerate(CLS):
            if any(x!=1 for x in tt[a]+tt[b]): continue
            gs=[p for p in stab(tt) if p not in V4 and {p[a],p[b]}=={a,b}]
            if gs: hits.append((tt,j,len(L),gs[0]))
    print(f'n={m}: {len(hits)} layer/class hits')
    for h in hits[:6]: print('   ',h)
