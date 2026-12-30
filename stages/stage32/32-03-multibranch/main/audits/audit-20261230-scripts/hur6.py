# Independent Hurwitz numbers (weighted, connected) for degree-6 covers branched over 6 points with involution types
# (2^k,1^{6-2k}), via group-algebra convolution in S_n and the labelled exponential recursion.
import itertools, re
from math import comb, factorial
from functools import lru_cache
def perms(n): return list(itertools.permutations(range(n)))
def cyc(q):
    n=len(q); seen=[0]*n; c=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=q[j]; l+=1
            c.append(l)
    return tuple(sorted(c,reverse=True))
P={n:perms(n) for n in range(0,7)}
IDX={n:{q:i for i,q in enumerate(P[n])} for n in P}
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
@lru_cache(None)
def cls(n,k): return tuple(q for q in P[n] if cyc(q)==tuple([2]*k+[1]*(n-2*k)))
@lru_cache(None)
def A(n,ks):
    if n==0: return 1 if all(k==0 for k in ks) else 0
    if any(2*k>n for k in ks): return 0
    v={tuple(range(n)):1}
    for k in ks:
        w={}
        for g,c in v.items():
            for s in cls(n,k):
                h=mul(g,s); w[h]=w.get(h,0)+c
        v=w
    return v.get(tuple(range(n)),0)
@lru_cache(None)
def C(n,ks):
    tot=A(n,ks)
    for s in range(1,n):
        for sub in itertools.product(*[range(0,k+1) for k in ks]):
            if any(2*x>s for x in sub): continue
            rest=tuple(k-x for k,x in zip(ks,sub))
            if any(2*x>n-s for x in rest): continue
            tot-=comb(n-1,s-1)*C(s,tuple(sub))*A(n-s,rest)
    return tot
bad=0
for line in open('targets6_from_pr1988.txt'):
    m=re.search(r'prof \(([\d, ]+)\).*target ([\d.]+)',line)
    ks=tuple(int(x) for x in m.group(1).split(','))
    H=C(6,ks)/factorial(6)
    ok=abs(H-float(m.group(2)))<1e-9
    if not ok: bad+=1
    print(ks,H,m.group(2),'OK' if ok else 'MISMATCH')
print('mismatch',bad)
