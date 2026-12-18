import sys; sys.path.insert(0,'.'); import mychain as M, math
from multiprocessing import Pool
pi=math.pi
def C(rg): return math.asinh(math.sin(pi/8)*math.sinh(rg))
def F(rg): return 2*math.asinh(math.sin(pi/3)*math.sinh(rg-M.RC))
def e(rg): return 0.999*min(C(rg),F(rg),2*(rg-M.ell/2),0.57)
J=[("C''","audited",dict(eps0=0.235)),
   ("C''","G rg1.2",dict(eps0=e(1.2),rg=1.2)),
   ("C''","G rg1.2 + Y' D6",dict(eps0=e(1.2),rg=1.2,D=6.0)),
   ("C''","Y' D6 only",dict(eps0=0.235,D=6.0)),
   ("C''","G rg1.2+Y' h.001",dict(eps0=e(1.2),rg=1.2,D=6.0,h=0.001,T1=15.5,T2=17.5)),
   ("C''","G rg1.2+Y' D=T-3 (T0=3)",dict(eps0=e(1.2),rg=1.2,D=None)),
   ("C''","rg1.0 eps0.2412",dict(eps0=e(1.0),rg=1.0)),
   ("C''","rg1.2 eps0 0.45 (no C0')",dict(eps0=0.45,rg=1.2)),
   ("K_near","audited",dict(eps0=0.235)),
   ("K_near","rg1.02 eps.2759 +Y'",dict(eps0=0.2759,rg=1.02,D=6.0)),
   ("C'","G+Y'",dict(eps0=e(1.2),rg=1.2,D=6.0)),
   ("cone6","G+Y'",dict(eps0=e(1.2),rg=1.2,D=6.0)),
]
def f(j):
    row,lab,kw=j
    if lab.startswith("G rg1.2+Y' D=T-3"): return row,lab,None
    b,i=M.bound(row,**kw); return row,lab,(round(b,4),{k:round(v,3) for k,v in i.items()},kw.get('eps0'))
if __name__=='__main__':
    print("eps0(1.2)=%.5f C=%.5f F=%.5f"%(e(1.2),C(1.2),F(1.2)))
    with Pool(4) as p:
        for r in p.map(f,J): print(r,flush=True)
