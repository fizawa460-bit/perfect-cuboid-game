# Copy of PR #1976 (reductions/bridge-scripts/needpairs.py), unchanged except this line. Used by classify2.py.
# Which pairs of degree-n layers can be the two legs of a solution of rows 3-6 ((a,a), a=n)?
# Layer type t = (k_0,k_inf,k_1,k_-1,k_i,k_-i): number of double points over each point of B.
# o_chi(t) = odd points over the label pair chi = 2n - 2(k_x+k_y).
# A pair (t1,t2) is admissible for a row type if some configuration of Omega (the 4 odd-locus points)
# of that row type gives o(t1)-o(t2) and nonnegative matched counts j_chi on both sides.
import sys, itertools
from collections import defaultdict
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','audits','audit2-scripts'))
from hurw_ind import Ncon
from math import factorial
PAIRS=[(0,1),(2,3),(4,5)]   # chi0, chi', chi''
gens=[(0,1,4,5,3,2),(2,3,1,0,4,5)]
def comp(a,b): return tuple(a[b[k]] for k in range(6))
G={tuple(range(6))}; fr=list(G)
while fr:
    nf=[]
    for g in fr:
        for h in gens:
            c=comp(h,g)
            if c not in G: G.add(c); nf.append(c)
    fr=nf
assert len(G)==24
def act(g,a):
    b=[None]*6
    for k in range(6): b[g[k]]=a[k]
    return tuple(b)
def o(n,t): return tuple(2*n-2*(t[x]+t[y]) for x,y in PAIRS)
E=[1,2,4]
def span(vs):
    S={0}
    for v in vs: S|={s^v for s in S}
    return len(S)
def configs(kind,delta):
    """yield (c1,c2): per-label counts of Omega points charged to leg1 / leg2 (O_i-only points and h points by leg label)."""
    if kind=='22':
        for a in itertools.product(range(3),repeat=2):
            for b in itertools.product(range(3),repeat=2):
                vs=[E[x] for x in a+b]; s=0
                for v in vs: s^=v
                if s or span(vs)!=delta: continue
                c1=[0,0,0]; c2=[0,0,0]
                for x in a: c1[x]+=1
                for x in b: c2[x]+=1
                yield tuple(c1),tuple(c2)
    else:  # '11': u (leg1 only), w (leg2 only), two h points (label for leg1, label for leg2, different)
        for al in range(3):
            for be in range(3):
                for h1 in itertools.permutations(range(3),2):
                    for h2 in itertools.permutations(range(3),2):
                        vs=[E[al],E[be],E[h1[0]]^E[h1[1]],E[h2[0]]^E[h2[1]]]; s=0
                        for v in vs: s^=v
                        if s or span(vs)!=delta: continue
                        c1=[0,0,0]; c2=[0,0,0]
                        c1[al]+=1; c2[be]+=1
                        c1[h1[0]]+=1; c2[h1[1]]+=1; c1[h2[0]]+=1; c2[h2[1]]+=1
                        yield tuple(c1),tuple(c2)
ROWS={'row3 (1,1) d4':('11',4),'row4 (1,1) d8':('11',8),'row5 (2,2) d2':('22',2),'row6 (2,2) d4':('22',4)}
CONF={r:set(configs(*ROWS[r])) for r in ROWS}
def admissible(n,t1,t2,conf):
    o1=o(n,t1); o2=o(n,t2)
    for c1,c2 in conf:
        j1=[o1[x]-c1[x] for x in range(3)]; j2=[o2[x]-c2[x] for x in range(3)]
        if j1==j2 and min(j1)>=0: return True
    return False
def run(n):
    mx=n//2; types=[t for t in itertools.product(range(mx+1),repeat=6) if sum(t)==2*n-2]
    H={}
    for t in types:
        key=tuple(sorted(t))
        if key not in H:
            from fractions import Fraction; H[key]=Fraction(Ncon(n,key),factorial(n))
    cls={}
    for t in types:
        if H[tuple(sorted(t))]==0: continue
        cls.setdefault(min(act(g,t) for g in G),[]).append(t)
    reps=sorted(cls)
    def c2flag(t):  # some opposite pair with exactly one odd point at each end (odd n) / o_pair==2 (any n)
        return any(o(n,t)[i]==2 for i in range(3))
    out={}
    for r in ROWS:
        need=set(); same_ms=0; c2only=0; selfpair=0
        for i,A in enumerate(reps):
            for B in reps[i:]:
                if H[tuple(sorted(A))]!=H[tuple(sorted(B))]: continue
                ok=any(admissible(n,A,t2,CONF[r]) for t2 in cls[B])
                if not ok: continue
                if A==B: selfpair+=1; continue
                need.add((A,B))
        ms=sum(1 for A,B in need if sorted(A)==sorted(B))
        c2=sum(1 for A,B in need if c2flag(A) and c2flag(B))
        out[r]=(len(need),ms,c2,selfpair)
    # ledger-style pairs (critC2 condition, only meaningful for odd n): same multiset, distinct classes, an opposite pair with both k=m
    m=(n-1)//2
    led=defaultdict(list)
    for A in reps:
        if n%2 and any(A[x]==m and A[y]==m for x,y in PAIRS): led[tuple(sorted(A))].append(A)
    ledpairs=sum(len(v)*(len(v)-1)//2 for v in led.values())
    vals=defaultdict(list)
    for k,v in H.items():
        if v: vals[v].append(k)
    cross=sum(1 for v in vals.values() if len(v)>1)
    print(f"n={n} classes={len(reps)} ledger-style pairs={ledpairs} cross-multiset size coincidences={cross}")
    for r,(a,b,c,s) in out.items():
        print(f"   {r}: needed distinct-class pairs={a} (same multiset {b}, both with an o=2 pair {c}); same-class admissible={s}")
if __name__=="__main__":
    for n in map(int,sys.argv[1:]): run(n)
