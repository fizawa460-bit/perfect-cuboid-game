from numA import ev, walls
import sys, itertools
def d1(r): return sum(r.get(k,0) for k in ('Snf0','Snf1'))-sum(r.get(k,0) for k in ('Enf0','Enf1'))
def d(r): return d1(r)+r.get('Snf2',0)-r.get('Enf2',0)
CMAX=int(sys.argv[1])
cs=[(a,b,e) for e in range(1,CMAX+1) for b in range(1,e+1) for a in range(1,b+1)]+[(1,1,n) for n in (51,101,351)]+[(k,k,18*k) for k in (3,10)]+[(1,5,30),(3,12,54),(2,9,40)]
bad=0;n=0;bad2=0;worst=None
for c in cs:
    W=sorted(set(walls(c))); pts=[];meta=[]
    for h in W:
        H=h+2
        for x in range(0,H+1,2):
            y=H-x
            nb=[p for p in [(x,y-2),(x-2,y)] if p[0]>=2 and p[1]>=2]
            if y<0 or not nb: continue
            meta.append(len(nb)); pts+=[(x,y)]+nb
    res=ev(pts,c); i=0
    for k in meta:
        rL=res[i]; rP=res[i+1:i+1+k]; i+=1+k
        for T in itertools.chain.from_iterable(itertools.combinations(range(k),m) for m in range(1,k+1)):
            # only T of points with Delta<0 matter for claim, but test all T for the split
            v1=d1(rL)+sum(d1(rP[j]) for j in T)
            v2=rL.get('Snf2',0)+sum(rP[j].get('Snf2',0)-rP[j].get('Enf2',0) for j in T)
            n+=1
            if v1<0: bad+=1; worst=(c,pts[i-1-k],T,v1,v2) if worst is None or v1<worst[3] else worst
            if v2<0: bad2+=1
print('checked',n,'1D part negative',bad,'2D part negative',bad2,'worst 1D',worst)
