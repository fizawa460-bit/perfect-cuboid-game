import sys, itertools
sys.argv=[sys.argv[0]]+sys.argv[1:]
import stratfix as sf
from fractions import Fraction
p=int(sys.argv[1]); m=(p-1)//2
seen=set()
for eq in itertools.product(range(m+1),repeat=4):
    if sum(eq)!=p-1: continue
    # canonical up to dihedral symmetry of the square (rotations/reflections keep 0,inf)
    rots=[eq[i:]+eq[:i] for i in range(4)]; refl=[tuple(reversed(r)) for r in rots]
    can=min(rots+refl)
    if can in seen: continue
    seen.add(can)
    kv=(m,m)+tuple(can)
    kmap=dict(zip(sf.Bkeys,kv))
    Sigma=[S for S in sf.subgroups if sf.preserves(S,kmap)]
    fix={S:sf.FixS(p,S,kmap) for S in Sigma}
    exact={}
    for S in sorted(Sigma,key=len,reverse=True):
        exact[S]=fix[S]-sum(exact[T] for T in Sigma if len(T)>len(S) and S<T)
    top=max(Sigma,key=len)
    tot=fix[frozenset([sf.e0])]
    # strata: group conjugate subgroups by orbifold signature and sum
    lines=[]
    for S in Sigma:
        if exact[S]==0: continue
        orbs=sf.orbifold(S)
        sig=tuple(sorted([(n,'B' if isB else 'c') for (k,isB,n,o) in orbs]))
        lines.append((len(S),sig,exact[S]))
    print(f"k(0,inf;1,i,-1,-i)={kv} |Sigma|={len(top)} legs={tot}")
    for l in sorted(lines): print("    |S|=%d quotient pts %s : exactly-fixed legs %s"%l)
