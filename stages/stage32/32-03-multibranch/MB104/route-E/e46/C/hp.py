import numpy as np, pickle, sys
from solve import refine
from mpmath import mp
f=sys.argv[1]; dps=int(sys.argv[2])
n,prof,ys,sols=pickle.load(open(f,'rb'))
out=[]
for S in sols:
    X0=list(S[0])+list(S[1][3:]) if isinstance(S,tuple) else list(S)
    try: X,r=refine(n,ys,X0,dps=dps)
    except Exception as e: continue
    if r>mp.mpf(10)**(-dps+30): continue
    if any(max(abs(X[j]-Y[j]) for j in range(len(X)))<1e-20 for Y in out): continue
    out.append(X)
print(f,len(out))
pickle.dump((n,prof,ys,out),open(f.replace('.pkl',f'_hp{dps}.pkl'),'wb'))
