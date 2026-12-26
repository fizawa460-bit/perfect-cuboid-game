# leaf values vs independent count: enumerate integer points of the problem region in a box, locate their leaf, compare
import sys, pickle, itertools
import numpy as np
from fractions import Fraction as Fr
_src=open('/home/user/s44/audit/aud1.py').read(); exec(_src[:_src.index('random.seed(')])
cert, inst, B = sys.argv[1], sys.argv[2], int(sys.argv[3])
samp=pickle.load(open(cert,'rb')); n=4
G=np.array(list(itertools.product(range(B),repeat=n)),dtype=float)
hits=0; bad=0; eq=0; seen=0
for P,cs,sol in samp:
    A=np.array([[float(Fr(g[i])) for i in range(n)] for g in cs]); b=np.array([float(Fr(g[n])) for g in cs])
    ok=np.all(G@A.T + b >= -1e-9, axis=1)
    idx=np.nonzero(ok)[0]
    if len(idx)==0: continue
    seen+=1
    for k in idx[:2]:
        q=[int(x) for x in G[k]]
        if not all(sum(Fr(g[i])*q[i] for i in range(n))+Fr(g[n])>=0 for g in cs): continue
        v=sum(Fr(c)*(1 if i<0 else q[i])*(1 if j<0 else q[j]) for (i,j),c in P.items())
        ind,indneg=points(inst,q); hits+=1
        if v>ind: bad+=1; print('BAD',q,v,ind)
        elif v==ind: eq+=1
print(cert,'leaves with points',seen,'points',hits,'P>true',bad,'equal',eq)
