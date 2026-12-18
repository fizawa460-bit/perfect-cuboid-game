# Independent recompute of n_V(a,r) for n=2m+1, m even:
# genus-0 connected covers of P^1 with branch types
#   inf:(4^{m/2},1), 2:(4^{a/2},2^{m-a},1), -2:(4^{r/2},2^{m-r},1)
# Frobenius character formula (Murnaghan-Nakayama via beta-sets) + connected-component recursion.
import sys
from functools import lru_cache
from math import comb, factorial
from fractions import Fraction
from itertools import product
sys.setrecursionlimit(100000)

def partitions(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for k in range(min(n,maxp),0,-1):
        for rest in partitions(n-k,k): yield (k,)+rest

@lru_cache(maxsize=None)
def chi(nu, rho):
    # nu, rho partitions (tuples, desc). MN rule.
    if not rho: return 1 if not nu else 0
    k=rho[0]; rest=rho[1:]
    L=len(nu)
    beta=[nu[i]+(L-1-i) for i in range(L)]  # distinct, decreasing
    bs=set(beta); tot=0
    for b in beta:
        if b-k>=0 and (b-k) not in bs:
            sgn=sum(1 for c in beta if b-k<c<b)
            nb=sorted([c for c in beta if c!=b]+[b-k],reverse=True)
            L2=len(nb)
            newnu=tuple(x for x in (nb[i]-(L2-1-i) for i in range(L2)) if x>0)
            tot+=(-1)**sgn*chi(newnu,rest)
    return tot

def zsize(rho):
    from collections import Counter
    z=1
    for k,c in Counter(rho).items(): z*=k**c*factorial(c)
    return z

@lru_cache(maxsize=None)
def T(p1,p2,p3):
    n=sum(p1)
    if n==0: return 1
    s=Fraction(0)
    for nu in partitions(n):
        d=chi(nu,(1,)*n) if n>0 else 1
        s+=Fraction(chi(nu,p1)*chi(nu,p2)*chi(nu,p3),d)
    c1=factorial(n)//zsize(p1); c2=factorial(n)//zsize(p2); c3=factorial(n)//zsize(p3)
    v=s*c1*c2*c3/factorial(n)
    assert v.denominator==1
    return int(v)

def subs(p):
    from collections import Counter
    c=Counter(p); keys=sorted(c,reverse=True)
    for mult in product(*[range(c[k]+1) for k in keys]):
        q=[]
        for k,mm in zip(keys,mult): q+= [k]*mm
        yield tuple(q)

def minus(p,q):
    from collections import Counter
    c=Counter(p); c.subtract(Counter(q))
    return tuple(sorted(c.elements(),reverse=True))

@lru_cache(maxsize=None)
def C(p1,p2,p3):
    n=sum(p1); tot=T(p1,p2,p3)
    for q1 in subs(p1):
        k=sum(q1)
        if k==0 or k==n: continue
        for q2 in subs(p2):
            if sum(q2)!=k: continue
            for q3 in subs(p3):
                if sum(q3)!=k: continue
                tot-=comb(n-1,k-1)*C(q1,q2,q3)*T(minus(p1,q1),minus(p2,q2),minus(p3,q3))
    return tot

def nV(n,a):
    m=(n-1)//2; r=m-a
    p1=tuple([4]*(m//2)+[1]); p2=tuple([4]*(a//2)+[2]*(m-a)+[1]); p3=tuple([4]*(r//2)+[2]*(m-r)+[1])
    c=C(p1,p2,p3); assert c%factorial(n)==0
    return c//factorial(n)

if __name__=="__main__":
    for n in map(int,sys.argv[1:]):
        m=(n-1)//2
        print(n,[ (a,nV(n,a)) for a in range(0,m+1,2)],flush=True)
