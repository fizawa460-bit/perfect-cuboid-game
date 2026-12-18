"""Exact label criterion, checked on the octahedral tiling.
Claim (proof in sub-label2.md): two order-2 points of Gamma_0 (= order-8 vertices of the {3,8} tiling) at distance d have
the same label (same axis = same singular involution mod 2Q_B) iff v_sqrt2(2cosh d - 2) >= 4; different labels iff it is 3.
Check: enumerate tiling vertices (BFS in Delta(2,3,8) with S4 images, disc model, as in orbit238.py but rewritten),
identify 2cosh d = a + b sqrt2 (|a - b sqrt2| <= 2), and compare the valuation with the S4 label test (image in D4)."""
import math, cmath
from collections import defaultdict
S2 = math.sqrt(2)
b8 = math.acosh(math.cos(math.pi / 3) / math.sin(math.pi / 8)); P = math.tanh(b8 / 2)
def mul(m, n):
    a, b, c, d = m; e, f, g, h = n
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
def norm(m):
    a, b, c, d = m; s = cmath.sqrt(a * d - b * c); return (a / s, b / s, c / s, d / s)
def app(m, w):
    a, b, c, d = m; return (a * w + b) / (c * w + d)
w8 = cmath.exp(1j * math.pi / 8)
Z = norm((w8, 0, 0, 1 / w8)); Zi = norm((1 / w8, 0, 0, w8))
X = norm(mul((1, P, P, 1), mul((1j, 0, 0, -1j), (1, -P, -P, 1))))
pm = lambda p, q: tuple(p[q[i]] for i in range(4))
c4 = (1, 2, 3, 0); c4i = (3, 0, 1, 2); x2 = (1, 0, 2, 3)
K4 = {(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
D4 = set(); cc = (0, 1, 2, 3)
for _ in range(4):
    for k in K4: D4.add(pm(k, cc))
    cc = pm(c4, cc)
gens = [(X, x2), (Z, c4), (Zi, c4i)]
seen = {((0.0, 0.0), (0, 1, 2, 3))}; fr = [((1, 0, 0, 1), (0, 1, 2, 3))]; pts = defaultdict(set)
key = lambda w: (round(w.real, 9), round(w.imag, 9))
for depth in range(18):
    nf = []
    for m, p in fr:
        for g, gp in gens:
            m2 = norm(mul(m, g)); p2 = pm(p, gp); w = app(m2, 0)
            if abs(w) > 0.9985: continue
            k = (key(w), p2)
            if k in seen: continue
            seen.add(k); nf.append((m2, p2)); pts[key(w)].add(p2 in D4)
    fr = nf
def ident(x):
    for b in range(-400, 401):
        a = round(x - b * S2)
        if abs(x - a - b * S2) < 1e-6 * max(1, x) and abs(a - b * S2) <= 2 + 1e-9: return a, b
    return None
def val(a, b):
    v = 0
    while (a, b) != (0, 0) and a % 2 == 0: a, b = b, a // 2; v += 1
    return v
rows = {}; bad = 0; n = 0
for k, labs in pts.items():
    r = math.hypot(*k)
    if r < 1e-9: continue
    d = 2 * math.atanh(r); x = 2 * math.cosh(d); ab = ident(x)
    if ab is None or d > 6.0: continue
    v = val(ab[0] - 2, ab[1]); n += 1
    same = (v >= 4)
    if labs != {same}: bad += 1
    rows.setdefault(round(d, 4), (ab, v, labs))
print("vertices checked (d <= 6):", n, " mismatches with the valuation criterion:", bad, " both labels at one point:",
      sum(1 for l in pts.values() if len(l) > 1))
for d in sorted(rows)[:14]:
    (a, b), v, labs = rows[d]
    print("  d=%.4f  2cosh d = %d + %d sqrt2  v(2cosh d - 2) = %d  same label: %s" % (d, a, b, v, labs))
