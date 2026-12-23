from numA import ev, walls
import sys
CMAX=int(sys.argv[1]); bad=[]
for c3 in range(1,CMAX+1):
  for c2 in range(1,c3+1):
    for c1 in range(1,c2+1):
        c=(c1,c2,c3); W=sorted(set(walls(c))); pts=[];meta=[]
        for h in W:
            for x in range(2,h-1,2):
                y=h-x
                if y<2: continue
                Q=(x,0) if y<=x else (0,y)
                meta.append((Q,(x,y))); pts+=[Q,(x,y)]
        if not pts: continue
        res=ev(pts,c)
        for i,(Q,P) in enumerate(meta):
            rQ,rP=res[2*i],res[2*i+1]
            v2=rQ.get('Snf2',0)+rP.get('Snf2',0)-rP.get('Enf2',0)
            if v2<0: bad.append((c,Q,P,v2)); print('BAD',c,Q,P,v2,flush=True)
print('total bad',len(bad))
