# Octahedral symmetry of B={0,inf,1,-1,i,-i}; fixed legs of involutions and V4 via quotient Hurwitz counts.
import sys, itertools, cmath
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from hurw import H
from fractions import Fraction
INF = 'inf'
def mob(M, z):
    a, b, c, d = M
    if z == INF: return INF if abs(c) < 1e-12 else a / c
    den = c*z + d
    if abs(den) < 1e-12: return INF
    return (a*z + b) / den
def mul(M, N):
    a,b,c,d = M; e,f,g,h = N
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def norm(M):
    # scale so that first nonzero entry is 1
    for x in M:
        if abs(x) > 1e-9: return tuple(round((y/x).real, 9) + 1j*round((y/x).imag, 9) for y in M)
def key(z):
    return 'inf' if z == INF else (round(z.real, 6) + 0.0, round(z.imag, 6) + 0.0)
B = [0j, INF, 1+0j, -1+0j, 1j, -1j]
g1 = (1j, 0, 0, 1); g2 = (1, 1, -1, 1)
G = {norm((1,0,0,1)): (1,0,0,1)}; fr = [(1,0,0,1)]
while fr:
    nf = []
    for M in fr:
        for g in (g1, g2):
            P = mul(g, M); k = norm(P)
            if k not in G: G[k] = P; nf.append(P)
    fr = nf
GROUP = list(G.values()); assert len(GROUP) == 24
def order(M):
    P = M
    for k in range(1, 9):
        if norm(P) == norm((1,0,0,1)): return k
        P = mul(P, M)
def fixedpts(M):
    a, b, c, d = M
    if abs(c) < 1e-12:  # az+b = z d  -> fixed: inf and b/(d-a)
        pts = [INF]
        if abs(d - a) > 1e-12: pts.append(b / (d - a))
        return pts
    # c z^2 + (d-a) z - b = 0
    disc = cmath.sqrt((d-a)**2 + 4*b*c)
    return [((a-d) + disc) / (2*c), ((a-d) - disc) / (2*c)]
INVOL = [M for M in GROUP if order(M) == 2]; assert len(INVOL) == 9
# universe of points: B and all involution fixed points
PTS = {}
for z in B: PTS[key(z)] = z
for M in INVOL:
    for z in fixedpts(M): PTS.setdefault(key(z), z)
def act(M, k): return key(mob(M, PTS[k]))
BK = [key(z) for z in B]
def perm_on_B(M): return tuple(BK.index(act(M, k)) for k in BK)
def commute(M, N): return norm(mul(M, N)) == norm(mul(N, M))
def quotient_choices(n, data, inv_act, fixed):
    """data: dict point->partition (marked points), on a sphere; inv_act: point->point for the involution;
    fixed: the two fixed points of the involution. Return list of quotient data (dict orbit->partition),
    orbit labels = frozenset of points."""
    # non-fixed marked points must pair with equal partitions
    base = {}
    for p, lam in data.items():
        if p in fixed: continue
        q = inv_act[p]
        if q not in data or tuple(sorted(data[q])) != tuple(sorted(lam)): return []
        base[frozenset((p, q))] = tuple(sorted(lam, reverse=True))
    opts = []
    lams = [tuple(sorted(data.get(f, (1,)*n), reverse=True)) for f in fixed]
    for t in ((1,1), (2,0), (0,2)):
        per = []
        for lam, tt in zip(lams, t):
            c = {}
            for x in lam: c[x] = c.get(x, 0) + 1
            odd = sorted({x for x in lam if x % 2})
            choices = []
            for pick in itertools.combinations_with_replacement(odd, tt):
                cc = dict(c); ok = True
                for x in pick:
                    cc[x] = cc.get(x, 0) - 1
                    if cc[x] < 0: ok = False
                if not ok or any(v % 2 for v in cc.values()): continue
                q = list(pick) + [2*x for x, v in cc.items() for _ in range(v // 2)]
                choices.append(tuple(sorted(q, reverse=True)))
            per.append(sorted(set(choices)))
        for a in per[0]:
            for b in per[1]:
                d = dict(base); d[frozenset((fixed[0],))] = a; d[frozenset((fixed[1],))] = b
                opts.append(d)
    return opts
def fix_count(n, data, M):
    inv = {p: act(M, p) for p in PTS}
    fixed = [key(z) for z in fixedpts(M)]
    return sum(H(n, list(q.values())) for q in quotient_choices(n, data, inv, fixed)), quotient_choices(n, data, inv, fixed)
def fix_V4(n, data, M1, M2):
    """legs fixed by <M1,M2> (commuting involutions): quotient by M1, then by induced M2."""
    inv1 = {p: act(M1, p) for p in PTS}
    fixed1 = [key(z) for z in fixedpts(M1)]
    M3 = mul(M1, M2)
    tot = Fraction(0)
    for q1 in quotient_choices(n, data, inv1, fixed1):
        # points of P^1/M1: orbits of PTS under M1
        orb = lambda p: frozenset((p, inv1[p]))
        data2 = {o: lam for o, lam in q1.items()}
        allorbs = {orb(p) for p in PTS}
        inv2 = {o: orb(act(M2, next(iter(o)))) for o in allorbs}
        fx2 = [orb(key(fixedpts(M2)[0])), orb(key(fixedpts(M3)[0]))]
        for o in fx2: assert inv2[o] == o
        for q2 in quotient_choices(n, data2, inv2, fx2):
            tot += H(n, list(q2.values()))
    return tot
def ktype(n, k): return (2,)*k + (1,)*(n - 2*k)
def type_data(n, t): return {BK[j]: ktype(n, t[j]) for j in range(6)}
def stab(t):
    return [M for M in GROUP if tuple(t[perm_on_B(M)[j]] for j in range(6)) == t or tuple(t[j] for j in perm_on_B(M)) == t]
