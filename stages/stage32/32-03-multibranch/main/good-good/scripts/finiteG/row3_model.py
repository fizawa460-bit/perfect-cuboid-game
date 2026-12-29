# Row 3 ((1,1), delta=4, h=2) counting model for finite Gamma = D_N, H1=<1/z>, H2=<zeta/z>,
# with both h-points in an A-free (full) Gamma-orbit -- the case that Lemma Q excludes when Gamma is infinite.
# Search: C0 = path u -s1- v -s2- w in one generic orbit, X = a full generic orbit with a 2-colouring
# of its H1-/H2-orbits having exactly 2 disagreement points, plus full filler orbits; check all counts.
import itertools, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from groups import *
from models import leg_feasible

def run(N, nmax=12):
    Gr, st = dihedral(N)
    H1 = Gr.gen([(0, 1)]); H2 = Gr.gen([(1, 1)])
    gen = Orbit(Gr, frozenset([Gr.e]), H1, H2, 'gen')
    exc = [Orbit(Gr, C, H1, H2, 'exc%d' % j) for j, C in enumerate(st)]
    fill_sizes = [o.size for o in exc if o.allowed]          # {0,inf}
    res = []
    # 2-colourings of X: labels for H1-orbits and H2-orbits, colours in {0 (alpha), 2 (gamma)}
    F1, F2 = gen.horb
    for L1 in itertools.product((0, 2), repeat=len(F1)):
        for L2 in itertools.product((0, 2), repeat=len(F2)):
            l1 = {p: L1[j] for j, o in enumerate(F1) for p in o}
            l2 = {p: L2[j] for j, o in enumerate(F2) for p in o}
            hp = [p for p in range(gen.size) if l1[p] != l2[p]]
            if len(hp) != 2: continue
            vecs = [frozenset([0]), frozenset([0])] + [frozenset([l1[p], l2[p]]) for p in hp]  # u,w label alpha
            # span order: alpha and {alpha,gamma} -> order 4 ; sum zero automatic
            o1X = [sum(1 for p in range(gen.size) if l1[p] == c) for c in range(3)]
            o2X = [sum(1 for p in range(gen.size) if l2[p] == c) for c in range(3)]
            for fl in itertools.product(range(3), repeat=len(fill_sizes)):
                for g in itertools.product(range(4), repeat=3):
                    o1 = [o1X[c] + (2 if c == 0 else 0) for c in range(3)]   # u,v alpha
                    o2 = [o2X[c] + (2 if c == 0 else 0) for c in range(3)]   # v,w alpha
                    for sz, c in zip(fill_sizes, fl): o1[c] += sz; o2[c] += sz
                    for c in range(3): o1[c] += g[c] * gen.size; o2[c] += g[c] * gen.size
                    S = sum(o1); n = (S - 4) // 2
                    if (S - 4) % 2 or n < 1 or n > nmax: continue
                    e1 = leg_feasible(n, 2, o1, 2); e2 = leg_feasible(n, 2, o2, 2)
                    if e1 and e2:
                        res.append((n, L1, L2, fl, g, o1, o2, e1[0], e2[0]))
    return res

for N in range(2, 7):
    r = run(N)
    ns = sorted(set(x[0] for x in r))
    print('D%d row3 (h-points in a full orbit) feasible n<=12:' % N, ns)
    if r:
        best = min(r)
        print('  witness:', best)
