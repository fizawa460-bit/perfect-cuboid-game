from solve import *
import itertools
data[77]=17760
ns=sorted(data)
def test(keys,label):
    inc,rk,A,piv=rref_solve([[B[k][n] for k in keys] for n in ns],[data[n] for n in ns])
    print(label,'dim',len(keys),'rank',rk,'incons',inc)
    if not inc and rk==len(keys):
        print({keys[c]:str(A[i][-1]) for i,c in enumerate(piv) if A[i][-1]})
allk=basis(4)
test([k for k in allk if k[3]==0],'no T2')
test([k for k in allk if k[0]==4 or (k[0]==3 and k[4]!='E') ],'w>=3')
test([k for k in allk if k[4]!='E'],'no E2')
test([k for k in allk if k[0] in (4,)],'w=4 only')
import numpy as np
def indep(keys):
    rows=list(range(1,200,4));sel=[];cur=np.zeros((len(rows),0))
    for k in keys:
        t=np.hstack([cur,np.array([[B[k][n]] for n in rows],float)])
        if np.linalg.matrix_rank(t)>cur.shape[1]: cur=t;sel.append(k)
    return sel
test(indep([k for k in B if k[3]==0]),'noT2 proper')
test(indep([k for k in B if k[1]==0]),'noT0 proper')
test(indep(list(B)),'all')
