from cypari2 import Pari
from math import gcd
from collections import defaultdict
import json
p = Pari()
p("allocatemem(1<<31)")
rows = []
for u in range(2, 81):
    for v in range(1, u):
        if gcd(u, v) != 1: continue
        a2 = 4*u*u*v*v
        a4 = -(u**4 - v**4)**2
        E = p(f"ellinit([0,{a2},0,{a4},0])")
        r = p(f"ellrank({E})")
        lo, hi = int(r[0]), int(r[1])
        w = int(p(f"ellrootno({E})"))
        tors = p(f"elltors({E})")
        tord, tstruct = int(tors[0]), [int(x) for x in tors[1]]
        rows.append(dict(u=u, v=v, lo=lo, hi=hi, w=w, tord=tord, tstruct=tstruct))
json.dump(rows, open('/tmp/step1b_scout.json','w'))
print("total fibers:", len(rows))
print("rank>=1 (lo>=1):", sum(1 for r in rows if r['lo']>=1))
print("rank certified 0 (hi=0):", sum(1 for r in rows if r['hi']==0))
print("uncertain:", sum(1 for r in rows if r['lo']==0 and r['hi']>0))
print("torsion orders seen:", sorted(set(r['tord'] for r in rows)))
print("root no +1:", sum(1 for r in rows if r['w']==1), " root no -1:", sum(1 for r in rows if r['w']==-1))
# correlation rank vs root number
bad = [r for r in rows if r['w']==1 and r['lo']>=1]
print("w=+1 but rank>=1:", len(bad), bad[:5])
bad2 = [r for r in rows if r['w']==-1 and r['hi']==0]
print("w=-1 but rank certified 0:", len(bad2), bad2[:5])
# group by mod 8 classes
for M in (4, 8, 16):
    groups = defaultdict(lambda: [0,0,0])
    for r in rows:
        g = groups[(r['u']%M, r['v']%M)]
        g[0] += 1
        if r['hi']==0: g[1] += 1
        if r['lo']>=1: g[2] += 1
    pure0 = {k:g for k,g in groups.items() if g[0]>=4 and g[1]==g[0]}
    pure1 = {k:g for k,g in groups.items() if g[0]>=4 and g[2]==g[0]}
    print(f"mod {M}: classes with >=4 samples all rank0: {len(pure0)}; all rank>=1: {len(pure1)}")
    if M==8:
        for k in sorted(pure0): print("   all0 mod8:", k, pure0[k])
