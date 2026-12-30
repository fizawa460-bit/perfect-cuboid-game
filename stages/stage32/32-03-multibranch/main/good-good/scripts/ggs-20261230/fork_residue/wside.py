# For a (W) leg at p=7 with n=p+1 (main Mobius∘Frob + one degree-1 side in direction U*),
# the residue condition (as in N6-ROW34-RESIDUE) forces the U*-point gamma' to be a root of
# N(z) = sum_b k_b prod_{c!=b}(z-c) over the finite points b of B̄ (coordinate with F̄ = z^p).
# Count, over all k-patterns (sum k = 2n-2, k_b <= (p-1)/2), how many roots N has in F_49 \ B̄.
import itertools
p=7
# F49 = F7[t]/(t^2+1)
def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def mul(x,y): return ((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def neg(x): return ((-x[0])%p,(-x[1])%p)
F=[(a,b) for a in range(p) for b in range(p)]
fin=[(0,0),(1,0),(p-1,0),(0,1),(0,p-1)]   # 0, 1, -1, i, -i ; infinity separate
n=p+1; K=2*n-2; kmax=(p-1)//2
from collections import Counter
stat=Counter(); total=0
for ks in itertools.product(range(kmax+1),repeat=6):
    if sum(ks)!=K: continue
    total+=1
    kf=ks[:5]
    roots=0
    for z in F:
        if z in fin: continue
        s=(0,0)
        for j,b in enumerate(fin):
            if kf[j]==0: continue
            term=(kf[j],0)
            for l,c in enumerate(fin):
                if l!=j and kf[l]!=0: term=mul(term,add(z,neg(c)))
            s=add(s,term)
        if s==(0,0): roots+=1
    deg=sum(1 for k in kf if k)-1
    stat[(deg,roots)]+=1
print('patterns',total)
for k,v in sorted(stat.items()): print('deg N =',k[0],' roots in F49\\B =',k[1],':',v)
