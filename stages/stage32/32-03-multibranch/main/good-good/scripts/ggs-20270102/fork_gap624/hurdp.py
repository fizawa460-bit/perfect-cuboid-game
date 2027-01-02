# Exact weighted Hurwitz counts (sum over iso classes of 1/|Aut|) of connected degree-d covers of P^1
# branched over 6 ordered points, local monodromy at point i of cycle type 2^{j_i} 1^{d-2j_i}, all crit simple,
# via brute-force DP over S_d for all (possibly disconnected) tuples + the standard orbit-of-1 recursion.
import itertools, math, pickle, sys
from functools import lru_cache
def perms(d): return list(itertools.permutations(range(d)))
@lru_cache(None)
def classes(d):
    P=perms(d); idx={p:i for i,p in enumerate(P)}; cl={}
    for p in P:
        if all(p[p[i]]==i for i in range(d)):
            j=sum(1 for i in range(d) if p[i]>i); cl.setdefault(j,[]).append(idx[p])
    # multiplication table as needed: mul[a][b] = a∘b index
    mul=[[idx[tuple(P[a][P[b][i]] for i in range(d))] for b in range(len(P))] for a in range(len(P))]
    return P,cl,mul
@lru_cache(None)
def A(d,js):
    if d==0: return 1 if all(j==0 for j in js) else 0
    if any(2*j>d for j in js): return 0
    P,cl,mul=classes(d); n=len(P)
    vec=[0]*n; vec[0]=1  # identity is index 0 (sorted perms)
    for j in js:
        nv=[0]*n
        for a in range(n):
            if vec[a]:
                for g in cl[j]: nv[mul[a][g]]+=vec[a]
        vec=nv
    return vec[0]
@lru_cache(None)
def T(d,js):
    tot=A(d,js)
    for k in range(1,d):
        for sub in itertools.product(*[range(0,j+1) for j in js]):
            if any(2*s>k for s in sub) or any(2*(j-s)>d-k for j,s in zip(js,sub)): continue
            t=T(k,sub)
            if t: tot-=math.comb(d-1,k-1)*t*A(d-k,tuple(j-s for j,s in zip(js,sub)))
    return tot
def hurwitz(m):
    out={}
    for js in itertools.product(range(m//2+1),repeat=6):
        if sum(js)!=2*m-2: continue
        t=T(m,js)
        if t: out[js]=math.factorial(m) and t/math.factorial(m)
    return out
if __name__=='__main__':
    res={}
    for m in map(int,sys.argv[1:]):
        h=hurwitz(m); res[m]=h
        print('m',m,'ordered tuples',len(h),'weighted total',sum(h.values()),flush=True)
    pickle.dump(res,open('hurdp.pkl','wb'))
