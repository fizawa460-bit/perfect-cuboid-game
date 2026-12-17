# pointwise check: chi^lam(2^k,1^j) via domino removals (MN) vs sgn2*k!*2^(k+1)... formula with L=|nu0|-|nu1|
from functools import lru_cache
from fractions import Fraction as F
from proto_lib import data, parts
@lru_cache(None)
def chi(lam,k,j):
    # character at (2^k,1^j), |lam|=2k+j
    if k==0:
        # f^lam
        from math import factorial
        n=sum(lam); h=1
        conj=[sum(1 for l in lam if l>c) for c in range(lam[0])] if lam else []
        for i,l in enumerate(lam):
            for c in range(l): h*=(l-c-1)+(conj[c]-i-1)+1
        return factorial(n)//h
    # remove a domino (border strip of size 2) from lam
    n=len(lam); tot=0
    L=list(lam)
    for i in range(n):
        # horizontal domino in row i
        if L[i]>=2 and (i+1>=n or L[i+1]<=L[i]-2):
            M=L[:]; M[i]-=2; tot+=chi(tuple(x for x in M if x),k-1,j)
        # vertical domino rows i,i+1
        if i+1<n and L[i]==L[i+1] and (i+2>=n or L[i+2]<L[i+1]):
            M=L[:]; M[i]-=1; M[i+1]-=1; tot-=chi(tuple(x for x in M if x),k-1,j)
    return tot
bad=0;cnt=0
for d in range(2,19):
    for lam in parts(d):
        ho,h4,sg,nu,c,core=data(lam)
        if core==(1,) and d>=3:
            m=(d-1)//2; ch=chi(lam,m-1,3)
            # predicted: sg*(m-1)!*2^m*L/H2 with H2=prod even hooks
            from math import factorial,prod
            H=1
            # total hook product
            conj=[sum(1 for l in lam if l>cc) for cc in range(lam[0])]
            H2=1
            for i,l in enumerate(lam):
                for cc in range(l):
                    h=(l-cc-1)+(conj[cc]-i-1)+1
                    if h%2==0: H2*=h
            pred=F(sg*factorial(m-1)*2**m*(nu[0]-nu[1]),H2)
            cnt+=1
            if pred!=ch: bad+=1
        if core==() and d>=4 and d%4==0:
            k=d//2; ch=chi(lam,k-1,2)
            from math import factorial
            conj=[sum(1 for l in lam if l>cc) for cc in range(lam[0])]
            H2=1
            for i,l in enumerate(lam):
                for cc in range(l):
                    h=(l-cc-1)+(conj[cc]-i-1)+1
                    if h%2==0: H2*=h
            pred=F(sg*factorial(k-1)*2**k*(nu[0]-nu[1]),H2)
            cnt+=1
            if pred!=-ch and pred!=ch: bad+=1
            if pred==ch and nu[0]!=nu[1]: print("core0 sign +",lam); break
print("checked",cnt,"bad",bad)
