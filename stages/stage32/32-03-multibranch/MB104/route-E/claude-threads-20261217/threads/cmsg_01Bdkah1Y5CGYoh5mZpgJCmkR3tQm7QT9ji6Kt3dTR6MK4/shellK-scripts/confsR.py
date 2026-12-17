# Local configurations at a boundary vertex b of a SHELL Omega_r = {depth>=T, d_P>=r} (b in the shell, i.e.
# depth(b)>=T, d_P(b)<r).  Extra condition (R): the star of b contains two cyclically consecutive positions that
# are not in Omega_r (the gap of the anchor nearest to b; see gapcheck.py).  Optional (S') global seed condition.
import itertools, json, sys
from perbad2 import fans_of
def okG(lab,deg):
    cs=[i for i,x in enumerate(lab) if x is not None and x[1]=='C']
    for i,k in itertools.combinations(cs,2):
        d=min((i-k)%deg,(k-i)%deg)
        if d in ((1,2,4) if deg==8 else (1,2)): return False
    return True
def okR(lab,deg,run=2):
    return any(all(lab[(i+s)%deg] is None for s in range(run)) for i in range(deg))
def confs(deg,G=False,run=2):
    S=set()
    for lab in itertools.product([None]+[(c,s) for c in range(4) for s in 'SC'],repeat=deg):
        ok=True
        for i in range(deg):
            x,y=lab[i],lab[(i+1)%deg]
            if x is not None and y is not None and (x[0]!=y[0] or (x[1]=='C' and y[1]=='C')): ok=False;break
        if not ok or all(x is None for x in lab) or not okR(lab,deg,run): continue
        if G and not okG(lab,deg): continue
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
    run=int(sys.argv[1]) if len(sys.argv)>1 else 2
    for G,name in ((False,'confsR%d.json'%run),(True,'confsRG%d.json'%run)):
        C={'8':confs(8,G,run),'4':confs(4,G,min(run,3))}
        json.dump(C,open(name,'w')); print(name,len(C['8']),len(C['4']))
