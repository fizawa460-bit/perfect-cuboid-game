# Frobenius sum with characters from Murnaghan-Nakayama (independent of hook-formula shortcut)
import sys, math
from fractions import Fraction
from functools import lru_cache
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
@lru_cache(None)
def chi(lam,mu):
    if not mu: return 1 if sum(lam)==0 else 0
    k=mu[0]; rest=mu[1:]
    L=len(lam); beta=[lam[i]+L-1-i for i in range(L)]; bs=set(beta); s=0
    for b in beta:
        if b-k>=0 and (b-k) not in bs:
            sg=(-1)**sum(1 for c in beta if b-k<c<b)
            nb=sorted([c for c in beta if c!=b]+[b-k],reverse=True)
            nl=tuple(x for x in (nb[i]-(L-1-i) for i in range(L)) if x>0)
            s+=sg*chi(nl,rest)
    return s
def classsize(mu,n):
    z=1
    from collections import Counter
    for k,c in Counter(mu).items(): z*=k**c*math.factorial(c)
    return Fraction(math.factorial(n),z)
def hooks(lam):
    conj=[sum(1 for x in lam if x>j) for j in range(lam[0])] if lam else []
    H=1
    for i,li in enumerate(lam):
        for j in range(li): H*=li-j+conj[j]-i-1
    return H
def frob(d,profiles):
    tot=Fraction(0)
    for lam in parts(d):
        H=hooks(lam); dim=math.factorial(d)//H
        pr=Fraction(1,H*H)
        for mu in profiles:
            c=chi(lam,mu)
            if c==0: pr=0;break
            pr*=classsize(mu,d)*c/dim
        tot+=pr
    return tot
d=int(sys.argv[1])
if d%4==3:
    m=(d-1)//2;j=(m-1)//2
    o=tuple([2]*m+[1]);t=tuple([2]+[1]*(d-2));T=tuple(sorted([4]*j+[2,1],reverse=True))
    print("Psi",d,frob(d,[o,t,T,T]))
elif d%4==2:
    n=d//2; j=(d-2)//4
    o=tuple([2]*n);t=tuple([2]+[1]*(d-2));T=tuple(sorted([4]*j+[2],reverse=True))
    print("PsiB",d,frob(d,[o,t,T,T]))
elif d%4==1:
    m=(d-1)//2;j=(d-1)//4
    o=tuple([2]*m+[1]);T=tuple([4]*j+[1])
    print("V",d,frob(d,[o,T,T]))
else:
    o=tuple([2]*(d//2));T=tuple([4]*(d//4))
    print("U",d,frob(d,[o,T,T]))
