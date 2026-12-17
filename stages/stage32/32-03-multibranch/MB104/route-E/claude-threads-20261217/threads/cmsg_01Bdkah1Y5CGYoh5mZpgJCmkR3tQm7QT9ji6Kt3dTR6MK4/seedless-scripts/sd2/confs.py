# enumerate all local configurations at a bad vertex as multisets of fans (j,pattern) / interior; cache to json
import itertools, json
from perbad2 import fans_of
def confs(deg):
    S=set()
    for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
        ok=True
        for i in range(deg):
            x,y=lab[i],lab[(i+1)%deg]
            if x is not None and y is not None and (x[0]!=y[0] or (x[1]=='C' and y[1]=='C')): ok=False;break
        if not ok or all(x is None for x in lab): continue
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
json.dump({'8':confs(8),'4':confs(4)},open('confs.json','w'))
c=json.load(open('confs.json')); print(len(c['8']),len(c['4']))
