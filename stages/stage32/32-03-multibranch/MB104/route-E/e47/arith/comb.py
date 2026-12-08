# genuine-solution label combinatorics, delta=4 (1,3): leg1 deg a, leg2 deg a+1, odd counts per point (0,inf,1,-1,i,-i)
import itertools,collections
ANTI=[{0,1},{2,3},{4,5}]
def vecs(n):
    rng=[k for k in range(n+1) if k%2==n%2]
    for v in itertools.product(rng,repeat=6):
        if sum(v)==2*n+4: yield v
def lat(v,n):
    P=[y for y in range(6) if v[y]==n]
    if len(P)<2: return None
    if len(P)>2: return 'deg'
    return 'anti'+str(P) if set(P) in ANTI else 'adj'+str(P)
for a in range(2,12):
    C=collections.Counter()
    V1=list(vecs(a)); V2=list(vecs(a+1))
    for v1 in V1:
        c=v1[0]+v1[1]; cp=v1[2]+v1[3]; c2=v1[4]+v1[5]
        if c<2 or cp<2: continue
        for v2 in V2:
            if v2[0]+v2[1]!=c or v2[2]+v2[3]!=cp or v2[4]+v2[5]!=c2+2: continue
            L1=lat(v1,a); L2=lat(v2,a+1)
            k=( 'L1:'+(L1[:4] if L1 else '-'), 'L2:'+(L2[:4] if L2 else '-'))
            if L1 and L1.startswith('anti'): k=k+(L1,)
            if L2 and L2.startswith('anti'): k=k+(L2,)
            C[k]+=1
    print(a,dict(C))
