import itertools,sys
from classes import G,act
from collections import defaultdict
# test: for ALL labelings of 6 vertices with digits 0..m (no sum constraint), O-orbit determined by
# (multiset of antipodal pairs as unordered pairs) + mirror bit when all three pairs have distinct entries
def inv(a):
    prs=[(a[0],a[1]),(a[2],a[3]),(a[4],a[5])]
    key=tuple(sorted(tuple(sorted(x)) for x in prs))
    return key
bad=0
for m in range(1,5):
    orb={}
    for a in itertools.product(range(m+1),repeat=6):
        o=min(act(g,a) for g in G); orb.setdefault(o,a)
    cnt=defaultdict(int)
    for o in orb: cnt[inv(o)]+=1
    for k,c in cnt.items():
        alldist=all(x!=y for x,y in k)
        pairsdistinct=len(set(k))==3
        expect=2 if (alldist and pairsdistinct) else 1
        if c!=expect: bad+=1; print('mismatch',m,k,c,expect)
print('checked; mismatches',bad)
