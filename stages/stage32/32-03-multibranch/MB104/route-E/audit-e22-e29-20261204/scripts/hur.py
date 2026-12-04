# independent Hurwitz count: 6 involutions in S_n, product 1, transitive, sum t = 2n-2; weight 1/n!
from fractions import Fraction
from functools import lru_cache
from math import factorial
import itertools, sys
def partitions(n, m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in partitions(n-k,k): yield (k,)+p
# Murnaghan-Nakayama via beta-numbers
def char(lam, mu):
    # lam partition, mu cycle type tuple
    n=sum(lam)
    @lru_cache(None)
    def mn(beta, mu):
        if not mu: return 1
        r=mu[0]; rest=mu[1:]
        s=set(beta); tot=0
        for b in beta:
            if b-r>=0 and (b-r) not in s:
                sign=sum(1 for c in beta if b-r<c<b)
                nb=tuple(sorted((s-{b})|{b-r}, reverse=True))
                tot+=(-1)**sign*mn(nb,rest)
        return tot
    L=len(lam)
    beta=tuple(sorted((lam[i]+L-1-i for i in range(L)),reverse=True))
    return mn(beta,tuple(mu))
def classsize(n,t):
    return factorial(n)//(2**t*factorial(t)*factorial(n-2*t))
def T(n,k=6):
    # returns dict s -> number of k-tuples of involutions, product 1, sum t = s
    # use generating polynomial in x: P_chi(x)=sum_t |C_t| chi(C_t)/chi(1) x^t ; count = (1/n!) sum_chi chi(1)^2 * prod... 
    # #tuples with prod=1 of elements in classes = (1/|G|) sum_chi chi(1)^{2-k} prod (|C_i|chi(C_i))
    res={}
    tot=[Fraction(0)]*(n*k+1)
    for lam in partitions(n):
        d=char(lam,(1,)*n)
        poly=[Fraction(classsize(n,t)*char(lam,(2,)*t+(1,)*(n-2*t)))  for t in range(n//2+1)]
        # poly^k
        cur=[Fraction(1)]
        for _ in range(k):
            new=[Fraction(0)]*(len(cur)+len(poly)-1)
            for i,a in enumerate(cur):
                for j,b in enumerate(poly): new[i+j]+=a*b
            cur=new
        for s,c in enumerate(cur): tot[s]+=c/Fraction(d)**(k-2)
    return [c/factorial(n) for c in tot]
N=int(sys.argv[1])
# EGF: sum_n T_n(x) u^n/n! with T_0=1 ; we need connected coefficient of x^{2n-2}. Work with polynomial in x truncated.
Tn=[None]+[T(n) for n in range(1,N+1)]
# a_n(x)=T_n/n! ; log of 1+sum a_n u^n
from collections import defaultdict
def pmul(a,b):
    r=defaultdict(Fraction)
    for i,x in a.items():
        for j,y in b.items(): r[i+j]+=x*y
    return r
a=[{0:Fraction(1)}]+[{s:c/factorial(n) for s,c in enumerate(Tn[n]) if c} for n in range(1,N+1)]
# connected c_n via n a_n = sum_{k=1}^n k c_k a_{n-k}
c=[None]*(N+1)
for n in range(1,N+1):
    acc=defaultdict(Fraction)
    for s,v in a[n].items(): acc[s]+=n*v
    for k in range(1,n):
        pr=pmul(c[k],a[n-k])
        for s,v in pr.items(): acc[s]-=k*v
    c[n]={s:v/n for s,v in acc.items()}
    print(n, "weighted Hurwitz (sum t=2n-2):", c[n].get(2*n-2,0), flush=True)
