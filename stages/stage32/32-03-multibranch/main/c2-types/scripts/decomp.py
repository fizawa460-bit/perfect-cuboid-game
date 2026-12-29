# Criterion D: does the layer of digit multiset D (degree n) contain legs f = h o g (deg h = d1, deg g = d2, n = d1 d2, 1<d1<n)?
# Indices <= 2 force: h is a degree-d1 leg over B with type kappa; g is branched only over the points of h^{-1}(B) where h is
# unramified (d1 - 2 kappa_b of them over b), with indices <= 2; and k_b(f) = d2*kappa_b + r_b, r_b = sum of g's k over those points.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gexist import exists
def parts_into(r, m, cap):
    """all multisets (as sorted tuples) of at most m positive parts, each <= cap, summing to r"""
    out=set()
    def rec(left, maxp, cnt, cur):
        if left==0: out.add(tuple(cur)); return
        if cnt==m: return
        for p in range(min(maxp,cap,left),0,-1):
            cur.append(p); rec(left-p,p,cnt+1,cur); cur.pop()
    rec(r,cap,0,[]); return out
def decompositions(n, t):
    """list of (d1, kappa, g-multiset) realizing a decomposition for type t (6-tuple)"""
    res=[]
    for d1 in range(2,n):
        if n%d1: continue
        d2=n//d1
        for kappa in itertools.product(range(d1//2+1),repeat=6):
            if sum(kappa)!=2*d1-2: continue
            r=[t[b]-d2*kappa[b] for b in range(6)]
            if min(r)<0: continue
            if not exists(d1, tuple(k for k in kappa if k)): continue
            choices=[parts_into(r[b], d1-2*kappa[b], d2//2) for b in range(6)]
            if any(not c for c in choices): continue
            found=None
            for combo in itertools.product(*choices):
                ks=tuple(sorted(sum(combo,()),reverse=True))
                if exists(d2, ks): found=ks; break
            if found is not None: res.append((d1,kappa,found))
    return res
if __name__=="__main__":
    n=int(sys.argv[1]); t=tuple(map(int,sys.argv[2:8]))
    for x in decompositions(n,t): print(x)
