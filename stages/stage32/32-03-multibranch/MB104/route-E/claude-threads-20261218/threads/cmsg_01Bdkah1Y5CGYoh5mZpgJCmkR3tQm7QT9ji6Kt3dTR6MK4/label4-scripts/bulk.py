"""sub-label4: bookkeeping for the bulk formula (argument principle on a bad net U).
S4 = rotations of the octahedron B = {0, inf, +-1, +-i}, as Moebius maps.  Special points: 6 vertices, 12 edge midpoints,
8 face centres (the fixed points of non-identity rotations).
Checks:
 (1) Fix(pi) = Fix(pi^-1); multiset of Fix over the 23 pi != id = 3x each vertex, 1x each edge midpoint, 2x each face centre
     -> per-vertex credit of the 23 non-exact functions = 3m + 4m/2 + 2*4m/3 = 23m/3 (type independent).
 (2) for every pi != id, a vertex over b meets Fix(pi) in at most m points / m edges / m triangles  (n_Fix(pi)(U) <= sum_bad m_v).
 (3) random linear-algebra test of the bulk formula:  for cycles C with types s_C and windings w_C(x) = wind_C(p1 - x)
     (sum_C w_C(x) = n_x(U) - n_inf(U), w_C(inf) = 0), the direct count
        Z_U(p2 - sigma p1) = n2_inf + n_{sigma^-1 inf} + sum_C wind_C(s_C p1 - sigma p1),
        n2_inf = n_inf + sum_C w_C(s_C^-1 inf) + delta/2              (Lemma F)
     equals Phi_sigma = 2 n_inf + sum_C sum_{x in Fix(sigma^-1 s_C)} w_C(x) + delta/2, and the loss identities
        sum_{sigma not in Theta} Phi_sigma = Cred23(U) + 2 n_inf - sum_{t in Theta} Phi^p_t + (24-n) delta/2,
        L' := sum_t Phi^p_t - 2 n_inf = sum_pairs n_Fix(s^-1 t)(U) - (n-1)(n-2) n_inf - R.
"""
import itertools, random, cmath, math
INF = complex('inf')
def mob(M, z):
    a, b, c, d = M
    if z == INF: return INF if abs(c) < 1e-12 else a / c
    den = c * z + d
    return INF if abs(den) < 1e-12 else (a * z + b) / den
def mul(M, N):
    a, b, c, d = M; e, f, g, h = N
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)
def norm(M):
    a, b, c, d = M
    det = cmath.sqrt(a*d - b*c); M = tuple(x / det for x in M)
    k = next(x for x in M if abs(x) > 1e-9)
    ph = k / abs(k)
    return tuple(x / ph for x in M)
def key(M): return tuple((round(x.real, 6) + 0.0, round(x.imag, 6) + 0.0) for x in norm(M))
B = [0j, INF, 1+0j, -1+0j, 1j, -1j]
LABEL = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 2}            # axis pairs {0,inf},{1,-1},{i,-i}
gens = [(1j, 0j, 0j, 1+0j), (1+0j, 1+0j, -1+0j, 1+0j)]
G = {key((1+0j, 0j, 0j, 1+0j)): (1+0j, 0j, 0j, 1+0j)}
frontier = list(G.values())
while frontier:
    nf = []
    for M in frontier:
        for g in gens:
            P = norm(mul(g, M)); k = key(P)
            if k not in G: G[k] = P; nf.append(P)
    frontier = nf
G = list(G.values()); assert len(G) == 24
def inv(M): a, b, c, d = M; return norm((d, -b, -c, a))
def is_id(M): return key(M) == key((1+0j, 0j, 0j, 1+0j))
def tosph(z):
    if z == INF: return (0.0, 0.0, -1.0)
    r2 = abs(z)**2; return (2*z.real/(1+r2), 2*z.imag/(1+r2), (1-r2)/(1+r2))
def dist(p, q): return math.acos(max(-1, min(1, sum(x*y for x, y in zip(p, q)))))
VS = [tosph(b) for b in B]
def fix(M):
    a, b, c, d = M
    if abs(c) < 1e-9:
        return [INF, b / (d - a)] if abs(d - a) > 1e-9 else None
    disc = cmath.sqrt((d - a)**2 + 4*b*c)
    return [((a - d) + disc) / (2*c), ((a - d) - disc) / (2*c)]
def classify(z):
    p = tosph(z); ds = sorted((dist(p, v), i) for i, v in enumerate(VS))
    if ds[0][0] < 1e-6: return ('v', ds[0][1])
    near = [i for dd, i in ds if abs(dd - ds[0][0]) < 1e-6]
    if len(near) == 2: return ('e', tuple(sorted(near)))
    if len(near) == 3: return ('f', tuple(sorted(near)))
    raise ValueError(z)
FIX = {}
for M in G:
    if is_id(M): continue
    fp = fix(M); FIX[key(M)] = tuple(sorted(classify(z) for z in fp))
# (1)
cnt = {}
for M in G:
    if is_id(M): continue
    assert FIX[key(M)] == FIX[key(inv(M))]
    for x in FIX[key(M)]: cnt[x] = cnt.get(x, 0) + 1
by = {}
for x, c in cnt.items(): by.setdefault(x[0], set()).add(c)
print("(1) Fix(pi)=Fix(pi^-1) for all 23; multiplicities by kind:", {k: sorted(v) for k, v in by.items()},
      " #points:", {k: sum(1 for x in cnt if x[0] == k) for k in 'vef'})
print("    per-vertex credit of the 23 non-exact functions: 3m + (1/2)*4m*1 + (1/3)*4m*2 = 23m/3  (check 3+2+8/3 = %.4f = 23/3)" % (3 + 2 + 8/3))
# (2)
worst = 0
for M in G:
    if is_id(M): continue
    F = FIX[key(M)]
    for bi in range(6):
        if F[0][0] == 'v': c = sum(1 for x in F if x[1] == bi)
        else: c = sum(1 for x in F if bi in x[1])      # sheets over b meet each such edge/face once
        worst = max(worst, c)
print("(2) max over pi != id and b in B of (# fixed vertices/edges/faces at b) =", worst, " -> n_Fix(pi)(U) <= sum_bad m_v")
# (3) random test
pts = sorted(cnt) ; PTS = {x: z for M in G if not is_id(M) for x, z in zip([classify(z) for z in fix(M)], fix(M))}
def w_of(wC, z):
    if z == INF or abs(z) > 1e9: return 0
    return wC[classify(z)] if classify(z) in wC else 0
def roots(poly):            # poly coeffs [c2, c1, c0]
    c2, c1, c0 = poly
    if abs(c2) > 1e-9:
        d = cmath.sqrt(c1*c1 - 4*c2*c0); return [(-c1 + d)/(2*c2), (-c1 - d)/(2*c2)]
    if abs(c1) > 1e-9: return [-c0 / c1]
    return []
def wind_model(wC, s, sg):      # wind_C( s(p1) - sg(p1) ) via zeros/poles of the rational function in w
    a1, b1, c1, d1 = s; a2, b2, c2, d2 = sg
    num = [a1*c2 - a2*c1, a1*d2 + b1*c2 - a2*d1 - b2*c1, b1*d2 - b2*d1]
    den_r = [r for r in ([-d1/c1] if abs(c1) > 1e-9 else []) + ([-d2/c2] if abs(c2) > 1e-9 else [])]
    num_r = roots(num)
    for r in list(num_r):         # cancel common roots
        for q in list(den_r):
            if abs(r - q) < 1e-7: num_r.remove(r); den_r.remove(q); break
    return sum(w_of(wC, z) for z in num_r) - sum(w_of(wC, z) for z in den_r)
def preinf(M): return mob(inv(M), INF)
random.seed(1); bad = 0; trials = 0
for trial in range(300):
    n = random.choice([1, 2, 3, 4]); Theta = random.sample(G, n)
    cyc = [random.choice(Theta) for _ in range(n + random.randint(0, 2))]
    for t in Theta:
        if not any(key(t) == key(c) for c in cyc): cyc.append(t)
    W = [{x: random.randint(-5, 5) for x in pts} for _ in cyc]
    ninf = random.randint(50, 90); delta = random.choice([-2, 0, 2])
    nx = lambda z: ninf + sum(w_of(wC, z) for wC in W)
    n2inf = ninf + sum(w_of(wC, preinf(s)) for wC, s in zip(W, cyc)) + delta / 2
    tk = {key(t) for t in Theta}
    def Phi(sg, partial=False):
        return 2*ninf + sum(sum(w_of(wC, PTS[x]) for x in FIX[key(mul(inv(sg), s))]) for wC, s in zip(W, cyc)
                            if key(s) != key(sg)) + (0 if partial else delta / 2)
    tot = 0
    for sg in G:
        if key(sg) in tk: continue
        direct = n2inf + nx(preinf(sg)) + sum(wind_model(wC, s, sg) for wC, s in zip(W, cyc))
        trials += 1
        if abs(direct - Phi(sg)) > 1e-6: bad += 1
        tot += Phi(sg)
    cred23 = sum(c * nx(PTS[x]) for x, c in cnt.items())
    rhs = cred23 + 2*ninf - sum(Phi(t, True) for t in Theta) + (24 - n) * delta / 2
    if abs(tot - rhs) > 1e-6: bad += 1
    Lp = sum(Phi(t, True) for t in Theta) - 2*ninf
    pairs = list(itertools.combinations(Theta, 2))
    R = sum(sum(w_of(wC, PTS[x]) for x in FIX[key(mul(inv(t), s))]) for (s, t) in pairs
            for wC, c in zip(W, cyc) if key(c) not in (key(s), key(t)))
    Lp2 = sum(sum(nx(PTS[x]) for x in FIX[key(mul(inv(t), s))]) for s, t in pairs) - (n-1)*(n-2)*ninf - R
    if abs(Lp - Lp2) > 1e-6: bad += 1
print("(3) bulk formula vs direct count: %d sigma-checks, %d identity checks over 300 random nets; failures: %d" % (trials, 600, bad))
