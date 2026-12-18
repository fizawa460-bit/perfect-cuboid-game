r"""Sanity check of the collar lemma (collar2.py) on explicit orbifolds built by Poincare's theorem.  [numerical only]
F = convex polygon v_0 v_1 ... v_m (vertices on a circle of radius rho at angles i*phi), p_i = midpoint of [v_{i-1}, v_i],
side pairings = half-turns at p_i, free side [v_m, v_0].  The vertex cycle {v_0..v_m} has angle sum = pi exactly (rho
solved for), so the free side closes up to the boundary geodesic gamma of the convex core = F / pairings, and
Gamma = <half-turns> is discrete, = *^m Z/2.  D = min_i d(p_i, gamma), computed over lifts h(free-side line), h words.
Hypotheses of the lemma checked on words: cone distances >= l, translation lengths >= l0."""
import math, random
import collar2 as C2
from sanity_ngon import mink, pt, halfturn, mul, app, tr, transl, dist
def unit(v): n = math.sqrt(abs(mink(v, v))); return tuple(x / n for x in v)
def midpoint(a, b): return unit(tuple(x + y for x, y in zip(a, b)))
def angle_at(a, b, c):    # angle at b between geodesics b->a, b->c (hyperboloid)
    def tang(x):
        w = tuple(xi + mink(x, b) * bi for xi, bi in zip(x, b)); return unit(w)
    ta, tc = tang(a), tang(c); return math.acos(max(-1, min(1, mink(ta, tc))))
def line_normal(a, b):     # Minkowski normal of the geodesic through a, b
    c = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]); return unit((-c[0], c[1], c[2]))
def build(m, phi, rho):
    V = [pt(rho, i * phi) for i in range(m + 1)]
    ang = sum(angle_at(V[(i - 1) % (m + 1)], V[i], V[(i + 1) % (m + 1)]) for i in range(m + 1))
    return V, ang
def solve_rho(m, phi):
    lo, hi = 0.01, 30.0
    for _ in range(100):
        mid = (lo + hi) / 2; _, a = build(m, phi, mid)
        if a > math.pi: lo = mid
        else: hi = mid
    return hi
def axis_of(A):
    from sanity_ngon import axis_normal
    return axis_normal(A)
def test(m, phi, W, grow=0.0):
    rho = solve_rho(m, phi) + grow; V, ang = build(m, phi, rho)     # grow > 0: angle sum < pi, F convex, still discrete
    P = [midpoint(V[i - 1], V[i]) for i in range(1, m + 1)]; R = [halfturn(p) for p in P]
    g = R[m - 1]
    for k in range(m - 2, -1, -1): g = mul(g, R[k])                 # rho_m ... rho_1 : v_0 -> v_m (boundary class)
    s = axis_of(g); lgam = transl(g)
    words = [([], [[1,0,0],[0,1,0],[0,0,1]])]; fr = words[:]
    for _ in range(W):
        nf = [(w + [k], mul(A, R[k])) for w, A in fr for k in range(m) if not (w and w[-1] == k)]
        words += nf; fr = nf
    D = min(math.asinh(abs(mink(p, app(A, s)))) for _, A in words for p in P)
    syst = min([transl(A) for w, A in words if len(w) % 2 == 0 and w and tr(A) > 3 + 1e-9] + [99])
    cone = min(dist(P[i], app(A, P[j])) for w, A in words[:400] for i in range(m) for j in range(m)
               if dist(P[i], app(A, P[j])) > 1e-4)
    return rho, ang, lgam, D, syst, cone
random.seed(3)
print("m  phi   rho(angle sum)    bdry   D      systole cone   M(D)   m>=M(D)?")
bad = 0
for m in range(3, 9):
    for phi, grow in [(2 * math.pi / (m + 1) * f, gr) for f in (0.5, 0.7, 0.85, 1.0, 1.1) for gr in (0.0, 0.3, 0.6)]:
        if m * phi >= 2 * math.pi: continue
        rho, ang, lg, D, syst, cone = test(m, phi, W=5 if m <= 5 else 4, grow=grow)
        ok_h = syst >= C2.L0 - 1e-9 and cone >= C2.L - 1e-9 and lg >= C2.L0 - 1e-9
        Mb = math.exp(C2.log_mlow(D))
        flag = ("OK" if Mb <= m + 1e-9 else "VIOLATED") if ok_h else "(hyp. fail)"
        bad += (flag == "VIOLATED")
        print("%d  %.3f %.3f(%.2f)  %.3f  %.3f  %.3f   %.3f  %.2f   %s" % (m, phi, rho, ang, lg, D, syst, cone, Mb, flag))
print("violations:", bad)
