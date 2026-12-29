# Exact existence of a connected genus-0 cover of degree d with involution monodromy:
# given multiset ks (k>=1 each, sum 2d-2), is there a transitive tuple (g_1..g_r), g_i involution with k_i 2-cycles, product 1?
import itertools
from functools import lru_cache
def invols(d,k):
    out=[]
    def rec(start,left,cur,used):
        if left==0: out.append(tuple(cur)); return
        for a in range(start,d):
            if used[a]: continue
            for b in range(a+1,d):
                if used[b]: continue
                used[a]=used[b]=True; cur[a],cur[b]=b,a
                rec(a+1,left-1,cur,used)
                cur[a],cur[b]=a,b; used[a]=used[b]=False
    rec(0,k,list(range(d)),[False]*d); return out
def mul(p,q): return tuple(q[p[x]] for x in range(len(p)))   # p then q
def merge(part,g):
    lab=list(part)
    for x in range(len(g)):
        a,b=lab[x],lab[g[x]]
        if a!=b:
            lab=[a if v==b else v for v in lab]
    # canonical relabel
    m={}; return tuple(m.setdefault(v,len(m)) for v in lab)
@lru_cache(None)
def exists(d,ks):
    ks=tuple(sorted(ks,reverse=True))
    if sum(ks)!=2*d-2 or any(k>d//2 for k in ks): return False
    if d==1: return len(ks)==0
    I={k:invols(d,k) for k in set(ks)}
    # fix first involution (up to conjugacy)
    g0=I[ks[0]][0]
    states={(g0,merge(tuple(range(d)),g0))}
    for k in ks[1:-1]:
        new=set()
        for P,part in states:
            for g in I[k]: new.add((mul(P,g),merge(part,g)))
        states=new
    last=ks[-1]
    for P,part in states:
        inv=tuple(sorted(range(d),key=lambda x:P[x]))  # P^{-1}
        # need g_last = P^{-1} involution with 'last' 2-cycles
        if mul(inv,inv)!=tuple(range(d)): continue
        if sum(1 for x in range(d) if inv[x]!=x)!=2*last: continue
        if len(set(merge(part,inv)))==1: return True
    return False
if __name__=="__main__":
    for d,ks in [(3,(1,1,1,1)),(4,(2,2,2)),(4,(2,2,1,1)),(5,(2,2,2,2)),(6,(3,3,3,1)),(6,(3,3,2,2)),(4,(2,1,1,1,1))]:
        print(d,ks,exists(d,ks))
