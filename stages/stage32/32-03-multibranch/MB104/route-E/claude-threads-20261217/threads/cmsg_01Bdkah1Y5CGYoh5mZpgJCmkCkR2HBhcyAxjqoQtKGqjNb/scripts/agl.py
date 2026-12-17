# explicit AGL(1,p) tuple: g0=x->i x, sigma=x->1-x, ginf=x->i x+1 ; split sigma into g1 (a transp) and gm (r transp)
import sys
from base import comp,ctype,trans,inv
def tuple_for(p,a):
    m=(p-1)//2; i=next(z for z in range(2,p) if pow(z,2,p)==p-1)
    g0=[(i*x)%p for x in range(p)]; gi=[(i*x+1)%p for x in range(p)]
    sig=[(1-x)%p for x in range(p)]
    pairs=sorted({tuple(sorted((x,sig[x]))) for x in range(p) if sig[x]!=x})
    g1=list(range(p));gm=list(range(p))
    for j,(u,v) in enumerate(pairs):
        g=g1 if j<a else gm; g[u]=v; g[v]=u
    return g0,g1,gm,gi
ok=True
for p in [5,13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157,173,181,193,197]:
    m=(p-1)//2
    for a in range(m+1):
        r=m-a;g0,g1,gm,gi=tuple_for(p,a)
        good=(comp(g0,comp(g1,comp(gm,gi)))==list(range(p)) and ctype(g0)==tuple([4]*(m//2)+[1])==ctype(gi)
              and ctype(g1)==tuple([2]*a+[1]*(p-2*a)) and ctype(gm)==tuple([2]*r+[1]*(p-2*r)) and trans([g0,g1,gm]))
        ok&=good
    print(p,"all a ok" if ok else "FAIL")
