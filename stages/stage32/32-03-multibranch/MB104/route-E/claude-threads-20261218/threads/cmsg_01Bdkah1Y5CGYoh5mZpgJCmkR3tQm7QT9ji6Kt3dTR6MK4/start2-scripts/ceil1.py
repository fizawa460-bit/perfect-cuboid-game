"""Ceiling of the layer-1 (kite) method: same as clus.g but with NO competitors in the free link positions
(an upper bound for any refinement of which free positions may be P).  Not a bound on the surface."""
import clus, kite, itertools, math
pi = math.pi
def gfree(s, n=120):
    best = (1e9, None)
    for name, m, us in clus.clusters():
        us0 = [(mem, []) for mem, free in us]
        for k in range(1, m + 1):
            for S in itertools.combinations(range(m), k):
                v = clus.receipt(m, us0, S, s, n)
                if v < best[0]: best = (v, (name, S))
    return best
if __name__ == '__main__':
    for s in [1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 2.2, 2.4]:
        v, w = gfree(s)
        print("s=%.2f g_nocomp=%.4f (/pi %.3f) worst=%s F=%.4f" % (s, v, v / pi, w, (1 - v / pi) * math.exp(clus.c * (s - clus.r1))), flush=True)
