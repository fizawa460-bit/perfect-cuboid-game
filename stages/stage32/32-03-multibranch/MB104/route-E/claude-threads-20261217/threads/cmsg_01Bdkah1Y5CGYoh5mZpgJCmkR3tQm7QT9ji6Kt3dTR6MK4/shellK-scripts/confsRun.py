# All local configurations at a boundary vertex b (as in sub-seedless2 confs.py), each tagged with the LONGEST cyclic
# run of consecutive non-Omega positions over all labelings that produce it.  For a cone vertex b (4 positions in
# the orbifold) runs are counted in the orbifold star.  Tag G: the labeling also satisfies the global seed
# condition (S') of sub-coef3.  Output confsRun.json: {deg: [[conf, maxrun_all, maxrun_G or -1], ...]}
import itertools, json
from perbad2 import fans_of
def okG(lab,deg):
    cs=[i for i,x in enumerate(lab) if x is not None and x[1]=='C']
    for i,k in itertools.combinations(cs,2):
        d=min((i-k)%deg,(k-i)%deg)
        if d in ((1,2,4) if deg==8 else (1,2)): return False
    return True
def maxrun(lab,deg):
    best=0
    for i in range(deg):
        k=0
        while k<deg and lab[(i+k)%deg] is None: k+=1
        best=max(best,k)
    return best
def confs(deg):
    D={}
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
        key=json.dumps(sorted(fs,key=str))
        m=maxrun(lab,deg); g=m if okG(lab,deg) else -1
        a,b=D.get(key,(-1,-1)); D[key]=(max(a,m),max(b,g))
    return [[json.loads(k),a,b] for k,(a,b) in sorted(D.items())]
if __name__=="__main__":
    C={'8':confs(8),'4':confs(4)}
    json.dump(C,open('confsRun.json','w'))
    for d in C:
        print(d,len(C[d]),'by maxrun:',{m:sum(1 for x in C[d] if x[1]==m) for m in range(9)})
