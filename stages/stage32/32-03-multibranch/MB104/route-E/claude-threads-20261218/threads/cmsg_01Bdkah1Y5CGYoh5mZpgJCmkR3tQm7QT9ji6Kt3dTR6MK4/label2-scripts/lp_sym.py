"""Reduced LP of lp_weights.py.  The LP is invariant under relabelling the octahedron by h in S4 (types, points, sigma all
conjugated; kappa is equivariant), so an optimum can be averaged to be conjugation-invariant: w constant on the five
conjugacy classes of S4 (id, double transpositions = K4\\id, 4-cycles, transpositions, 3-cycles), b(x) = b for all x.
C'' (K4-invariant family) is the slice w_id = w_dt, w_4c = w_tr.  We minimise lambda = L/s over all symmetric weightings,
for several sets of allowed types."""
import sys, itertools
sys.path.insert(0, '/home/user/work/label')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import credits as C
from lp import linprog_free
G = C.G; V = C.verts; I = C.I
dot = lambda u, v: sum(a * b for a, b in zip(u, v))
faces = [f for f in itertools.combinations(V, 3) if all(dot(u, v) == 0 for u, v in itertools.combinations(f, 2))]
def order(A):
    k, P = 1, A
    while P != I: P = C.mul(P, A); k += 1
    return k
def cclass(A):
    o = order(A)
    if o == 1: return 0
    if o == 3: return 4
    if o == 4: return 2
    return 1 if C.s3class(A) == 'id' else 3          # order 2: in K4 -> double transposition, else transposition
NAMES = ['id', 'dt(K4)', '4c', 'tr', '3c']
def kappa(r, x):
    if r == I: return 0.0
    k = 1.0 if C.app(r, x) == x else 0.0
    nb = [y for y in V if dot(x, y) == 0]
    for y in nb:
        if C.app(r, tuple(a + b for a, b in zip(x, y))) == tuple(a + b for a, b in zip(x, y)): k += 0.5
    for y, z in itertools.combinations(nb, 2):
        if dot(y, z) == 0:
            cen = tuple(a + b + c for a, b, c in zip(x, y, z))
            if C.app(r, cen) == cen: k += 1 / 3
    return k
def fixc(r, f):
    cen = tuple(sum(c) for c in zip(*f)); return 1.0 if C.app(r, cen) == cen else 0.0
cl = [cclass(A) for A in G]
def solve(allowed, fix=None, interior_only=False):
    n = 5 + 3; iW, iB0, iB, iL = 0, 5, 6, 7
    A, b = [], []; seen = set()
    def le(co, rhs):
        row = [0.0] * n
        for i, c in co: row[i] += c
        key = (tuple(round(v, 9) for v in row), round(rhs, 9))
        if key in seen: return
        seen.add(key); A.append(row); b.append(rhs)
    for c in range(5): le([(iW + c, -1)], 0)
    for t in allowed:
        tau = G[t]; le([(iB0, 1), (iW + cl[t], -1)], 0)
        bt = {x: [(iW + cl[s], kappa(C.mul(C.inv(G[s]), tau), x)) for s in range(24)] for x in V}
        for f in faces:
            for kk in ((3,) if interior_only else (1, 2, 3)):
                for K in itertools.combinations(f, kk):
                    co = []
                    for x in K: co += [(i, -c / 4) for i, c in bt[x]] + [(iB, 0.25)]
                    if kk < 3: co += [(iW + cl[s], -(1 - kk / 3) * fixc(C.mul(C.inv(G[s]), tau), f)) for s in range(24)]
                    le(co, 0)
    le([(iB0, 1), (iB, 2), (iL, -1)], 0)
    sz = [sum(1 for s in range(24) if cl[s] == c) for c in range(5)]
    sc = [(iB0, 4), (iB, 6)] + [(iW + c, -2 * sz[c]) for c in range(5)]
    le(sc, 1); le([(i, -c) for i, c in sc], -1)
    if fix:
        for c, v in fix.items():            # fix ratios w_c = v * w_id
            le([(iW + c, 1), (iW + 0, -v)], 0); le([(iW + c, -1), (iW + 0, v)], 0)
    cst = [0.0] * n; cst[iL] = 1
    x = linprog_free(cst, A, b)
    return x[iL], x
s3 = [C.s3class(A) for A in G]
cases = [("16 types (id, tau_0..2; unconditional)", [i for i in range(24) if s3[i] != 'c']),
         ("id only (K_near)", [i for i in range(24) if s3[i] == 'id'])]
for name, al in cases:
    L, x = solve(al)
    w = x[:5] / x[0] if x[0] > 1e-12 else x[:5]
    print("%-40s min lambda = %.6f   weights/w_id: %s  b0=%.4f b=%.4f" % (name, L, dict(zip(NAMES, [round(v, 4) for v in w])), x[5], x[6]), flush=True)
L, _ = solve(cases[0][1], fix={1: 1, 2: 1, 3: 1, 4: 0}); print("check: uniform S16 slice ->", round(L, 6), "(5.5)", flush=True)
L, _ = solve(cases[0][1], fix={1: 1, 2: 1, 3: 1, 4: 1}); print("check: uniform S24 slice ->", round(L, 6), "(49/6 = 8.1667)", flush=True)
L, x = solve(cases[0][1], interior_only=True)
print("16 types, interior faces only (no boundary constraints at all): min lambda = %.6f" % L, flush=True)
L, x = solve(cases[1][1], interior_only=True)
print("id only, interior faces only: min lambda = %.6f" % L, flush=True)
