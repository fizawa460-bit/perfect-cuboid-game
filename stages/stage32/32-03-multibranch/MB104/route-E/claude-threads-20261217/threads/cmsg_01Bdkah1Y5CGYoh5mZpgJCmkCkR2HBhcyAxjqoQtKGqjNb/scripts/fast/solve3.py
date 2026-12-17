from solve2 import data,ns,rref_solve
from basis2 import B2
import numpy as np
rows=list(range(1,200,4))
keys=[];cur=np.zeros((len(rows),0))
for k in B2:
    t=np.hstack([cur,np.array([[B2[k][n]] for n in rows],float)])
    if np.linalg.matrix_rank(t)>cur.shape[1]: cur=t;keys.append(k)
print('dim',len(keys))
fitn=ns[:len(keys)];val=ns[len(keys):]
inc,rk,A,piv=rref_solve([[B2[k][n] for k in keys] for n in fitn],[data[n] for n in fitn])
print('rank',rk,'incons',inc)
if not inc:
    sol={keys[c]:A[i][-1] for i,c in enumerate(piv)}
    for n in val: print('validate',n,data[n],sum(v*B2[k][n] for k,v in sol.items()))
    print({k:str(v) for k,v in sol.items() if v})
