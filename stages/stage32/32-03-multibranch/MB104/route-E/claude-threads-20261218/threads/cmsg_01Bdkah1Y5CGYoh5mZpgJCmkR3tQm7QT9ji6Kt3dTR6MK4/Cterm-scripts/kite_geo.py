"""[sub-Cterm] Geometry of the C-centred area assignment.
Star of a smooth vertex v = regular {3,8} octagon in H^2 (hyperboloid model), p_k at distance l, angle k*pi/4.
Kite_k(v) = points of T_k=(v,p_k,p_{k+1}) nearer to v than to p_k, p_{k+1} (area pi/12 each).
C at p0; a second C (if any) at p3 (or p5, mirror image).  c's share of v's kites = Voronoi half w.r.t. p3.
Outputs: max distance from p0 to each kite (vertices of the kite), h(t) = area{share, d(p0,.)<t},
own(t) = area{own 4 kites of the cone point, d<t}, e(t) = own + 4h - pi, ratio e^{ct}/e(t)."""
import math, sys
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); SIG = math.sqrt(1 + (pi / L) ** 2); c = 1 / SIG
RC = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))
def pt(r, th): return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
def mink(a, b): return a[0] * b[0] - a[1] * b[1] - a[2] * b[2]
def dist(a, b): return math.acosh(max(1.0, mink(a, b)))
def mid(a, b):
    s = tuple(x + y for x, y in zip(a, b)); n = math.sqrt(mink(s, s)); return tuple(x / n for x in s)
def cen(a, b, cc):
    s = tuple(x + y + z for x, y, z in zip(a, b, cc)); n = math.sqrt(mink(s, s)); return tuple(x / n for x in s)
v = pt(0, 0); P = [pt(L, k * pi / 4) for k in range(8)]
def kite_vertices(k):
    a, b = P[k], P[(k + 1) % 8]; return [v, mid(v, a), cen(v, a, b), mid(v, b)]
# region test in polar coords about v: point (r,th) in kite_k  <=> th in sector k and nearer v than p_k,p_{k+1}
def in_share(x, k, other):
    a, b = P[k], P[(k + 1) % 8]
    dv = dist(x, v)
    if dv > dist(x, a) or dv > dist(x, b): return False
    if other is None: return True
    return dist(x, P[0]) <= dist(x, P[other])
def h_table(ts, other=3, nr=500, nth=400):
    """area of {x in kites of v, x in c's Voronoi half, d(p0,x)<t} for each t in ts (midpoint rule, polar about v)."""
    out = [0.0] * len(ts); rmax = RC + 1e-9
    dr = rmax / nr
    for k in range(8):
        dth = (pi / 4) / nth
        for i in range(nth):
            th = k * pi / 4 + (i + 0.5) * dth
            for j in range(nr):
                r = (j + 0.5) * dr; x = pt(r, th)
                if not in_share(x, k, other): continue
                dA = math.sinh(r) * dr * dth; d0 = dist(x, P[0])
                for m, t in enumerate(ts):
                    if d0 < t: out[m] += dA
    return out
def own_table(ts, nr=600, nth=600):
    """own kites of the cone point: 4 x area{x in kite of A in a pi/4 triangle, d(A,x)<t}. Triangle with A at origin,
    B=(l,0), C=(l,pi/4); polar about A."""
    A = pt(0, 0); B = pt(L, 0); Cc = pt(L, pi / 4); out = [0.0] * len(ts); dr = RC / nr; dth = (pi / 4) / nth
    for i in range(nth):
        th = (i + 0.5) * dth
        for j in range(nr):
            r = (j + 0.5) * dr; x = pt(r, th)
            if r > dist(x, B) or r > dist(x, Cc): continue
            dA = math.sinh(r) * dr * dth
            for m, t in enumerate(ts):
                if r < t: out[m] += dA
    return [4 * o for o in out]
if __name__ == '__main__':
    print("l=%.6f Rc=%.6f c=%.6f  kite area pi/12=%.6f" % (L, RC, c, pi / 12))
    for k in range(8):
        dv = [dist(P[0], q) for q in kite_vertices(k)]
        print("kite %d: d(p0, v, m_k, centre, m_k+1) = %s  max %.4f" % (k, " ".join("%.4f" % d for d in dv), max(dv)))
    print("d(p0,p3)=%.6f d(p0,p2)=%.6f d(p0,p4)=%.6f" % (dist(P[0], P[3]), dist(P[0], P[2]), dist(P[0], P[4])))
    nr = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    ts = [1.0 + 0.05 * i for i in range(31)]
    H3 = h_table(ts, 3, nr, nr); H0 = h_table(ts, None, nr, nr); OW = own_table(ts, nr, nr)
    print("total share (t=2.5): %.6f (pi/3=%.6f); full kites %.6f (2pi/3=%.6f); own %.6f (pi/3)" % (H3[-1], pi / 3, H0[-1], 2 * pi / 3, OW[-1]))
    print("   t     own      h(t)   e(t)=own+4h-pi   e^{ct}/e   e(t)/(2pi/3)")
    for t, o, hh in zip(ts, OW, H3):
        e = o + 4 * hh - pi
        print("%.3f  %.5f  %.5f  %9.5f  %9.4f  %8.4f" % (t, o, hh, e, math.exp(c * t) / e if e > 0 else float('inf'), e / (2 * pi / 3)))
    print("old (star, t=l+Rc=%.4f): e^{ct}/(2pi/3) = %.4f" % (L + RC, math.exp(c * (L + RC)) / (2 * pi / 3)))
