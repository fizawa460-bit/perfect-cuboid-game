# Certificate for Lemma C0' at rg=1.2, eps0=0.549:  every k != 1 in Delta(2,3,8)^+ moves some point of the
# lens B(v1,rg) cap B(v2,rg) by >= 2*eps0.  Structural reduction: such k moves M (in the lens) by < 2 eps0 < 1.1,
# so kM is an edge midpoint within 1.1 of M; k lies in the coset of Stab(M)={1,H}. List those cosets and check.
import numpy as np, math, sys
sys.argv=[sys.argv[0],'16']
exec(open('c0lens.py').read().split("for rg in")[0])   # builds elems, helpers
rg=1.2; eps0=0.999*math.asinh(math.sin(pi/8)*math.sinh(rg))
M=tdisk(L/2); pts=lens_pts(rg,90)
orb=[]
for A in elems.values():
    d=hd(act(A,M),M)
    if d<1.5: orb.append((round(float(d),6),A))
ds=sorted(set(o[0] for o in orb)); print("distinct d(M,kM) < 1.5 :",ds)
print("2*eps0 =",2*eps0)
worst=9
for d,A in orb:
    if d<1.1:
        m=float(hd(act(A,pts),pts).max())
        if np.allclose(norm(A),np.eye(2),atol=1e-6): continue
        worst=min(worst,m); print("d(M,kM)=%.4f  max lens displacement=%.4f"%(d,m))
print("min over k!=1 with d(M,kM)<1.1: %.5f  >= 2eps0=%.5f : %s"%(worst,2*eps0,worst>=2*eps0))
print("closed form 2*asinh(sin(pi/8)sinh rg) = %.5f"%(2*math.asinh(math.sin(pi/8)*math.sinh(rg))))
