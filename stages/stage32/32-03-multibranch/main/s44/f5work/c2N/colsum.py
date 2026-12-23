from numA import ev, walls
import sys
def d(r): return sum(r.get(k,0) for k in ('Snf0','Snf1','Snf2'))-sum(r.get(k,0) for k in ('Enf0','Enf1','Enf2'))
for c,X in [((1,1,351),352),((1,1,501),502),((1,1,501),506),((1,2,501),502),((1,1,1001),1002)]:
    pts=[(X,y) for y in range(0,X+1,2)]
    res=ev(pts,c); D=[d(r) for r in res]
    W=set(h-X for h in walls(c))
    neg=[(y,v) for (x,y),v in zip(pts,D) if v<0]
    print(c,X,'colsum',sum(D),'negsum',sum(v for y,v in neg),'neg pts',[(y,y in W) for y,v in neg],'Q',D[0],flush=True)
