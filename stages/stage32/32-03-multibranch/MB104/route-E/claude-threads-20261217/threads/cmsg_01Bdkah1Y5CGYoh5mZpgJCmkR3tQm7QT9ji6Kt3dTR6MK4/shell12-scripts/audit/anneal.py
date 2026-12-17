import random, math, sys, pickle
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit')
from tri import *
def degs(n,F):
    d=[0]*n
    for t in F:
        for w in t: d[w]+=1
    return d
def en(d): return sum(min(abs(x-4),abs(x-8)) for x in d)
found=[]
rng=random.Random(int(sys.argv[1]))
for attempt in range(40):
    N=rng.choice([14,18,22,26,30,38])
    n,F=random_tri(rng,N); d=degs(n,F); E=en(d); T=2.0
    for it in range(60000):
        G=list(F)
        if not flip(G,rng): continue
        d2=degs(n,G); E2=en(d2)
        if E2<=E or rng.random()<math.exp((E-E2)/T):
            F,E=G,E2
        T=max(0.05,T*0.9998)
        if E==0: break
    if E==0:
        found.append((n,F)); print("found n=",n,"cones",sum(1 for x in degs(n,F) if x==4))
pickle.dump(found,open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit/f48_%s.pkl'%sys.argv[1],'wb'))
