# Count legs fixed by an octahedral symmetry g (g∘f = f∘mu) via Hurwitz counts of the quotient covers.
# usage: symfix.py p TYPE   (TYPE = k at (0, inf, 1, -1, i, -i))
import sys, itertools, numpy as np
from collections import Counter
from math import factorial
p=int(sys.argv[1]); T=[int(c) for c in sys.argv[2]]; assert sum(T)==2*p-2
I=1j
Bp=[0,None,1,-1,I,-I]   # None = infinity
def mob(M,w):
    a,b,c,d=M
    if w is None: return None if abs(c)<1e-12 else a/c
    den=c*w+d
    return None if abs(den)<1e-12 else (a*w+b)/den
def idx(w):
    for k,b in enumerate(Bp):
        if (w is None and b is None) or (w is not None and b is not None and abs(w-b)<1e-9): return k
    return -1
def mul(M,N):
    a,b,c,d=M; e,f,g,h=N; R=(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    s=np.sqrt(R[0]*R[3]-R[1]*R[2]); return tuple(x/s for x in R)
gens=[(I,0,0,1),(1,1,-1,1)]
G=[(1,0,0,1)]; perms={tuple(range(6))}
grp={tuple(range(6)):(1,0,0,1)}
frontier=[(1,0,0,1)]
while frontier:
    new=[]
    for M in frontier:
        for g in gens:
            N=mul(g,M); pm=tuple(idx(mob(N,b)) for b in Bp)
            if pm not in grp: grp[pm]=N; new.append(N)
    frontier=new
assert len(grp)==24, len(grp)
A=[(pm,M) for pm,M in grp.items() if all(T[pm[k]]==T[k] for k in range(6)) and pm!=tuple(range(6))]
# Hurwitz count machinery in S_p
perm_all=list(itertools.permutations(range(p)))
def ctype(q):
    seen=set(); c=[]
    for x in range(p):
        if x in seen: continue
        l=0; y=x
        while y not in seen: seen.add(y); y=q[y]; l+=1
        c.append(l)
    return tuple(sorted(c,reverse=True))
cls={}
for q in perm_all: cls.setdefault(ctype(q),[]).append(q)
def compose(a,b): return tuple(a[b[x]] for x in range(p))   # a∘b
def inv(a):
    r=[0]*p
    for x in range(p): r[a[x]]=x
    return tuple(r)
def transitive(t):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in t:
            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
    return len(seen)==p
from functools import lru_cache
@lru_cache(None)
def hurwitz(types):
    types=[t for t in types if t!=tuple([1]*p)]
    if len(types)<2: return 0
    types=sorted(types,key=lambda t:len(cls[t]))
    g1=cls[types[0]][0]; n=0
    for rest in itertools.product(*[cls[t] for t in types[1:-1]]):
        x=g1
        for r in rest: x=compose(x,r)
        last=inv(x)
        if ctype(last)==types[-1] and transitive((g1,)+rest+(last,)): n+=1
    return n*len(cls[types[0]])/factorial(p)
def fibertype(k): return tuple([2]*k+[1]*(p-2*k))
def fixedpts(M):
    a,b,c,d=M; ev,V=np.linalg.eig(np.array([[a,b],[c,d]]))
    pts=[]
    for j in range(2):
        x,y=V[:,j]; pts.append(None if abs(y)<1e-12 else x/y)
    return pts
for pm,M in A:
    # order
    o=1; N=M
    while tuple(idx(mob(N,b)) for b in Bp)!=tuple(range(6)): N=mul(N,M); o+=1
    fps=fixedpts(M); fpk=[idx(z) for z in fps]       # -1 if not in B
    # orbits of <g> on B
    orbs=[]; seen=set()
    for k in range(6):
        if k in seen: continue
        orb=[k]; seen.add(k); j=pm[k]
        while j!=k: orb.append(j); seen.add(j); j=pm[j]
        orbs.append(orb)
    free=[orb for orb in orbs if len(orb)==o]
    base=[fibertype(T[orb[0]]) for orb in free]
    # fixed points c1,c2: fiber local degrees; distribute the 2 mu-fixed points
    total=0
    def fiber_options(kc,a):
        # f-fiber over c: kc points of degree 2, p-2kc of degree 1; a mu-fixed points among them
        outs=[]
        for x in range(0,a+1):   # x fixed doubles
            nd=kc-x; ns=p-2*kc-(a-x)
            if nd<0 or ns<0 or nd%o or ns%o: continue
            t=[2]*x+[2*o]*(nd//o)+[1]*(a-x)+[o]*(ns//o)
            outs.append(tuple(sorted(t,reverse=True)))
        return outs
    for a1 in range(3):
        a2=2-a1
        k1=T[fpk[0]] if fpk[0]>=0 else 0; k2=T[fpk[1]] if fpk[1]>=0 else 0
        for t1 in fiber_options(k1,a1):
            for t2 in fiber_options(k2,a2):
                types=tuple(base+[t1,t2])
                h=hurwitz(types)
                if h: print(f'   g={pm} order {o}, mu-fixed over fixed pts {a1},{a2}: quotient types {types} -> {h}')
                total+=h
    print(f'g perm {pm} order {o} fixed pts in B {fpk}: fixed legs {total}',flush=True)
