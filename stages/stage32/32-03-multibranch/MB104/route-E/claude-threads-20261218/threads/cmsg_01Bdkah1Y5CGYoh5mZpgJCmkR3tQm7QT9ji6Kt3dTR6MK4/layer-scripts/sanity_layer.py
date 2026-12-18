"""Numerical sanity checks for sub-layer.md.
 1. (L): altitude h of the equilateral (pi/4) triangle of side l, h > l/2; distance from a vertex to every point of the
    opposite side >= h (hyperboloid model), so B(c, h) lies in the open star.
 2. (N): int_{-u0}^{u0} cosh u0 / cosh x dx = 2 gd(u0) cosh u0; random degree-1 closed curves in the annular cover
    (Fermi coordinates, l_gamma >= l0) avoiding the bulge have length >= coast_min_new(u0)."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
L = math.acosh(1 + math.sqrt(2)); L0 = 2 * L
def gd(x): return 2 * math.atan(math.tanh(x / 2))
def cmin(u0):
    if u0 <= 0: return L0
    return L0 - 2 * u0 + 2 * gd(u0) * math.cosh(u0) if u0 <= L else 2 * gd(L) * math.cosh(u0)
# 1. star lemma geometry
h = math.acosh(math.cosh(L) / math.cosh(L / 2))
def hyp(r, th): return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
def dist(p, q): return math.acosh(max(1.0, p[0] * q[0] - p[1] * q[1] - p[2] * q[2]))
A = hyp(0, 0); B = hyp(L, 0); C = hyp(L, math.pi / 4)
print("side check d(B,C) = %.6f (l = %.6f); h = %.6f > l/2 = %.6f" % (dist(B, C), L, h, L / 2))
mind = min(dist(A, tuple((1 - s) * b + s * c for b, c in zip(B, C))) for s in [i / 20000 for i in range(20001)]
           for _ in [0])
# the chord in the hyperboloid is not on the sheet: project
def onsheet(x):
    n = math.sqrt(x[0] ** 2 - x[1] ** 2 - x[2] ** 2); return tuple(v / n for v in x)
mind = min(dist(A, onsheet(tuple((1 - s) * b + s * c for b, c in zip(B, C)))) for s in [i / 20000 for i in range(20001)])
print("min distance vertex -> opposite side = %.6f (= h)" % mind)
# 2. neck lemma, full circle
for u0 in (0.3, 0.8, 1.2):
    n = 200000; hh = 2 * u0 / n
    I = sum(hh * math.cosh(u0) / math.cosh(-u0 + (i + .5) * hh) for i in range(n))
    print("u0=%.1f: integral %.6f  2gd cosh %.6f" % (u0, I, 2 * gd(u0) * math.cosh(u0)))
random.seed(3); worst = 1e9; tried = 0
def bulge_ok(t, u, u0, lg):
    dt = (t % lg); dt = min(dt, lg - dt)            # bump centred at t = 0 (mod l_gamma)
    return math.cosh(dt) * math.cosh(u) >= math.cosh(u0)
while tried < 4000:
    u0 = random.uniform(0.05, 2.5); lg = L0 * (1 + random.choice([0, 0, random.random()]))
    k = random.randint(3, 12); us = random.uniform(-4, 4)
    pts = [(0.0, us)] + sorted([(random.uniform(0, lg), random.uniform(-4, 4)) for _ in range(k)]) + [(lg, us)]
    pts = [(t + lg / 2, u) for t, u in pts]       # start opposite the bump
    # random back-and-forth: perturb t of interior points
    pts = [pts[0]] + [(t + random.gauss(0, 0.3), u) for t, u in pts[1:-1]] + [pts[-1]]
    ok = True; length = 0.0
    for (t1, u1), (t2, u2) in zip(pts, pts[1:]):
        m = 200
        for j in range(m):
            a = (j + .5) / m; t = t1 + a * (t2 - t1); u = u1 + a * (u2 - u1)
            if not bulge_ok(t, u, u0, lg): ok = False; break
            length += math.sqrt(((u2 - u1) / m) ** 2 + (math.cosh(u) * (t2 - t1) / m) ** 2)
        if not ok: break
    if not ok: continue
    tried += 1; worst = min(worst, length - cmin(u0))
print("random admissible degree-1 curves: %d, min(length - coast_min_new) = %.4f (>= 0 required)" % (tried, worst))
# tight family: u = +b(t) over the bump, u = 0 elsewhere (should approach the bound from above)
for u0 in (0.5, 1.0, 1.4):
    lg = L0; n = 100000; s = 0.0; prev = None
    for i in range(n + 1):
        t = -lg / 2 + lg * i / n; dt = abs(t)
        u = math.acosh(max(1.0, math.cosh(u0) / math.cosh(dt))) if dt < u0 else 0.0
        if prev: s += math.sqrt((u - prev[1]) ** 2 + (math.cosh((u + prev[1]) / 2) * (t - prev[0])) ** 2)
        prev = (t, u)
    print("u0=%.1f: graph of the bump has length %.4f, bound %.4f (old bound %.4f)" % (u0, s, cmin(u0), 2 * gd(min(u0, L)) * math.cosh(u0)))
