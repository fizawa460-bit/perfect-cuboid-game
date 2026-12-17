# configurations under assumption (S): two H-cones of the same component in the star of a bad vertex b
# at star distance 2 or 4 (smooth b) / 2 (cone b) form a seed, hence are excluded.
import itertools, json
from perbad2 import fans_of
def okS(lab,deg):
    cs=[(i,x[0]) for i,x in enumerate(lab) if x is not None and x[1]=='C']
    for (i,a),(k,b) in itertools.combinations(cs,2):
        if a!=b: continue
        d=min((i-k)%deg,(k-i)%deg)
        if d in (1,2,4): return False
    return True
def confs(deg):
    S=set()
    for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
        ok=True
        for i in range(deg):
            x,y=lab[i],lab[(i+1)%deg]
            if x is not None and y is not None and (x[0]!=y[0] or (x[1]=='C' and y[1]=='C')): ok=False;break
        if not ok or all(x is None for x in lab) or not okS(lab,deg): continue
        seen=[]
        for x in lab:
            if x is not None and x[0] not in seen: seen.append(x[0])
        if seen!=list(range(len(seen))): continue
        fs=[]
        for c,j,pat in fans_of(lab,deg):
            if j=='int': fs.append(('int',sum(1 for x in lab if x is not None and x[1]=='C')))
            else: fs.append((j,pat))
        S.add(tuple(sorted(fs,key=str)))
    return sorted(S,key=str)
json.dump({'8':confs(8),'4':confs(4)},open('confsS.json','w'))
