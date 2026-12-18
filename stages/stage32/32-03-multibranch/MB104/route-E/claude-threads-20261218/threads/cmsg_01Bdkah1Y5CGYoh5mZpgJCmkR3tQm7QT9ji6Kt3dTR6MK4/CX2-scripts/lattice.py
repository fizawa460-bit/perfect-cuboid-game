"""Lattice refinement (exploratory, numerical): C2 c Fix(Gamma0) = vertices of the {3,8} tiling (equilateral pi/4
triangles, side l_min).  Omega = B(c,d) u B(u,rho), B(u,rho) containing v = 0 and no tiling vertex outside B(c,d)
other than v.  Omega is a circular biangle (explicit map); orbifold (Omega; v) via Riemann map with Phi(0) = v, then z^2."""
import math, cmath, sys
LM = math.acosh(1 + math.sqrt(2))
def mob(a, z): return (z + a)/(1 + a.conjugate()*z)
def hd(z, w): return 2*math.atanh(min(abs((z - w)/(1 - w.conjugate()*z)), 1 - 1e-17))
def rot(p, th, z): return mob(p, cmath.exp(1j*th)*mob(-p, z))
def verts(alpha, R=5.0):
    t = math.tanh(LM/2); out = [0j]; todo = [(0j, t*cmath.exp(1j*alpha))]
    while todo:
        p, q = todo.pop()
        for k in range(8):
            n = rot(p, k*math.pi/4, q)
            if hd(0j, n) > R: continue
            if all(abs(n - m) > 1e-9 for m in out):
                out.append(n); todo.append((n, p))
    return out
def hdisc(u, rho):        # hyperbolic disc -> Euclidean (centre, radius) in the unit disc
    r0 = abs(u); 
    if r0 < 1e-15: return 0j, math.tanh(rho/2)
    e = u/r0; D = 2*math.atanh(r0)
    a = math.tanh((D - rho)/2); b = math.tanh((D + rho)/2)      # signed positions along e
    return e*(a + b)/2, (b - a)/2
def d_union(C1, C2, z1, z2):
    (c1, r1), (c2, r2) = C1, C2
    dd = abs(c2 - c1)
    if dd + r2 <= r1: return None
    if dd + r1 <= r2: return None
    # circle intersection
    a = (r1*r1 - r2*r2 + dd*dd)/(2*dd); h = math.sqrt(max(r1*r1 - a*a, 0)); e = (c2 - c1)/dd
    pp = c1 + a*e + 1j*h*e; pm = c1 + a*e - 1j*h*e
    M = lambda z: (z - pp)/(z - pm); norm = lambda x: x % (2*math.pi)
    b1 = c1 - r1*e; b2 = c2 + r2*e           # far points of each circle (outside the other disc)
    t1, t2 = cmath.phase(M(b1)), cmath.phase(M(b2))
    tz = cmath.phase(M(z2))
    t0 = t1; Th = norm(t2 - t1)
    if not (0 < norm(tz - t0) < Th): t0 = t2; Th = norm(t1 - t2)
    def Z(z):
        w = M(z)*cmath.exp(-1j*t0); ph = norm(cmath.phase(w)); assert 0 < ph < Th
        return abs(w)**(math.pi/Th)*cmath.exp(1j*ph*math.pi/Th)
    A, B = Z(z1), Z(z2)
    return 2*math.asinh(abs(A - B)/(2*math.sqrt(A.imag*B.imag)))
def Gorb(D):
    u = math.exp(-D); y = math.sqrt((1-u)/(1+u)); om = (2*u/(1+u))/(1+y)
    return math.log((1+y)/om)
def best(alpha, d=12.0, V=None, nr=24, nth=48):
    V = V or verts(alpha)
    ac = math.tanh(d)/2; C1 = (complex(ac, 0), ac); c = complex(math.tanh(d/2), 0)
    outside = [p for p in V if abs(p) > 1e-12 and abs(p - ac) >= ac - 1e-12]
    bestG = None
    for i in range(nr + 1):
        r = 1.2*i/nr
        for j in range(nth if i else 1):
            u = math.tanh(r/2)*cmath.exp(2j*math.pi*j/nth)
            rho = min(hd(u, p) for p in outside) - 1e-9
            if hd(u, 0j) >= rho: continue
            dO = d_union(C1, hdisc(u, rho), c, 0j)
            if dO is None: continue
            g = Gorb(dO) - d
            if bestG is None or g < bestG[0]: bestG = (g, r, j, rho)
    return bestG
if __name__ == '__main__':
    # sanity: u = 0, rho = l_min reproduces the biangle value 1.45368
    ac = math.tanh(12.0)/2
    print("sanity", Gorb(d_union((complex(ac, 0), ac), (0j, math.tanh(LM/2)), complex(math.tanh(6.0), 0), 0j)) - 12.0)
    worst = 0
    for k in range(0, 23):
        al = math.radians(k*22.5/22)      # alpha in [0, 22.5 deg] suffices (reflection symmetry)
        b = best(al)
        worst = max(worst, b[0])
        print("alpha=%5.2f deg  best Delta=%.4f (r=%.2f, rho=%.3f)" % (math.degrees(al), b[0], b[1], b[3]), flush=True)
    print("worst over alpha: %.4f  e^Delta=%.3f" % (worst, math.exp(worst)))
