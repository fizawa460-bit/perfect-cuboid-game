import sys, os, itertools, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sym import *
from fractions import Fraction
I2 = norm((1,0,0,1))
def nk(M): return norm(M)
def stabT(t): return [M for M in GROUP if tuple(t[j] for j in perm_on_B(M)) == t]
def conjT(t): return (t[0],t[1],t[2],t[3],t[5],t[4])
def divisors(m): return [d for d in range(1, m+1) if m % d == 0]
def profile(n, t):
    t = tuple(t); data = type_data(n, t)
    Nn = H(n, [ktype(n, k) for k in t])
    S = stabT(t); Skeys = {nk(M): M for M in S}
    inv = [M for M in S if order(M) == 2]
    fixC = {}
    for M in inv:
        f, _ = fix_count(n, data, M); fixC[nk(M)] = f
    V4 = {}
    for M1, M2 in itertools.combinations(inv, 2):
        if commute(M1, M2) and nk(mul(M1, M2)) != I2:
            K = frozenset([I2, nk(M1), nk(M2), nk(mul(M1, M2))])
            if K in V4: continue
            a = fix_V4(n, data, M1, M2); b = fix_V4(n, data, M2, M1)
            assert a == b, (t, a, b)
            V4[K] = a
    E = {}
    for K, v in V4.items(): E[K] = v
    for M in inv:
        k = nk(M); E[frozenset([I2, k])] = fixC[k] - sum(v for K, v in V4.items() if k in K)
    E[frozenset([I2])] = Nn - sum(E.values())
    for K, v in E.items(): assert v >= 0 and v.denominator == 1, (t, K, v)
    ext = 2 if any(tuple(conjT(t)[j] for j in perm_on_B(M)) == t for M in GROUP) else 1
    strata = []
    for K, v in E.items():
        if v == 0: continue
        Ms = [Skeys[k] for k in K]
        def inK(P): return nk(P) in K
        normz = 0
        for g in S:
            # g K g^-1 = K : check images
            gi = [h for h in S if nk(mul(g, h)) == I2][0]
            if all(inK(mul(mul(g, Skeys[k]), gi)) for k in K): normz += 1
        W = normz // len(K)
        strata.append((int(v), len(K), W * ext))
    return {'t': t, 'N': int(Nn), 'stab': len(S), 'strata': sorted(strata), 'fixC': sorted(int(x) for x in fixC.values())}
def options(p):
    per = []
    for v, k, w in p['strata']:
        per.append([tuple([v // r] * r) for r in divisors(w) if v % r == 0])
    res = set()
    for combo in itertools.product(*per):
        res.add(tuple(sorted(x for c in combo for x in c)))
    return res
def strong(p): return tuple(sorted(v for v, k, w in p['strata']))
if __name__ == '__main__':
    n = int(sys.argv[1]); J = json.load(open(f'pairs{n}.json'))
    allreps = sorted({tuple(x) for r in J['pairs'] for pr in J['pairs'][r] for x in pr})
    P = {}
    for i, t in enumerate(allreps):
        P[t] = profile(n, t)
    json.dump({str(k): v for k, v in P.items()}, open(f'profiles{n}.json', 'w'))
    summary = {}
    for r, L in J['pairs'].items():
        st = rb = 0; resid = []
        for A, Bt in L:
            a, b = P[tuple(A)], P[tuple(Bt)]
            s = strong(a) != strong(b)
            w = not (options(a) & options(b))
            st += s; rb += w
            if not s: resid.append((A, Bt))
        summary[r] = {'pairs': len(L), 'strong': st, 'weak': rb, 'residual_strong': len(resid)}
        print(r, summary[r])
    json.dump(summary, open(f'summary{n}.json', 'w'))
