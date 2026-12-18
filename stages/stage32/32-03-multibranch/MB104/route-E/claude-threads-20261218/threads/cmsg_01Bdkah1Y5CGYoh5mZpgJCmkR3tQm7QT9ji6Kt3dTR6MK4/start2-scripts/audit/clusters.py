"""Cluster types (own derivation, double edges between smooth vertices allowed) and per-member receipt."""
import math, itertools, geo
pi = math.pi
# smooth neighbour u: list of 8 labels at positions 0..7: member index, 'S' smooth/non-competitor, 'F' free (competitor)
# cone member links: list of 4 labels (member index or 'S')
def chain(m):
    sm = []
    if m == 1:
        z = [0, 'S'] + ['F'] * 5 + ['S']
        return [z] * 4, [['S'] * 4]
    vw = list(range(m)) + ['S'] + ['F'] * (6 - m) + ['S']; vw = vw[:8]
    if m <= 5:
        z1 = [0, 'S'] + ['F'] * 5 + ['S']; zm = [m - 1, 'S'] + ['F'] * 5 + ['S']
    else:   # m=6: z1 link z6,v,q1,w,z6,F,F,F  (double edge z1-z6, opposite slots)
        z1 = [0, 'S', 'S', 'F', 'F', 'F', 'S', 'S']; zm = [m - 1, 'S', 'S', 'F', 'F', 'F', 'S', 'S']
    links = []
    for i in range(m):
        links.append([i - 1 if i > 0 else 'S', 'S', i + 1 if i < m - 1 else 'S', 'S'])
    return [vw, vw, z1, zm], links
def triangle():
    t = lambda i, j: [i, j, 'S', 'F', 'F', 'F', 'F', 'S']
    return [t(0, 2), t(1, 0), t(2, 1)], [[1, 2, 'S', 'S'], [2, 0, 'S', 'S'], [0, 1, 'S', 'S']]
def diamond():
    # members 0=p, 1=n1, 2=n2, 3=n3 ; smooth x (link n4,n3,n2,n1,n4,F,F,F), n4 (link x,n1,p,n3,x,F,F,F)
    x = ['S', 3, 2, 1, 'S', 'F', 'F', 'F']; n4 = ['S', 1, 0, 3, 'S', 'F', 'F', 'F']
    links = [[1, 2, 3, 'S'], [0, 2, 'S', 'S'], [0, 1, 'S', 3], [0, 2, 'S', 'S']]
    return [x, n4], links
TYPES = {"chain%d" % m: chain(m) for m in range(1, 7)}
TYPES["triangle"] = triangle(); TYPES["diamond"] = diamond()
def receipt(us, links, S, s, N=1 << 15, nonP=True):
    tot = len(S) * pi / 3
    for lab in us:
        comp = [k for k, x in enumerate(lab) if x == 'F' or (isinstance(x, int) and x in S)]
        sh = geo.shares(comp, s, N)
        tot += sum(sh[k] for k, x in enumerate(lab) if isinstance(x, int) and x in S)
    if nonP:
        for i, lk in enumerate(links):
            if i in S: continue
            pos = [k for k, x in enumerate(lk) if isinstance(x, int) and x in S]
            if not pos: continue
            sh = geo.shares(pos + [k + 4 for k in pos], s, N)
            tot += sum(sh.values()) / 2
    return tot / len(S)
def g(s, N=1 << 15, types=None, nonP=True):
    res = {}
    for name, (us, links) in TYPES.items():
        if types and name not in types: continue
        m = len(links); best = (1e9, None)
        for k in range(1, m + 1):
            for S in itertools.combinations(range(m), k):
                v = receipt(us, links, S, s, N, nonP)
                if v < best[0]: best = (v, S)
        res[name] = best
    return res
if __name__ == '__main__':
    import sys
    c = 1 / math.sqrt(1 + (pi / geo.L) ** 2); r1 = math.asinh(c)
    for s in [1.2, 1.25, 1.3, 1.3375, 1.4, 1.6]:
        r = g(s)
        w = min(r, key=lambda k: r[k][0])
        print("s=%.4f " % s + " ".join("%s:%.4f%s" % (k, v[0], v[1]) for k, v in r.items()))
        print("   worst all=%s %.5f F=%.4f | worst excl. diamond,chain6=%.5f" % (w, r[w][0], (1 - r[w][0] / pi) * math.exp(c * (s - r1)),
              min(v[0] for k, v in r.items() if k not in ('diamond', 'chain6'))), flush=True)
