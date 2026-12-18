"""G(d) := orbifold distance from c to v in (Omega; v of order 2), Omega = B(c,d) u B(v,s) (hyperbolic discs, v on dB(c,d)).
Upper half plane: v = i, c = i e^d.  Omega is a circular biangle: Moebius (z-p+)/(z-p-) -> sector of opening Theta,
power pi/Theta -> UHP.  d_Omega(c,v) = UHP distance of the images; G = 2 artanh(sqrt(tanh(d_Omega/2))) (z -> z^2 cover)."""
import cmath, math, sys
def corners(d, s):
    if d == math.inf:
        y0 = 1.0
    else:
        y0 = math.expm1(2*d) / (math.expm1(2*d) + 2 - 2*math.cosh(s))
    x0 = math.sqrt(math.sinh(s)**2 - (y0 - math.cosh(s))**2)
    return complex(x0, y0), complex(-x0, y0)
def d_omega(d, s, z1=None):
    if d < math.inf and 2*d <= s:      # B(c,d) inside B(v,s): Omega = B(v,s)
        return 2*math.atanh(math.tanh(d/2)/math.tanh(s/2)), 2*math.pi
    pp, pm = corners(d, s)
    M = lambda z: (z - pp) / (z - pm)
    # boundary sample points: top of B(c,d) (outer arc of D1), bottom of B(v,s) (outer arc of D2)
    top = complex(0, math.exp(2*d)) if d < 300 else None
    a_top = cmath.phase(M(top)) if top is not None else 0.0     # d = inf: top -> infinity -> M = 1
    a_bot = cmath.phase(M(complex(0, math.exp(-s))))
    a_v = cmath.phase(M(1j))
    # sector from a_top to a_bot going through a_v
    def norm(t): return t % (2*math.pi)
    t0 = a_top
    Th = norm(a_bot - t0); tv = norm(a_v - t0)
    if not (0 < tv < Th):
        t0 = a_bot; Th = norm(a_top - t0); tv = norm(a_v - t0)
        assert 0 < tv < Th
    def Z(z):
        w = M(z) * cmath.exp(-1j*t0)
        r, ph = abs(w), norm(cmath.phase(w))
        assert 0 < ph < Th, (ph, Th)
        return (r ** (math.pi/Th)) * cmath.exp(1j*ph*math.pi/Th)
    zv = Z(1j)
    if z1 is None:
        zc = Z(complex(0, math.exp(d)))
    else:
        zc = Z(z1)
    dist = 2*math.asinh(abs(zc - zv) / (2*math.sqrt(zc.imag*zv.imag)))
    return dist, Th
def G(d, s):
    dO, Th = d_omega(d, s)
    u = math.exp(-dO)
    y = math.sqrt((1-u)/(1+u)); one_minus_y = (2*u/(1+u))/(1+y)
    return math.log((1+y)/one_minus_y), dO, Th
if __name__ == '__main__':
    s = float(sys.argv[1]) if len(sys.argv) > 1 else math.acosh(1+math.sqrt(2))
    for d in [0.1, 0.3, 0.5, 1, 1.5, 2, 3, 4, 5, 7, 10, 12, 15, 18, 20, 25, 30]:
        g, dO, Th = G(d, s)
        print("d=%5.2f  d_Omega-d=%.6f  G-d=%.6f  Theta/pi=%.5f" % (d, dO-d, g-d, Th/math.pi))
