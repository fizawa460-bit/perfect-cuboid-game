import numpy as np, itertools
XL, WL = np.polynomial.legendre.leggauss(60)
U = (XL + 1) / 2; WU = WL / 2

def seg_dist(p, a, b):
    t = ((p - a) / (b - a)).real if b != a else 0
    t = min(1, max(0, t)); return abs(p - (a + (b - a) * t))

def piece(a, m, W, polys, nsub):
    """integral over t = a + (m-a) u^2, u in [0,1], of P dt / y with y = sqrt(m-a) u s(t), s = sqrt(prod_{w != a}(t-w))
    returns list of integrals, s at u=1 (sign-fixed); subdivide u into nsub pieces for accuracy."""
    c = m - a; oth = np.array([w for w in W if w != a])
    us = []; ws = []
    bps = sorted(set([k / nsub for k in range(nsub + 1)] + [2.0 ** (-k) for k in range(1, 45)] + [0.0]))
    for lo, hi in zip(bps[:-1], bps[1:]):
        us.append(lo + (hi - lo) * U); ws.append((hi - lo) * WU)
    u = np.concatenate(us); wgt = np.concatenate(ws)
    t = a + c * u ** 2
    s = np.sqrt(np.prod(t[:, None] - oth[None, :], axis=1))
    for i in range(1, len(s)):
        if abs(s[i] - s[i - 1]) > abs(s[i] + s[i - 1]): s[i] = -s[i]
    sc = np.sqrt(c)
    vals = [np.sum(wgt * 2 * sc * np.polyval(P, t) / s) for P in polys]
    return vals, s[-1], sc

def cycle(W, j, k, polys):
    a, b = W[j], W[k]; others = [W[m] for m in range(len(W)) if m not in (j, k)]
    L = abs(b - a); best = None
    for h in [0, 0.25, -0.25, 0.5, -0.5, 0.8, -0.8, 1.2, -1.2]:
        m = (a + b) / 2 + h * 1j * (b - a)
        dmin = min(min(seg_dist(o, a, m), seg_dist(o, m, b)) for o in others)
        if best is None or dmin > best[0] * 1.5: best = (dmin, m)
    dmin, m = best
    lm = max(abs(m - a), abs(b - m))
    nsub = int(min(400, max(4, 3 * lm / max(dmin, 1e-12))))
    v1, s1end, sc1 = piece(a, m, W, polys, nsub)
    v2, s2end, sc2 = piece(b, m, W, polys, nsub)
    y1 = sc1 * s1end; y2 = sc2 * s2end            # y at m from both pieces
    sgn = 1 if abs(y1 - y2) < abs(y1 + y2) else -1
    # integral a->m (v1) + m->b = -(integral b->m with branch matched) = -sgn*v2
    return [2 * (x - sgn * z) for x, z in zip(v1, v2)], dmin / L

def all_periods(W, polys, N=None):
    res = []; mind = 9
    for j, k in itertools.combinations(range(len(W)), 2):
        v, md = cycle(W, j, k, polys); res.append(v); mind = min(mind, md)
    return np.array(res), mind
