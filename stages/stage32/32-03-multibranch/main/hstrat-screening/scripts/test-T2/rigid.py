# For each type at prime p, compute Fix(S) only for subgroups S whose quotient has <=4 special points
import sys, itertools
import stratfix as sf
p=int(sys.argv[1]); maxpts=int(sys.argv[2]) if len(sys.argv)>2 else 3
m=(p-1)//2; seen=set()
for eq in itertools.product(range(m+1),repeat=4):
    if sum(eq)!=p-1: continue
    rots=[eq[i:]+eq[:i] for i in range(4)]; refl=[tuple(reversed(r)) for r in rots]
    can=min(rots+refl)
    if can in seen: continue
    seen.add(can)
    kv=(m,m)+tuple(can); kmap=dict(zip(sf.Bkeys,kv))
    Sigma=[S for S in sf.subgroups if sf.preserves(S,kmap) and len(S)>1]
    out=[]
    for S in Sigma:
        orbs=sf.orbifold(S)
        if len(orbs)>maxpts: continue
        f=sf.FixS(p,S,kmap)
        sig=tuple(sorted([(n*(2 if isB else 1)) for (k,isB,n,o) in orbs]))
        out.append((len(S),sig,f))
    nz=[o for o in out if o[2]!=0]
    if nz: print(kv, "nonzero:", nz)
