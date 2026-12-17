import pickle,numpy as np
from decimal import Decimal as D, getcontext
getcontext().prec=50
INV=pickle.load(open('inv0211.pkl','rb')); lab=pickle.load(open('layer0211.pkl','rb'))
names=list(INV)
def la(v):
    a=D(v[0]);b=D(v[1]); return float(((a*a+b*b).ln())/2)
def ar(v):
    import math; return math.atan2(float(D(v[1])),float(D(v[0])))
M=np.array([[la(INV[n][k]) for n in names] for k in range(40)])
for L in (8,32):
    idx=[k for k in range(40) if lab[k]==L]
    A=M[idx]; A=A-A.mean(0)
    s=np.linalg.svd(A,compute_uv=False)
    print(L,'rank',np.sum(s>1e-8*s[0]),'of',len(names),'sing min',s[-3:])
import math
from fractions import Fraction as Fr
P=np.array([[ar(INV[n][k]) for n in names] for k in range(40)])
for L in (32,8):
    idx=[k for k in range(40) if lab[k]==L]
    A=M[idx]-M[idx].mean(0)
    u,s,vt=np.linalg.svd(A); r=np.sum(s>1e-8*s[0]); N=vt[r:]
    # reduce null basis to rational via rref
    import itertools
    Nr=N.copy()
    # Gaussian elimination to rref on columns
    piv=[]; R=Nr.copy(); row=0
    for c in range(R.shape[1]):
        if row>=R.shape[0]: break
        p=np.argmax(abs(R[row:,c]))+row
        if abs(R[p,c])<1e-9: continue
        R[[row,p]]=R[[p,row]]; R[row]/=R[row,c]
        for j in range(R.shape[0]):
            if j!=row: R[j]-=R[j,c]*R[row]
        piv.append(c); row+=1
    print('layer',L,'null dim',R.shape[0])
    for v in R:
        fr=[Fr(x).limit_denominator(60) for x in v]
        nz={names[i]:fr[i] for i in range(len(fr)) if fr[i]!=0}
        # arg of g on legs
        ph=[sum(float(fr[i])*P[k][i] for i in range(len(fr))) for k in idx]
        lv=[sum(float(fr[i])*M[k][i] for i in range(len(fr))) for k in idx]
        ph=[((x-ph[0])/(2*math.pi))%1 for x in ph]
        print(nz,'|g| spread',max(lv)-min(lv),'arg/2pi',sorted(set(round(x,6) for x in ph))[:12])
