from numA import ev, walls
import sys
def d1(r): return sum(r.get(k,0) for k in ('Snf0','Snf1'))-sum(r.get(k,0) for k in ('Enf0','Enf1'))
CMAX=int(sys.argv[1])
cs=[(a,b,e) for e in range(1,CMAX+1) for b in range(1,e+1) for a in range(1,b+1)]+[(1,1,n) for n in (51,101,351)]+[(k,k,18*k) for k in (3,10)]+[(1,5,30),(3,12,54),(2,9,40)]
n=0;b1=0;b2=0;w2=None
for c in cs:
    W=sorted(set(walls(c))); pts=[];meta=[]
    for h in W:
        for x in range(2,h-1,2):
            y=h-x
            if y<2: continue
            Q=(x,0) if y<=x else (0,y)
            meta.append((Q,(x,y))); pts+=[Q,(x,y)]
    res=ev(pts,c)
    for i,(Q,P) in enumerate(meta):
        rQ,rP=res[2*i],res[2*i+1]; n+=1
        v1=d1(rQ)+d1(rP); v2=rQ.get('Snf2',0)+rP.get('Snf2',0)-rP.get('Enf2',0)
        if v1<0: b1+=1
        if v2<0:
            b2+=1
            if w2 is None or v2<w2[0]: w2=(v2,c,Q,P)
print('corner checked',n,'1D neg',b1,'2D neg',b2,'worst2D',w2)
