import sys, math, functools, itertools
from collections import Counter
sys.setrecursionlimit(10000)
def partitions(n, m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in partitions(n-k,k): yield (k,)+p
@functools.lru_cache(None)
def chi(beta, mu):
    # beta: sorted tuple of bead positions (distinct), mu: tuple of parts (descending)
    if not mu: return 1
    r=mu[0]; rest=mu[1:]; s=set(beta); tot=0
    for x in beta:
        y=x-r
        if y>=0 and y not in s:
            sign=(-1)**sum(1 for z in beta if y<z<x)
            nb=tuple(sorted((s-{x})|{y}))
            tot+=sign*chi(nb,rest)
    return tot
def betaset(lam):
    k=len(lam); return tuple(sorted(lam[i]+(k-1-i) for i in range(k)))
def classsize(mu):
    n=sum(mu); c=Counter(mu); d=1
    for k,m in c.items(): d*=k**m*math.factorial(m)
    return math.factorial(n)//d
@functools.lru_cache(None)
def chars(n, mu):
    return {lam: chi(betaset(lam), mu) for lam in partitions(n)}
def ctype(parts): return tuple(sorted([p for p in parts if p>0],reverse=True))
@functools.lru_cache(None)
def totA(nu, t):
    N=sum(nu); phi=N%2; res=0
    if N==0: return 1 if t==0 else 0
    chn=chars(N,nu); dim=chars(N,(1,)*N)
    for t1 in range(t+1):
        t2=t-t1; j1=(N-phi-4*t1); j2=(N-phi-4*t2)
        if j1<0 or j2<0: continue
        C1=ctype([4]*t1+[2]*(j1//2)+[1]*phi); C2=ctype([4]*t2+[2]*(j2//2)+[1]*phi)
        c1=chars(N,C1); c2=chars(N,C2)
        s=sum(__import__('fractions').Fraction(c1[l]*c2[l]*chn[l],dim[l]) for l in dim)
        res+=s*classsize(C1)*classsize(C2)/math.factorial(N)
    return res
@functools.lru_cache(None)
def totD(nu, t):
    N=sum(nu); phi=N%2
    if N==0: return 1 if t==0 else 0
    if 2*t>N: return 0
    from fractions import Fraction
    chn=chars(N,nu); dim=chars(N,(1,)*N)
    X=ctype([2]*((N-phi)//2)+[1]*phi); Y=ctype([2]*t+[1]*(N-2*t))
    cx=chars(N,X); cy=chars(N,Y)
    s=sum(Fraction(cx[l]**2*cy[l]*chn[l],dim[l]**2) for l in dim)
    return s*classsize(X)**2*classsize(Y)/math.factorial(N)
def conn(tot, nu, t):
    nu=tuple(nu)
    @functools.lru_cache(None)
    def C(S, t):  # S: tuple of indices
        sub=ctype([nu[i] for i in S])
        val=tot(sub,t)
        first=S[0]; others=S[1:]
        for r in range(0,len(others)):
            for comb in itertools.combinations(others,r):
                B=(first,)+comb; Rest=tuple(i for i in others if i not in comb)
                nB=sum(nu[i] for i in B); nR=sum(nu[i] for i in Rest)
                if nB%2+nR%2!=(nB+nR)%2: continue
                for tb in range(t+1):
                    cb=C(B,tb)
                    if cb: val-=cb*tot(ctype([nu[i] for i in Rest]),t-tb)
        return val
    return C(tuple(range(len(nu))),t)
if __name__=="__main__":
    nu=tuple(int(x) for x in sys.argv[1:]); f=len(nu); t=f-2+sum(nu)%2
    a=conn(totA,nu,t); d=conn(totD,nu,t)
    print(nu,"t",t,"A",a,"D",d, "OK" if a<=d else "VIOLATION")
