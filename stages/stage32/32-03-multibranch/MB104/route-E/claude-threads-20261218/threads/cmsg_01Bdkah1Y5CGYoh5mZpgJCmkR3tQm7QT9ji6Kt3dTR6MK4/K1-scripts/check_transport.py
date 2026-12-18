# Numerical check of Lemma K-prof part (a): for q on the geodesic through z(s) in direction z'(s),
#   |d/ds A_{z0}^{-1} A_{z(s)} q|_hyp = sqrt((e^{w}-1)^2 + (d_perp w)^2 sinh^2 d(q,z(s)))   (exact identity)
# and the transport bound d(G(z1), A_{z0} z1) <= int |e^w-1| + |d_perp w| sinh(L-s) ds.  Disk model, stdlib only.
import cmath, math, random
from math import log, sinh, cosh, tanh, atanh, sqrt
def phi(a, z): return (z - a) / (1 - a.conjugate() * z)
def phiinv(a, z): return (z + a) / (1 + a.conjugate() * z)
def dhyp(a, b): return 2 * atanh(abs(phi(a, b)))
def mk(rng):
    c2 = complex(rng.uniform(-.6, .6), rng.uniform(-.6, .6)); c3 = complex(rng.uniform(-.5, .5), rng.uniform(-.5, .5))
    s = rng.uniform(0.25, 0.45); rot = cmath.exp(1j * rng.uniform(0, 2 * math.pi)); b = complex(rng.uniform(-.2, .2), rng.uniform(-.2, .2))
    G = lambda z: phiinv(b, rot * s * (z + c2 * z * z + c3 * z ** 3) / 0.5)
    return G
def Gp(G, z, h=1e-6): return (G(z + h) - G(z - h)) / (2 * h)
def w(G, z): g = G(z); return log(abs(Gp(G, z)) * (1 - abs(z) ** 2) / (1 - abs(g) ** 2))
def A(G, z):
    g = G(z); e = Gp(G, z); e /= abs(e)
    return lambda q: phiinv(g, e * phi(z, q))
def geo(z0, z1):
    dirn = phi(z0, z1); dirn /= abs(dirn); L = dhyp(z0, z1)
    return (lambda s: phiinv(z0, tanh(s / 2) * dirn)), L
rng = random.Random(1); worst_id = 0; worst_ratio = 0; worst_old = 0; n = 0
for trial in range(300):
    G = mk(rng)
    z0 = complex(rng.uniform(-.3, .3), rng.uniform(-.3, .3)); z1 = complex(rng.uniform(-.3, .3), rng.uniform(-.3, .3))
    zz, L = geo(z0, z1)
    if L < 0.05: continue
    A0inv_q = None
    N = 400; hs = L / N; rhs = 0; rhs_old = 0
    Az0 = A(G, z0); g0, e0 = G(z0), Gp(G, z0) / abs(Gp(G, z0))
    Ainv0 = lambda p: phiinv(z0, phi(g0, p) / e0)
    def K(s): return Ainv0(A(G, zz(s))(z1))
    for i in range(N):
        s = (i + .5) * hs; z = zz(s); hh = 1e-4
        zf = zz(s + hh); vE = (zf - zz(s - hh)); vE /= abs(vE)        # Euclidean unit tangent
        nE = 1j * vE
        lam = 2 / (1 - abs(z) ** 2)
        dperp = (w(G, z + 1e-5 * nE) - w(G, z - 1e-5 * nE)) / (2e-5) / lam
        dpar = (w(G, z + 1e-5 * vE) - w(G, z - 1e-5 * vE)) / (2e-5) / lam
        ww = w(G, z); dd = L - s
        pred = sqrt((math.exp(ww) - 1) ** 2 + dperp ** 2 * sinh(dd) ** 2)
        # actual speed of K(s)q measured hyperbolically at the point K(s)q
        k1, k2 = K(s - hh), K(s + hh); km = K(s)
        speed = abs(k2 - k1) / (2 * hh) * 2 / (1 - abs(km) ** 2)
        if pred > 1e-9: worst_id = max(worst_id, abs(speed / pred - 1))
        rhs += (abs(math.exp(ww) - 1) + abs(dperp) * sinh(dd)) * hs
        rhs_old += (abs(math.exp(ww) - 1) * cosh(dd) + sqrt(dperp ** 2 + dpar ** 2) * sinh(dd)) * hs
    lhs = dhyp(G(z1), Az0(z1)); n += 1
    worst_ratio = max(worst_ratio, lhs / rhs); worst_old = max(worst_old, lhs / rhs_old)
print("trials", n, " max |speed/pred - 1| = %.2e" % worst_id)
print("max LHS/RHS_new = %.4f   max LHS/RHS_old(cosh, full grad) = %.4f" % (worst_ratio, worst_old))

# Check of Lemma K-prof part (b) in its strongest (pointwise boundary data) form:
#   |d_phi w(z)| <= (1/(pi sinh R)) int |w(R,th)| |cos(th-phi)| dth + G2(R) M(sup_B |w|)
import sys; sys.path.insert(0, '.')
from chain3 import G2
rng = random.Random(7); worst = 0; cnt = 0
for trial in range(400):
    G = mk(rng); z = complex(rng.uniform(-.2, .2), rng.uniform(-.2, .2)); R = rng.choice([0.5, 1.0, 1.5, 2.0])
    r = tanh(R / 2)
    if r > 0.8: continue
    Wf = lambda p: w(G, phiinv(z, p))                 # w in coordinates centred at z (isometry invariant)
    try:
        nt = 720; circ = [Wf(r * cmath.exp(1j * (k + .5) * 2 * math.pi / nt)) for k in range(nt)]
        sup = max(abs(Wf(rr * cmath.exp(1j * 2 * math.pi * k / 60))) for rr in [r * j / 12 for j in range(13)] for k in range(60))
    except (ValueError, ZeroDivisionError): continue
    M = math.exp(2 * sup) - 1 - 2 * sup
    for phiang in [k * math.pi / 8 for k in range(16)]:
        e = cmath.exp(1j * phiang); h = 1e-5
        der = (Wf(h * e) - Wf(-h * e)) / (2 * h) / 2      # hyperbolic directional derivative (lambda(0)=2)
        bnd = sum(abs(c) * abs(math.cos((k + .5) * 2 * math.pi / nt - phiang)) for k, c in enumerate(circ)) * 2 * math.pi / nt / (math.pi * sinh(R)) + G2(R) * M
        worst = max(worst, abs(der) / bnd); cnt += 1
print("part (b) strong form: cases %d, max |d_phi w| / bound = %.4f" % (cnt, worst))
