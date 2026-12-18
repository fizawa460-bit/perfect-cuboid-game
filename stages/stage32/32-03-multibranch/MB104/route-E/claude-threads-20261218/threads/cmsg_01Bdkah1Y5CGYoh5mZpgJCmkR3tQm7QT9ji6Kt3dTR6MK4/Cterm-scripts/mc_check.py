"""[sub-Cterm] independent Monte-Carlo check of h(t), own(t), e(t) (area-uniform sampling in B(v,Rc))."""
import math, random, kite_geo as G
random.seed(1); pi = math.pi; RC = G.RC; N = 1500000
Atot = 2 * pi * (math.cosh(RC) - 1)
ts = [1.9, 1.96, 2.0, 2.05]; hits = [0] * len(ts); tot = 0
for _ in range(N):
    r = math.acosh(1 + random.random() * (math.cosh(RC) - 1)); th = random.random() * 2 * pi
    x = G.pt(r, th); k = int(th // (pi / 4)) % 8
    if not G.in_share(x, k, 3): continue
    tot += 1; d0 = G.dist(x, G.P[0])
    for i, t in enumerate(ts):
        if d0 < t: hits[i] += 1
print("share area MC %.5f (pi/3 %.5f)" % (Atot * tot / N, pi / 3))
for t, hh in zip(ts, hits):
    h = Atot * hh / N; se = Atot * math.sqrt(hh * (1 - hh / N)) / N
    print("t=%.2f h=%.5f +- %.5f  e=pi/3+4h-pi=%.5f +- %.5f" % (t, h, se, pi / 3 + 4 * h - pi, 4 * se))
