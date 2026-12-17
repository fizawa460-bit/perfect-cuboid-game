# Check of the exact tree identity (sub-Mr, item 1) on random sphere triangulations with a random vertex set Omega
# (several components H).  Regions = components of S^2 minus the union of the graphs G_H.
#   (a) bipartite graph {H} u {regions}, H ~ R iff R touches H, is a tree, and deg(H) = f'_H (all faces of G_H);
#   (b) sum_H (f_H - 2) = M - 1 - #H,  f_H = faces of G_H that are not a single H-triangle,
#       M = regions that are not a single H-triangle (by the face lemma these are exactly the marked regions);
#   (c) M - 1 - #H = sum_{regions I counted in M} (2 - deg I) - 2   (only disc regions, deg I = 1, count positively).
import random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shell12-scripts'))
from gb_check import icosa, subdivide, orient_link, flip
def uf(n):
    p = list(range(n))
    def f(i):
        while p[i] != i: p[i] = p[p[i]]; i = p[i]
        return i
    def u(a, b): p[f(a)] = f(b)
    return f, u
def run(n, F, Om):
    link = orient_link(n, F)
    fv, uv = uf(n)
    for v in Om:
        for w in link[v]:
            if w in Om: uv(v, w)
    comp = {v: fv(v) for v in Om}; Hs = sorted(set(comp.values()))
    # regions: triangles glued along edges not in the union of the G_H (edge in G iff both ends in Omega)
    ft, ut = uf(len(F)); E = {}
    for i, (a, b, c) in enumerate(F):
        for x, y in ((a, b), (b, c), (c, a)):
            if not (x in Om and y in Om): E.setdefault((min(x, y), max(x, y)), []).append(i)
    for l in E.values():
        for i in l[1:]: ut(i, l[0])
    reg = {}
    for i in range(len(F)): reg.setdefault(ft(i), []).append(i)
    single = {r for r, l in reg.items() if len(l) == 1 and all(w in Om for w in F[l[0]])}
    adj = {r: set() for r in reg}
    for r, l in reg.items():
        for i in l:
            for w in F[i]:
                if w in Om: adj[r].add(comp[w])
    nodes = len(Hs) + len(reg); edges = sum(len(s) for s in adj.values())
    # connectivity of the bipartite graph
    fb, ub = uf(nodes); hid = {h: k for k, h in enumerate(Hs)}; rid = {r: len(Hs) + k for k, r in enumerate(reg)}
    for r, s in adj.items():
        for h in s: ub(rid[r], hid[h])
    tree = (edges == nodes - 1) and len({fb(i) for i in range(nodes)}) == 1
    # faces of each G_H separately (all faces, and non-single-triangle faces)
    okdeg = True; sumf = 0
    for h in Hs:
        Hset = {v for v in Om if comp[v] == h}
        fh, uh = uf(len(F)); E2 = {}
        for i, (a, b, c) in enumerate(F):
            for x, y in ((a, b), (b, c), (c, a)):
                if not (x in Hset and y in Hset): E2.setdefault((min(x, y), max(x, y)), []).append(i)
        for l in E2.values():
            for i in l[1:]: uh(i, l[0])
        faces = {}
        for i in range(len(F)): faces.setdefault(fh(i), []).append(i)
        fall = len(faces)
        fnt = sum(1 for l in faces.values() if not (len(l) == 1 and all(w in Hset for w in F[l[0]])))
        degH = sum(1 for r in adj if h in adj[r])
        okdeg &= (degH == fall); sumf += fnt - 2
    M = len(reg) - len(single)
    lhs_c = sum(2 - len(adj[r]) for r in reg if r not in single) - 2
    return tree, okdeg, sumf == M - 1 - len(Hs), lhs_c == M - 1 - len(Hs), len(Hs), M
rng = random.Random(11); tests = 0; bad = [0, 0, 0, 0]; mx = 0
for trial in range(150):
    n, F = icosa(); n, F = subdivide(n, F); n, F = subdivide(n, F)
    for _ in range(rng.randrange(50, 500)): flip(F, rng)
    for _ in range(8):
        p = rng.random() * 0.7 + 0.15
        Om = {v for v in range(n) if rng.random() < p}
        if not Om or len(Om) == n: continue
        res = run(n, F, Om); tests += 1; mx = max(mx, res[4])
        for k in range(4): bad[k] += (not res[k])
print("random sphere triangulations: %d vertex sets (up to %d components H); failures: tree %d, deg=f' %d, "
      "identity(b) %d, identity(c) %d" % (tests, mx, *bad))
