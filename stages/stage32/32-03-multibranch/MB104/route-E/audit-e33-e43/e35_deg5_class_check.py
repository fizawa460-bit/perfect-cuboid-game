"""Audit 2026-12-05: independent upper-bound check of degree-5 Galois orbit sizes (E35 sec.3), own code and own invariant.
Invariant (differs from E35's K):  I = sum_{y1<y2} u(y1,y2) * sum_{a!=b in F_y1, c!=d in F_y2} lam(a,b;c,d)^3,
F_y = all distinct points over the y-th base point (cone + double points), lam = cross ratio; u = fixed small integers.
I is Mobius invariant and fixed by Gal(Qbar/Q(i)) up to the moduli field, so for each ramification type the covers of that type
form Galois-stable sets.  For each type whose class has m <= MAXCLASS covers: compute I (DPS digits), check that the elementary
symmetric polynomials of the class are Gaussian rationals  => every orbit in the class has size <= m (and the class is Galois stable).
usage: python3 -I e35_deg5_class_check.py all_5.pkl DPS MAXCLASS out.pkl [type_prefix|-] [h5.pkl HLIST]
(h5.pkl from e35_deg5_hclasses.py: classes are then (type, H); HLIST like 2,4,8 keeps only those H.)
Resumable: results are appended to out.pkl after each cover."""
import sys, pickle, itertools, os, collections
import numpy as np, mpmath as mp
ALL, DPS, MAXC, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
mp.mp.dps = DPS
D = pickle.load(open(ALL, 'rb'))['all']
BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
MU = [[mp.mpc(1, 1) / 3, mp.mpc(2, -1) / 5], [mp.mpc(-1, 2) / 7, mp.mpc(3, 1) / 4]]
def mul(a, b):
    out = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return out
def transplant(c, n):
    (al, be), (ga, de) = MU; out = [mp.mpc(0)] * (n + 1)
    for m in range(n + 1):
        poly = [mp.mpc(1)]
        for _ in range(m): poly = mul(poly, [be, al])
        for _ in range(n - m): poly = mul(poly, [de, ga])
        for i in range(n + 1): out[i] += mp.mpc(complex(c[m])) * poly[i]
    return out
def tpt(z):
    (al, be), (ga, de) = MU; z = mp.mpc(complex(z)); return (de * z - be) / (-ga * z + al)
def pv(c, z): return mp.polyval(c[::-1], z)
def dpv(c, z): return mp.polyval([i * c[i] for i in range(len(c) - 1, 0, -1)], z)
def d2pv(c, z): return mp.polyval([i * (i - 1) * c[i] for i in range(len(c) - 1, 1, -1)], z)
def bq(y, P, Q):   # polynomial P*bd - bn*Q
    bn, bd = BP[y]; return [bd * P[i] - bn * Q[i] for i in range(len(P))]
def refine(P, Q, dbl):
    n = len(P) - 1; N1 = n + 1; kfix = max(range(N1), key=lambda i: abs(Q[i])); qf = Q[kfix]
    X = list(P) + list(Q) + [v for _, v in dbl]
    for it in range(60):
        Pc, Qc, V = X[:N1], X[N1:2 * N1], X[2 * N1:]
        f = []; J = mp.zeros(2 * len(V) + 1, len(X))
        for t, ((y, _), v) in enumerate(zip(dbl, V)):
            bn, bd = BP[y]
            G = bq(y, Pc, Qc)
            f += [pv(G, v), dpv(G, v)]
            for m in range(N1):
                J[2 * t, m] = bd * v ** m; J[2 * t, N1 + m] = -bn * v ** m
                J[2 * t + 1, m] = bd * (m * v ** (m - 1) if m else 0); J[2 * t + 1, N1 + m] = -bn * (m * v ** (m - 1) if m else 0)
            J[2 * t, 2 * N1 + t] = dpv(G, v); J[2 * t + 1, 2 * N1 + t] = d2pv(G, v)
        f.append(Q[kfix] * 0 + X[N1 + kfix] - qf); J[2 * len(V), N1 + kfix] = 1
        fv = mp.matrix(f); r = mp.norm(fv)
        if r < mp.mpf(10) ** (-(DPS - 20)): return X[:N1], X[N1:2 * N1], X[2 * N1:], r
        JT = J.H; step = JT * mp.lu_solve(J * JT, fv); X = [X[i] - step[i] for i in range(len(X))]
    return None
def points(P, Q, dbl):
    F = {}
    for y in range(6):
        G = bq(y, P, Q); pts = [v for (yy, _), v in zip(dbl, Vs) if yy == y] if False else None
    return F
u = {}; k = 0
for y1, y2 in itertools.combinations(range(6), 2): k += 1; u[(y1, y2)] = (5 * k + 2) % 9 + 1
def invariant(entry):
    p, q, an, _ = entry; n = len(p) - 1
    P0, Q0 = transplant(p, n), transplant(q, n)
    dbl = [(y, tpt(z)) for y in range(6) for z in an[y][1]]
    out = refine(P0, Q0, dbl)
    if out is None: return None
    P, Q, V, r = out
    F = {y: [] for y in range(6)}
    for (y, _), v in zip(dbl, V): F[y].append(v)
    for y in range(6):
        G = bq(y, P, Q)
        while abs(G[-1]) < mp.mpf(10) ** (-DPS // 3) and len(G) > 1: G = G[:-1]
        # deflate the double roots
        g = [mp.mpc(1)] if False else None
        poly = G[::-1]
        for v in F[y] if False else [v for (yy, _), v in zip(dbl, V) if yy == y]:
            for _ in range(2):
                # synthetic division by (z - v)
                nb = [poly[0]]
                for c in poly[1:-1]: nb.append(c + nb[-1] * v)
                poly = nb
        roots = mp.polyroots(poly, maxsteps=500, extraprec=4 * DPS) if len(poly) > 1 else []
        F[y] += list(roots)
        deg_inf = n - (len(G) - 1)   # base point value reached at z=inf
        if deg_inf > 0: raise ValueError('point at infinity')
    def lam(a, b, c, d): return (a - c) * (b - d) / ((a - d) * (b - c))
    I = mp.mpc(0)
    for (y1, y2), w in u.items():
        s = mp.mpc(0)
        for a, b in itertools.permutations(F[y1], 2):
            for c, d in itertools.permutations(F[y2], 2): s += lam(a, b, c, d) ** 3
        I += w * s
    return I, float(r)
profile = lambda e: tuple(len(e[2][y][1]) for y in range(6))
cls = collections.defaultdict(list)
HF = pickle.load(open(sys.argv[6], 'rb')) if len(sys.argv) > 6 else None
HKEEP = set(int(x) for x in sys.argv[7].split(',')) if len(sys.argv) > 7 else None
for i, e in enumerate(D):
    key = profile(e) if HF is None else (profile(e), HF[i][1])
    if HKEEP is None or HF is None or HF[i][1] in HKEEP: cls[key].append(i)
done = pickle.load(open(OUT, 'rb')) if os.path.exists(OUT) else {}
sel = [t for t in sorted(cls, key=str) if len(cls[t]) <= MAXC and (len(sys.argv) < 6 or sys.argv[5] == '-' or ''.join(map(str, t[0] if HF else t)).startswith(sys.argv[5]))]
print('types', len(cls), 'selected', len(sel), 'covers', sum(len(cls[t]) for t in sel), flush=True)
for t in sel:
    for i in cls[t]:
        if i in done: continue
        try: res = invariant(D[i])
        except Exception as ex: res = None; print('fail', i, repr(ex), flush=True)
        done[i] = (str(t), None if res is None else (mp.nstr(res[0].real, DPS - 30), mp.nstr(res[0].imag, DPS - 30), res[1]))
        pickle.dump(done, open(OUT, 'wb'))
    L = [mp.mpc(mp.mpf(done[i][1][0]), mp.mpf(done[i][1][1])) for i in cls[t] if done[i][1] is not None]
    sep = min((abs(a - b) for k2, a in enumerate(L) for b in L[k2 + 1:]), default=1)
    if len(L) != len(cls[t]): print(t, 'class', len(cls[t]), 'FAILED covers', len(cls[t]) - len(L), flush=True); continue
    c = [mp.mpc(1)]
    for v in L: c = [a - v * b for a, b in zip(c + [0], [0] + c)]
    def GR(x):
        for part in (x.real, x.imag):
            if abs(part) < mp.mpf(10) ** (-DPS // 2): continue
            rel = mp.pslq([part, 1], maxcoeff=10 ** (DPS // 3), maxsteps=10 ** 5)
            if not rel or rel[0] == 0 or abs(part + mp.mpf(rel[1]) / rel[0]) > mp.mpf(10) ** (-DPS // 2): return False
        return True
    ok = all(GR(a) for a in c[1:])
    print(t, 'class', len(cls[t]), 'sep %.2e' % float(sep), 'e_m in Q(i):', ok, flush=True)
