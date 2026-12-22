import sys
sys.path.insert(0,'/home/user/w11/a2c')
sys.argv=[sys.argv[0],'2305843009213693951']
from fractions import Fraction as F
from math import factorial
import fast61 as f
def quots(lam,N=2):
    n=sum(lam);BIG=n+4*N+8
    vals=[(lam[i-1] if i<=len(lam) else 0)-i for i in range(1,BIG+1)]
    res=[]
    for r in range(N):
        S=sorted([(v-r)//N for v in vals if (v-r)%N==0],reverse=True)
        k=len(S);C=S[-1]+k
        mu=[S[j]+(j+1)-C for j in range(k)]
        res.append((tuple(x for x in mu if x>0),C))
    return res
def p1(mu): return F(sum(mu))-F(1,24)
def p2(mu): return F(2*sum(x*(x-1)//2-i*x for i,x in enumerate(mu)))
def w(lam):
    d=sum(lam);m=(d-1)//2;o=f.typ(d,m)
    ch=f.chi(lam,o);dm=f.dim(lam);cs=f.csize(d,o)
    return F((cs*ch)**4,dm*dm*factorial(d)**2)
NM=int(sys.argv[2]) if len(sys.argv)>2 else 5
rows={}
for n in range(NM+1):
    d=2*n+1
    for lam in f.parts(d):
        if f.core2(lam)!=2: continue
        q=quots(lam)
        rows.setdefault(n,[]).append((w(lam),q))
print('charges',[x[1] for x in rows[0][0][1]])
def br(fun):
    num=[sum(wt*fun(q) for wt,q in rows[n]) for n in range(NM+1)]
    den=[sum(wt for wt,q in rows[n]) for n in range(NM+1)]
    # series division num/den
    out=[]
    for k in range(NM+1):
        out.append((num[k]-sum(den[j]*out[k-j] for j in range(1,k+1)))/den[0])
    return out
import pickle
res={}
for r in range(2):
    res[('p1',r)]=br(lambda q:p1(q[r][0]))
    res[('p2',r)]=br(lambda q:p2(q[r][0]))
    for s_ in range(2):
        res[('p2p2',r,s_)]=br(lambda q:p2(q[r][0])*p2(q[s_][0]))
res['p2p2p1']=br(lambda q:p2(q[0][0])*p2(q[1][0])*p1(q[0][0]))
res['p2^4']=br(lambda q:p2(q[0][0])*p2(q[1][0])*p2(q[0][0])*p2(q[1][0]))
for k,v in res.items(): print(k,[str(x) for x in v])
pickle.dump(res,open('direct.pkl','wb'))
