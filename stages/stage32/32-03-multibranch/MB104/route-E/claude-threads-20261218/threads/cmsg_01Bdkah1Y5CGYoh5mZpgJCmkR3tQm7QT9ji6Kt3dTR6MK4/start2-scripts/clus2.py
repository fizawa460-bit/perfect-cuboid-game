"""clus.py (full-competitor cluster/kite bound) + kites of non-P cluster members (Lemma K, final form).
A non-P member x has cone star: its X-link (4 cyclic positions) lifts to H^2 positions k, k+4; the X-area of the part of
K_x allocated to a P member at link position k is [share_H(k) + share_H(k+4)]/2 (no other cones in x's link)."""
import math, itertools, json, sys, kite, clus
pi = math.pi
def mlinks(name, m):
    """member i -> (positions of other members in its X-link 4-cycle, as dict member->pos)"""
    if name == 'triangle':
        return {0: {1: 0, 2: 1}, 1: {2: 0, 0: 1}, 2: {0: 0, 1: 1}}
    out = {}
    for i in range(m):
        d = {}
        if i - 1 >= 0: d[i - 1] = 0          # link cycle: q_{i-1} (or z1), v, q_{i+1} (or zm), w
        if i + 1 < m: d[i + 1] = 2
        out[i] = d
    return out
def receipt(name, m, us, S, s, n):
    r = clus.receipt(m, us, S, s, n) * len(S)
    ml = mlinks(name, m)
    for x in range(m):
        if x in S: continue
        pos = [p for y, p in ml[x].items() if y in S]
        if not pos: continue
        Pset = sorted(pos + [p + 4 for p in pos]); d = kite.shares(Pset, s, n)
        r += sum(d.values()) / 2
    return r / len(S)
def g(s, n=150):
    best = (1e9, None)
    for name, m, us in clus.clusters():
        for k in range(1, m + 1):
            for S in itertools.combinations(range(m), k):
                v = receipt(name, m, us, S, s, n)
                if v < best[0]: best = (v, (name, S))
    return best
if __name__ == '__main__':
    out = {}
    for i in range(17):
        s = 1.25 + 0.0125 * i
        a, wa = g(s, 150); b, wb = g(s, 300); v = 0.995 * min(a, b)
        out["%.4f" % s] = v
        print("s=%.4f g(150)=%.5f g(300)=%.5f worst=%s F(0.995)=%.4f" % (s, a, b, wb, (1 - v / pi) * math.exp(clus.c * (s - clus.r1))), flush=True)
    json.dump(out, open("kgrid2.json", "w"), indent=0)
