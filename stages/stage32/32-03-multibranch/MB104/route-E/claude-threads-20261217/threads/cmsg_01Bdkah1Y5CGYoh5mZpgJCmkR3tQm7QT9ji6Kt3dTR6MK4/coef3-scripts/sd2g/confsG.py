# configurations under the GLOBAL seed condition (S'), valid for Omega_r (all its cone points are deep anchors of
# A_T that are NOT pinned): any two Omega-cone points in the star of a boundary vertex b, of any components,
# at star difference 1,2,4 (smooth b: l_min, 2.4485, 3.0571) / 1,2 (cone b: l_min, 2.4485) would be a seed pair,
# hence pinned, hence in P, contradiction.  (confsS.py of sub-seedless2 only excluded same-component pairs.)
import itertools, json
from perbad2 import fans_of
def okG(lab,deg):
    cs=[i for i,x in enumerate(lab) if x is not None and x[1]=='C']
    for i,k in itertools.combinations(cs,2):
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
        if not ok or all(x is None for x in lab) or not okG(lab,deg): continue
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
if __name__=="__main__":
    C={'8':confs(8),'4':confs(4)}
    json.dump(C,open('confsG.json','w'))
    print("configs smooth %d cone %d"%(len(C['8']),len(C['4'])))
