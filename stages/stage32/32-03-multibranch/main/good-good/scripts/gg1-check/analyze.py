# Exact analysis of the primitive legs not certified >=A_n by legs.c.
# usage: python3 analyze.py n   (reads logs/prim_n_*.txt)
import sys, glob, os
from collections import defaultdict
from fractions import Fraction
from math import factorial
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ss import schreier_sims
n=int(sys.argv[1]); D=os.path.dirname(os.path.abspath(__file__))
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**.5)+1))
P=[p for p in range(2,n) if isprime(p) and 2*p>n]
def canon(g):
    best=None
    for s in range(n):
        lab={s:0}; ordr=[s]
        for x in ordr:
            for h in g:
                y=h[x]
                if y not in lab: lab[y]=len(ordr); ordr.append(y)
        cur=tuple(tuple(lab[h[ordr[i]]] for i in range(n)) for h in g)
        if best is None or cur<best: best=cur
    return best
def ntrans(G_gens):
    # k-transitivity degree (up to 3) by orbit computation on tuples
    from itertools import permutations
    deg=0
    for k in (1,2,3):
        start=tuple(range(k)); seen={start}; q=[start]
        for t in q:
            for h in G_gens:
                u=tuple(h[x] for x in t)
                if u not in seen: seen.add(u); q.append(u)
        if len(seen)==factorial(n)//factorial(n-k): deg=k
        else: break
    return deg
summary=defaultdict(lambda: [0,Fraction(0),set()])
bad=[]
for fn in sorted(glob.glob(f'{D}/logs/prim_{n}_*.txt')):
    typ=fn.split('_')[-1][:-4]
    seen={}
    wsum=Fraction(0)
    for line in open(fn):
        w=line.split(); s12=int(w[1]); cz=int(w[2])
        g=[tuple(int(c,16) for c in x) for x in w[3:]]
        wsum+=Fraction(cz,s12)
        key=canon(g)
        if key not in seen:
            o=schreier_sims(g,n)[0]; seen[key]=(o,ntrans(g))
    for key,(o,t) in seen.items():
        S=summary[(o,t)]; S[0]+=1; S[2].add(typ)
        full = o>=factorial(n)//2
        if not full and any(o%p==0 for p in P): bad.append((typ,o,key))
    print(f'type {typ}: classes(dedup)={len(seen)} weighted={float(wsum)}  orders={sorted(set(v for v in seen.values()))}')
print('n',n,'primes in (n/2,n-1]:',P)
for (o,t),(c,_,ty) in sorted(summary.items()):
    print(f'  |Mon|={o} ({"An/Sn" if o>=factorial(n)//2 else "small"}) {t}-transitive: {c} classes, types {sorted(ty)}, p|order: {[p for p in P if o%p==0]}')
print('primitive small with p | |Mon| :',len(bad))
for b in bad[:20]: print('  ',b[0],b[1],' '.join(''.join('%x'%x for x in h) for h in b[2]))
