import math, itertools, kite
pi = math.pi; L = kite.L
sig = math.sqrt(1 + (pi / L) ** 2); c = 1 / sig; r1 = math.asinh(c)
def clusters():
    """yield (name, m, list of smooth nbrs as (member->position dict, free positions))"""
    for m in range(1, 6):
        vw = ({i: i for i in range(m)}, list(range(m + 1, 7)))
        z1 = ({0: 0}, list(range(2, 7)))
        zm = ({m - 1: 0}, list(range(2, 7)))
        us = [vw, vw, z1, zm] if m > 1 else [vw, vw, z1, z1]
        yield "chain%d" % m, m, us
    tri = lambda i, j: ({i: 0, j: 1}, list(range(3, 7)))
    yield "triangle", 3, [tri(0, 1), tri(1, 2), tri(2, 0)]
def receipt(m, us, S, s, n):
    tot = len(S) * pi / 3
    for mem, free in us:
        Pset = [mem[i] for i in S if i in mem] + free
        sh = kite.shares(Pset, s, n)
        tot += sum(sh[mem[i]] for i in S if i in mem)
    return tot / len(S)
def g(s, n=150, verbose=False):
    best = (1e9, None)
    for name, m, us in clusters():
        for k in range(1, m + 1):
            for S in itertools.combinations(range(m), k):
                v = receipt(m, us, S, s, n)
                if v < best[0]: best = (v, (name, S))
    return best
if __name__ == '__main__':
    for s in [0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 2.2, 2.4]:
        v, w = g(s)
        print("s=%.2f g=%.4f worst=%s F=%.4f" % (s, v, w, (1 - v / pi) * math.exp(c * (s - r1))), flush=True)
