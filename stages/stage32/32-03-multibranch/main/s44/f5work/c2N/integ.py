# enforce integrality of y_e = g - c.z (rows g - c.z >= 0 carry the y-rows; need already subtracted)
import itertools, math
from fractions import Fraction as Fr
NV=5
class FracCoef(Exception): pass
def lcmden(xs):
    d=1
    for x in xs: d=d*Fr(x).denominator//math.gcd(d,Fr(x).denominator)
    return d
def integralize(rows, nf, param_den_ok=None):
    """rows: list of (g, c) with g affine in NV params (len NV+1), c len nf.
    returns list of (rows', shift) where z = L*w + rho, rows' in w (integer c), or [] if no integral solutions.
    Raises FracCoef if a parameter coefficient is fractional (would need parity branching)."""
    L=lcmden([x for g,c in rows for x in c]) if nf else 1
    out=[]
    for rho in itertools.product(range(L),repeat=nf):
        R=[]; ok=True
        for g,c in rows:
            g2=tuple(g[:NV])+(Fr(g[NV])-sum(Fr(c[i])*rho[i] for i in range(nf)),)
            if any(Fr(x).denominator!=1 for x in g2[:NV]):
                raise FracCoef(str(g2))
            if Fr(g2[NV]).denominator!=1:
                if all(Fr(x)==0 for x in c) or True: ok=False; break
            R.append((g2,tuple(Fr(x)*L for x in c)))
        if ok: out.append((R,rho))
    return out
