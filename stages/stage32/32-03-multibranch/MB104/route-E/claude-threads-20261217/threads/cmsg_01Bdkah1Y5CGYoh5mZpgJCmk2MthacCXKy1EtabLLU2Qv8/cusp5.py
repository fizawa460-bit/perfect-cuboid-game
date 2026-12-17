from itertools import permutations
from collections import Counter
import sys
sys.path.insert(0,'.')
from negfix import cyc_type, mul, inv, transitive
n=5
P=[list(p) for p in permutations(range(n))]
def ct(g): return tuple(cyc_type(g))
C41=[g for g in P if ct(g)==(4,1)]; C2=[g for g in P if ct(g)==(2,1,1,1)]
cnt=Counter(); tot=0
for g0 in C41:
  for gi in C41:
    h=mul(g0,gi)
    for g1 in C2:
      g3=inv(mul(h,g1))
      if ct(g3)!=(2,1,1,1): continue
      if not transitive([g0,gi,g1,g3],n): continue
      tot+=1
      c=mul(g1,g3)
      # orbit of <g0,gi> containing fixed point of g0
      f0=[i for i in range(n) if g0[i]==i][0]
      seen={f0};st=[f0]
      while st:
        x=st.pop()
        for g in (g0,gi):
          if g[x] not in seen: seen.add(g[x]);st.append(g[x])
      cnt[(ct(c),len(seen))]+=1
print(tot//120, {k:v/120 for k,v in cnt.items()})
