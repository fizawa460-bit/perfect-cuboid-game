# m=1: is {inf,2,-2,c1,c3,c5} (c_k=mu^k+mu^-k) octahedral for some mu not a root of unity?
# octahedral with inf: partner a of inf is center, other 4 form a square centered at a: (p-a)^4 all equal.
import numpy as np, itertools
P=np.polynomial.polynomial
def cpoly(k):  # mu^5 * c_k as poly in mu, degree 10 (coeff list low->high), for k<=5
    c=np.zeros(11,complex); c[5+k]+=1; c[5-k]+=1; return c
# represent finite points times mu^5: 2 -> 2 mu^5, -2 -> -2mu^5
def const(v): c=np.zeros(11,complex); c[5]=v; return c
pts={'2':const(2),'-2':const(-2),'c1':cpoly(1),'c3':cpoly(3),'c5':cpoly(5)}
names=list(pts)
sols=set()
for a in names:
    others=[x for x in names if x!=a]
    d=[P.polysub(pts[x],pts[a]) for x in others]
    d4=[P.polypow(x,4) for x in d]
    eqs=[P.polysub(d4[0],d4[i]) for i in range(1,4)]
    for e in eqs[:1]:
        e=np.trim_zeros(e,'b')
        if len(e)<2: continue
        for r in P.polyroots(e):
            if abs(r)<1e-9: continue
            ok=all(abs(P.polyval(r,q))<1e-6*max(1,abs(r))**40 for q in eqs)
            if ok:
                # distinctness
                vals=[P.polyval(r,pts[x])/r**5 for x in names]
                if min(abs(u-v) for u,v in itertools.combinations(vals,2))>1e-6:
                    rou=any(abs(r**N-1)<1e-8 for N in range(1,200))
                    sols.add((a,round(r.real,8),round(r.imag,8),rou))
for s in sorted(sols): print(s)
print(len(sols))
