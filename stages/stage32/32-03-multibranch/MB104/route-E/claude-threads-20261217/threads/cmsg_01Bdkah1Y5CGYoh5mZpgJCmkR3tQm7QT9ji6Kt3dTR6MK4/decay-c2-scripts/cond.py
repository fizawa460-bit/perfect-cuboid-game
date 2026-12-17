import math, numpy as np
from lp import simplex_max
from final import l0, ws
def rowvals(D,l,u,kap):
    out=[]
    for d in D:
        v=max(d-u,0.0)
        core=2*math.pi/l*(math.exp(-kap*v) if kap<1e8 else (1.0 if v==0 else 0.0))
        col=math.sinh(min(ws(l),v))
        core=min(core, 2*math.pi/l - col)   # at least the collar
        out.append((core+math.sinh(max(u-d,0)))/math.cosh(u))
    return out
def solve(D,LS,U,kap):
    A=np.array([rowvals(D,l,u,kap) for l in LS for u in U]+[[1.0]*len(D)]); b=np.ones(A.shape[0]); lo,hi=0.43,1.0
    for _ in range(30):
        c=(lo+hi)/2; v,x=simplex_max(np.exp(-c*np.array(D)),A,b)
        if v>=c: lo=c
        else: hi=c
    return lo
D=[0.05*i for i in range(0,61)]
LS=[l0,3.4,4,5,8,20]
U=list(np.linspace(0,5,126))+[7,10,20]
for kap in [0.0,0.3,0.6,1.0,2.0,1e9]:
    print(kap, round(solve(D,LS,U,kap),4))
