from numA import ev, walls
import sys
def d(r): return sum(r.get(k,0) for k in ('Snf0','Snf1','Snf2'))-sum(r.get(k,0) for k in ('Enf0','Enf1','Enf2'))
def run(c):
    W=sorted(set(walls(c)))
    pts=[];meta=[]
    for h in W:
        H=h+2
        for x in range(0,H+1,2):
            y=H-x
            if y<0: continue
            nb=[p for p in [(x,y-2),(x-2,y)] if p[0]>=2 and p[1]>=2]
            if not nb: continue
            meta.append(((x,y),len(nb))); pts+=[(x,y)]+nb
    res=ev(pts,c); i=0; out=[]
    for L,k in meta:
        rL=res[i]; rP=res[i+1:i+1+k]; i+=1+k
        full=d(rL)+sum(min(0,d(r)) for r in rP)
        s2=rL.get('Snf2',0); e2=sum(r.get('Enf2',0) for r in rP)
        out.append((L,full,s2,e2,[d(r) for r in rP]))
    return out
def runc(c):
    # corner: Q=(x,0) with single wall P=(x,y), 2<=y<=x ; and row version
    W=sorted(set(walls(c))); pts=[];meta=[]
    for h in W:
        for x in range(2,h+1,2):
            y=h-x
            if y<2: continue
            Q=(x,0) if y<=x else (0,y)
            meta.append((Q,(x,y))); pts+=[Q,(x,y)]
    res=ev(pts,c); out=[]
    for i,(Q,P) in enumerate(meta):
        out.append((Q,P,d(res[2*i])+min(0,d(res[2*i+1]))))
    return out
if __name__=='__main__':
    CMAX=int(sys.argv[1]); nb=0;n=0;worst=(9,None);w2=(9,None);nb2=0;nc=0;ncb=0
    import itertools
    cs=[(a,b,e) for e in range(1,CMAX+1) for b in range(1,e+1) for a in range(1,b+1)]
    cs+= [(1,1,n) for n in (51,101,351,1001)]+[(k,k,18*k) for k in (3,10,30)]+[(1,5,30),(3,12,54),(2,9,40),(1,4,18),(5,9,60)]
    for c in cs:
        for L,full,s2,e2,dp in run(c):
            n+=1
            if full<0: nb+=1; print('BAD b',c,L,full,s2,e2,dp,flush=True)
            neg=-sum(min(0,x) for x in dp)
            if neg>0 and full/neg<worst[0]: worst=(full/neg,(c,L))
            if e2>0 and s2/e2<w2[0]: w2=(s2/e2,(c,L,s2,e2))
            if s2<e2: nb2+=1
        for Q,P,v in runc(c):
            nc+=1
            if v<0: ncb+=1; print('BAD c',c,Q,P,v,flush=True)
    print('b: checked',n,'bad',nb,'worst full/neg',worst)
    print('b 2D only: bad',nb2,'worst S2/E2',w2)
    print('c: checked',nc,'bad',ncb)
