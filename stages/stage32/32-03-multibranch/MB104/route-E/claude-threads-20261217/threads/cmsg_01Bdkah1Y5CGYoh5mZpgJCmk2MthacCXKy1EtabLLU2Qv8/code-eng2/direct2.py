import sys,pickle
sys.path.insert(0,'/home/user/w11/hk')
from fractions import Fraction as F
exec(open('/home/user/w11/hk/hk2.py').read().split("N=int(sys.argv[1])")[0])
def quots(lam,N=4):
    n=sum(lam); BIG=n+4*N+8
    vals=[(lam[i-1] if i<=len(lam) else 0)-i for i in range(1,BIG+1)]
    res=[]
    for r in range(N):
        S=sorted([ (v-r)//N for v in vals if (v-r)%N==0],reverse=True)
        # S_j = mu_j - j + C (0-indexed j -> j+1); infinite tail -j-1+C ; find C from tail
        k=len(S); C=S[-1]+k  # S[-1] = mu_k - k + C with mu_k=0 (tail) -> C = S[-1]+k
        mu=[S[j]+(j+1)-C for j in range(k)]
        mu=[x for x in mu if x>0]
        res.append((tuple(mu),C))
    return res
def p1(mu): return F(sum(mu))-F(1,24)
def p2(mu): return F(2*sum(x*(x-1)//2 - i*x for i,x in enumerate(mu)))
JM=int(sys.argv[1]); core=tuple(int(c) for c in sys.argv[2]) if sys.argv[2]!='-' else ()
cs=sum(core)
acc={}
U=[]
for j in range(JM+1):
    n=4*j+cs
    tot0=F(0); d={}
    for lam in parts(n):
        co,_=core_sign(lam,4)
        if co!=core: continue
        _,s2=core_sign(lam,2); c,Ho,H4=stats(lam)
        w=F(s2*Ho,H4*H4)
        qs=quots(lam)
        tot0+=w
        for r in range(4):
            for s in range(4):
                d[(2,1,r,s)]=d.get((2,1,r,s),0)+w*p2(qs[r][0])*p1(qs[s][0])
                d[(1,1,r,s)]=d.get((1,1,r,s),0)+w*p1(qs[r][0])*p1(qs[s][0])
        if j==0: print("charges",[q[1] for q in qs])
    U.append(tot0)
    for k,v in d.items(): acc.setdefault(k,[]).append(v)
# normalize by U_empty
Ue=[F(1),F(1,4),F(13,32),F(55,128),F(1235,2048),F(4615,8192),F(55801,65536),F(200343,262144)]
def div(a):
    out=[]
    for n in range(len(a)):
        out.append(a[n]-sum(Ue[k]*out[n-k] for k in range(1,n+1)))
    return out
res={k:div(v) for k,v in acc.items()}
pickle.dump(res,open('direct_%s.pkl'%(sys.argv[2]),'wb'))
for k in [(1,1,0,0),(1,1,0,1),(2,1,0,0),(2,1,1,2)]: print(k,[str(x) for x in res[k]])
