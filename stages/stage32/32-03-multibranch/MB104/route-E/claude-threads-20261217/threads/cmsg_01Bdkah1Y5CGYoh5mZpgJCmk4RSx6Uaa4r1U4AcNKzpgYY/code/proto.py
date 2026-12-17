# direct hook sums for s_neg: S = H/U - (V/U)(B'/U); determine orientation signs of L by matching known s_neg
from fractions import Fraction as F
import sys
DM=int(sys.argv[1])
def parts(n, mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def data(lam):
    n=len(lam); NB=4*((n+3)//4)+4
    beta=[ (lam[i] if i<n else 0)+NB-1-i for i in range(NB)]
    bs=set(beta); mx=max(beta)
    # hooks
    ho=1;h4=1;
    gaps=[g for g in range(mx) if g not in bs]
    for x in beta:
        for g in gaps:
            if g<x:
                h=x-g
                if h%2: ho*=h
                elif h%4==0: h4*=h
    # 4-core size via runner counts
    cnt=[sum(1 for x in beta if x%4==r) for r in range(4)]
    # sgn2 by sliding
    b=[0]*(mx+1)
    for x in beta: b[x]=1
    sg=1; moved=True
    while moved:
        moved=False
        for x in range(2,mx+1):
            if b[x] and not b[x-2]:
                if b[x-1]: sg=-sg
                b[x]=0;b[x-2]=1;moved=True
    # 2-quotient sizes
    nu=[]
    for r in range(2):
        lev=sorted(x//2 for x in beta if x%2==r)
        nu.append(sum(lev)-sum(range(len(lev))))
    c=sum(j-i for i,l in enumerate(lam) for j in range(l))
    # 4-core
    b4=[0]*(mx+1)
    for x in beta: b4[x]=1
    moved=True
    while moved:
        moved=False
        for x in range(4,mx+1):
            if b4[x] and not b4[x-4]: b4[x]=0;b4[x-4]=1;moved=True
    core=tuple(sorted([x-(NB-1-i) for i,x in enumerate(sorted([y for y in range(mx+1) if b4[y]],reverse=True))],reverse=True))
    core=tuple(v for v in core if v>0)
    return ho,h4,sg,nu,c,core
U=[F(0)]*(DM+1);V=[F(0)]*(DM+1);H=[F(0)]*(DM+1);B=[F(0)]*(DM+1)
for d in range(DM+1):
    for lam in parts(d):
        ho,h4,sg,nu,c,core=data(lam)
        w=F(sg*ho,h4*h4); L=nu[0]-nu[1]
        if core==(): U[d]+=w; B[d]+=w*c*L
        elif core==(1,): V[d]+=w; H[d]+=w*c*L/3
def inv(a):
    r=[F(0)]*(DM+1); r[0]=1/a[0]
    for n in range(1,DM+1): r[n]=-sum(a[k]*r[n-k] for k in range(1,n+1))/a[0]
    return r
def mul(a,b): return [sum(a[k]*b[n-k] for k in range(n+1)) for n in range(DM+1)]
Ui=inv(U); Hc=mul(H,Ui); Vc=mul(V,Ui); Bc=mul(B,Ui)
known={5:8,9:64,13:200,17:480,21:896,25:1568,29:2504,33:3520,37:5320,41:7200}
def sig(n): return sum(e for e in range(1,n+1) if n%e==0)
def r(k): return sum((1 if e%4==1 else -1 if e%4==3 else 0) for e in range(1,k+1) if k%e==0)
for s1 in (1,-1):
  for s0 in (1,-1):
    VB=mul(Vc,Bc)
    S=[s1*Hc[n]-s0*VB[n] for n in range(DM+1)]
    ok=all(S[d]==known[d] for d in known if d<=DM)
    print("s1",s1,"s0",s0,"match",ok,[S[d] for d in range(5,DM+1,4)])
print("formula",[8*sum(n*sig(n)*r(d-4*n) for n in range(1,(d-1)//4+1)) for d in range(5,DM+1,4)])
print("Vc=sum r(k)x^k?",all(Vc[k]==(r(k) if k%4==1 else 0) for k in range(1,DM+1)))
print("Bc",[Bc[n] for n in range(0,DM+1,4)])
