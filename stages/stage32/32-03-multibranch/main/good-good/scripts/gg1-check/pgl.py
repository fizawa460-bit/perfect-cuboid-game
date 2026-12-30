# involution cycle types of PSL(2,q), PGL(2,q), PGammaL(2,8) on the projective line (q+1 points), and AGL(3,2) on 8 points
import sys, os
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ss import mul
from m11_m24 import ctype, elements
def pgl(q):
    # prime q only
    pts=list(range(q))+['inf']; idx={p:i for i,p in enumerate(pts)}
    def mob(a,b,c,d):
        out=[]
        for x in pts:
            if x=='inf': y='inf' if c==0 else a*pow(c,-1,q)%q
            else:
                den=(c*x+d)%q
                y='inf' if den==0 else (a*x+b)*pow(den,-1,q)%q
            out.append(idx[y])
        return tuple(out)
    t=mob(1,1,0,1); s=mob(0,q-1,1,0); g=2
    while pow(g,(q-1)//2,q)==1: g+=1
    d=mob(g,0,0,1); sq=mob(g*g%q,0,0,1)
    return elements([t,s,sq],q+1), elements([t,s,d],q+1)
for q in (5,7,11):
    L,P=pgl(q)
    inv=lambda E: Counter(ctype(p) for p in E if p!=tuple(range(q+1)) and mul(p,p)==tuple(range(q+1)))
    print(f'q={q}: |PSL|={len(L)} involutions {dict(inv(L))}; |PGL|={len(P)} involutions {dict(inv(P))}')
