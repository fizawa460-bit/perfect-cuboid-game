# Exact check of  sum_t mu_t * #{z in Z^2 : g_r(q) - c_r . z >= 0 for all rows r}  >= 0
# over integer q in a polyhedron, by branch and bound on signs of affine forms in q.
# At a leaf every count is an exact quadratic polynomial in q; the sum F is certified >= 0
# on the leaf polyhedron by a degree-2 Handelman identity
#   F = nu + sum mu_i s_i + sum lam_ij s_i s_j ,  nu,mu,lam >= 0   (s_i >= 0 the leaf constraints)
# found by an exact rational LP.  Everything is exact (Fractions).
import sys, pickle, itertools, json, os, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from lp import lp_min

# ---------- affine forms over q (n vars): tuple of n+1 Fractions (coeffs..., const) ----------
_FrT = Fr
def _z(x):
    # integral Fractions become plain ints (much faster arithmetic); value and hash are unchanged
    return x.numerator if (type(x) is _FrT and x.denominator == 1) else x
def fadd(a, b, m=1): return tuple(_z(x + m * y) for x, y in zip(a, b))
def fscal(a, m): return tuple(_z(m * x) for x in a)
def fconst(a): return all(x == 0 for x in a[:-1])
def fint(a): return all(x.denominator == 1 for x in a)

# ---------- quadratic polynomials: dict {(i,j): coef} with i<=j, -1 meaning constant ----------
def pform(a):  # affine form -> poly
    n = len(a) - 1; P = {}
    for i in range(n):
        if a[i]: P[(-1, i)] = P.get((-1, i), 0) + a[i]
    if a[n]: P[(-1, -1)] = P.get((-1, -1), 0) + a[n]
    return P
def padd(P, Q, m=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = _z(R.get(k, 0) + m * v)
        if R[k] == 0: del R[k]
    return R
def pmul_aff(a, b):  # product of two affine forms -> poly
    n = len(a) - 1; P = {}
    for i in range(n + 1):
        if a[i] == 0: continue
        for j in range(n + 1):
            if b[j] == 0: continue
            ii = i if i < n else -1; jj = j if j < n else -1
            key = (min(ii, jj), max(ii, jj))
            P[key] = P.get(key, 0) + a[i] * b[j]
    return {k: _z(v) for k, v in P.items() if v != 0}

def std_max(cols, rhs, obj):
    """exact simplex: maximize obj.y  s.t.  sum_k y_k cols[k] = rhs, y >= 0.
    returns ('inf',None) | ('unb',None) | ('opt', value)"""
    m = len(rhs); N = len(cols)
    T = []
    for i in range(m):
        sg = 1 if rhs[i] >= 0 else -1
        T.append([Fr(sg * cols[k][i]) for k in range(N)] + [Fr(0)] * m + [Fr(sg * rhs[i])])
        T[i][N + i] = Fr(1)
    basis = [N + i for i in range(m)]
    def run(cost, allowed):   # minimize cost (len N+m)
        while True:
            pc = None
            for j in allowed:
                if j in basis: continue
                rc = cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(m))
                if rc < 0: pc = j; break
            if pc is None: return 'opt'
            pr = None; ratio = None
            for i in range(m):
                if T[i][pc] > 0:
                    q = T[i][-1] / T[i][pc]
                    if ratio is None or q < ratio or (q == ratio and basis[i] < basis[pr]): ratio = q; pr = i
            if pr is None: return 'unb'
            pv = T[pr][pc]; T[pr] = [x / pv for x in T[pr]]
            for i in range(m):
                if i != pr and T[i][pc] != 0:
                    f = T[i][pc]; T[i] = [x - f * y for x, y in zip(T[i], T[pr])]
            basis[pr] = pc
    c1 = [Fr(0)] * N + [Fr(1)] * m
    run(c1, list(range(N + m)))
    if sum(T[i][-1] for i in range(m) if basis[i] >= N) > 0: return ('inf', None)
    # drive artificials out of basis where possible
    for i in range(m):
        if basis[i] >= N:
            for j in range(N):
                if T[i][j] != 0 and j not in basis:
                    pv = T[i][j]; T[i] = [x / pv for x in T[i]]
                    for k in range(m):
                        if k != i and T[k][j] != 0:
                            f = T[k][j]; T[k] = [x - f * y for x, y in zip(T[k], T[i])]
                    basis[i] = j; break
    c2 = [-x for x in obj] + [Fr(0)] * m
    st = run(c2, list(range(N)))
    if st == 'unb': return ('unb', None)
    return ('opt', sum(obj[basis[i]] * T[i][-1] for i in range(m) if basis[i] < N))

def fast_std_max(cols, rhs, obj):
    try:
        import numpy as _np
        from fastlp import _simplex_std, verify_basis
        A = _np.array([[float(c[i]) for c in cols] for i in range(len(rhs))])
        st, basis = _simplex_std(A, _np.array([float(x) for x in rhs]), _np.array([float(x) for x in obj]))
        if st == 'opt':
            v = verify_basis(cols, rhs, obj, basis)
            if v is not None: return ('opt', v)
    except Exception:
        pass
    return std_max(cols, rhs, obj)

def fast_feasible_point(cons, n):
    """float LP for a point deep inside {q: g.q + g0 >= 0}, rationalized and checked exactly; returns True if verified, None if unknown"""
    try:
        import numpy as _np
        from fastlp import _simplex_std
        m = len(cons)
        G = _np.array([[float(g[i]) for i in range(n)] for g in cons]); g0 = _np.array([float(g[n]) for g in cons])
        # variables y = (q+ [n], q- [n], t, s [m], u) : G(q+ - q-) - t - s = -g0 ; t + u = 1 ; all >= 0 ; max t
        N = 2 * n + 1 + m + 1
        A = _np.zeros((m + 1, N)); b = _np.zeros(m + 1)
        A[:m, :n] = G; A[:m, n:2 * n] = -G; A[:m, 2 * n] = -1; A[:m, 2 * n + 1:2 * n + 1 + m] = -_np.eye(m); b[:m] = -g0
        A[m, 2 * n] = 1; A[m, -1] = 1; b[m] = 1
        c = _np.zeros(N); c[2 * n] = 1
        st, basis = _simplex_std(A, b, c)
        if st != 'opt': return None
        B = A[:, basis]
        xb = _np.linalg.solve(B, b)
        y = _np.zeros(N); y[basis] = xb
        q = y[:n] - y[n:2 * n]
        for den in (1, 2, 6, 1000, 10 ** 6):
            qq = [Fr(round(v * den)) / den for v in q]
            if all(sum(Fr(g[i]) * qq[i] for i in range(n)) + Fr(g[n]) >= 0 for g in cons): return True
    except Exception:
        return None
    return None

class Node:
    def __init__(s, cons, n, known=None):
        s.cons = list(cons)   # list of affine forms f with f(q) >= 0
        s.n = n
        s.cache = {}
        s.known = dict(known) if known else {}
    def lpmin(s, f):
        # min of f over the node (assumed nonempty) = max { f0 - h.y : G^T y = a, y>=0 }  (LP duality)
        key = f
        if key in s.cache: return s.cache[key]
        cols = [list(g[:-1]) for g in s.cons]
        st = fast_std_max(cols, list(f[:-1]), [-g[-1] for g in s.cons])
        if st[0] == 'inf': r = None        # f unbounded below on the (nonempty) node
        elif st[0] == 'unb': r = 'inf'     # dual unbounded: node empty
        else: r = st[1] + f[-1]
        s.cache[key] = r
        return r
    def feasible(s):
        if fast_feasible_point(s.cons, s.n): return True
        A = [[-x for x in g[:-1]] for g in s.cons]; b = [g[-1] for g in s.cons]
        return lp_min([Fr(0)] * s.n, A, b)[0] != 'inf'
    def sign(s, f):
        """'ge' if f>=0 on the node's integer points, 'lt' if f<0 there, None if undetermined"""
        if fconst(f): return 'ge' if f[-1] >= 0 else 'lt'
        if f in s.known: return s.known[f]
        if not fint(f):
            import math
            D = 1
            for x in f: D = D * x.denominator // math.gcd(D, x.denominator)
            g = fscal(f, D)
            r = s.sign(g)
            if r is not None: s.known[f] = r
            return r
        r = s._sign(f)
        if r is not None: s.known[f] = r
        return r
    def _sign(s, f):
        integral = fint(f)
        mn = s.lpmin(f)
        if mn == 'inf': return 'ge'
        if mn is not None and (mn >= 0 or (integral and mn > -1)): return 'ge'
        mx = s.lpmin(fscal(f, -1))
        if mx is not None and mx != 'inf' and -mx < 0: return 'lt'
        return None

class NeedBranch(Exception):
    def __init__(s, f): s.f = f

def ge(node, f):
    """decide f >= 0 on node (exactly); raise NeedBranch if undetermined"""
    r = node.sign(f)
    if r is None:
        if not fint(f):
            import math
            D = 1
            for x in f: D = D * x.denominator // math.gcd(D, x.denominator)
            f = fscal(f, D)
        raise NeedBranch(f)
    return r == 'ge'

def argbest(node, forms, larger):
    """index of the max (larger=True) / min form on the node; raise NeedBranch if not determined"""
    best = 0
    for i in range(1, len(forms)):
        d = fadd(forms[i], forms[best], -1)
        if not larger: d = fscal(d, -1)
        # need to know whether forms[i] beats best everywhere or nowhere
        if ge(node, d):   # forms[i] >= best  (ties fine)
            best = i
    # verify best dominates all (ge proven pairwise along the chain is transitive only if each comparison decided)
    return best

class NeedResidue(Exception):
    def __init__(s, X, d): s.X = X; s.d = d

def floor_div(node, X, d, n):
    """floor(X/d) as an affine form exact on the node's lattice points (X integral form, d>=1)"""
    if d == 1: return X
    if all(x % d == 0 for x in X[:-1]): r = X[-1] % d
    else:
        key = ('mod', X, d)
        if key not in node.known: raise NeedResidue(X, d)
        r = node.known[key]
    return fscal(fadd(X, ONEf(n), -r), Fr(1, d))

def count_poly(node, rows, n):
    """rows: list of (g, (c0,c1)) integral, meaning g - c.z >= 0, with |c_w|<=1 for the inner variable.
    returns the exact polynomial of #{z in Z^2} valid on the node (raise NeedBranch/NeedResidue otherwise)."""
    for g, c in rows:
        if c == (0, 0):
            if not ge(node, g): return {}
    ow = rows_good(rows)
    if ow is None: raise ValueError('rows not normalized')
    o, w = ow
    one = ONEf(n)
    LO, UP, ZL, ZU = [], [], [], []
    for g, c in rows:
        co, cw = int(c[o]), int(c[w])
        if cw == 1: UP.append((g, -co))
        elif cw == -1: LO.append((fscal(g, -1), co))
        elif cw == 0 and co != 0:
            if co > 0: ZU.append(floor_div(node, g, co, n))                       # z <= floor(g/co)
            else: ZL.append(fscal(floor_div(node, g, -co, n), -1))               # z >= -g/(-co) -> -floor(g/(-co))
        elif cw != 0: raise ValueError('inner coef %s' % (c,))
    if not LO or not UP: raise ValueError('unbounded polygon (inner)')
    for fu, su in UP:
        for fl, sl in LO:
            d = su - sl     # U-L = (fu-fl) + d z >= 0
            X = fadd(fu, fl, -1)
            if d < 0: ZU.append(floor_div(node, X, -d, n))                       # z <= floor(X/(-d))
            elif d > 0: ZL.append(fscal(floor_div(node, X, d, n), -1))           # z >= ceil(-X/d) = -floor(X/d)
    if not ZL or not ZU: raise ValueError('unbounded polygon')
    A = ZL[argbest(node, ZL, True)]
    B = ZU[argbest(node, ZU, False)]
    total = {}
    a = A
    for _guard in range(60):
        if not ge(node, fadd(B, a, -1)): break
        Uat = [fadd(f, fscal(a, sl)) for f, sl in UP]
        Lat = [fadd(f, fscal(a, sl)) for f, sl in LO]
        ju = argbest(node, Uat, False)
        il = argbest(node, Lat, True)
        fu, su = UP[ju]; fl, sl_ = LO[il]
        F0 = fadd(fadd(fu, fl, -1), one); s = su - sl_
        cands = [B]
        for f2, s2 in UP:
            if s2 < su: cands.append(floor_div(node, fadd(f2, fu, -1), su - s2, n))
        for f2, s2 in LO:
            if s2 > sl_: cands.append(floor_div(node, fadd(fl, f2, -1), s2 - sl_, n))
        fa = fadd(F0, fscal(a, s))
        if not ge(node, fa):
            if s <= 0: break
            newa = fscal(floor_div(node, F0, s, n), -1)        # first z with F0 + s z >= 0 : ceil(-F0/s)
            a = newa
            continue
        if s < 0: cands.append(floor_div(node, F0, -s, n))      # last z with F0 + s z >= 0
        e = cands[argbest(node, cands, False)]
        cnt = fadd(fadd(e, a, -1), one)
        mid = fadd(F0, fscal(fadd(a, e), Fr(s, 2)))
        total = padd(total, pmul_aff(cnt, mid))
        if e is B: break
        a = fadd(e, one)
    else:
        raise ValueError('sweep guard')
    return total

def evalpoly(P, q):
    v = Fr(0)
    for (i, j), c in P.items():
        if i == -1 and j == -1: v += c
        elif i == -1: v += c * q[j]
        else: v += c * q[i] * q[j]
    return v

def feas_std(cols, rhs):
    """exact phase-1 simplex: is there x>=0 with sum_k x_k cols[k] = rhs ?  cols: list of lists (len m)"""
    m = len(rhs); N = len(cols)
    T = []
    for i in range(m):
        sg = 1 if rhs[i] >= 0 else -1
        T.append([Fr(sg * cols[k][i]) for k in range(N)] + [Fr(0)] * m + [Fr(sg * rhs[i])])
        T[i][N + i] = Fr(1)
    basis = [N + i for i in range(m)]
    W = N + m
    # objective: minimize sum of artificials -> reduced costs r_j = -sum_i T[i][j] for j<N
    while True:
        best = None; bestv = Fr(0)
        for j in range(N):
            if j in basis: continue
            rc = -sum(T[i][j] for i in range(m) if basis[i] >= N)
            if rc < bestv: bestv = rc; best = j; break
        if best is None: break
        pc = best; pr = None; ratio = None
        for i in range(m):
            if T[i][pc] > 0:
                q = T[i][-1] / T[i][pc]
                if ratio is None or q < ratio or (q == ratio and basis[i] < basis[pr]): ratio = q; pr = i
        if pr is None: break
        pv = T[pr][pc]; T[pr] = [x / pv for x in T[pr]]
        for i in range(m):
            if i != pr and T[i][pc] != 0:
                f = T[i][pc]; T[i] = [x - f * y for x, y in zip(T[i], T[pr])]
        basis[pr] = pc
    val = sum(T[i][-1] for i in range(m) if basis[i] >= N)
    sol = {basis[i]: T[i][-1] for i in range(m) if basis[i] < N}
    return val == 0, sol

def handelman(P, cons, n):
    """find nu, mu_i, lam_ij >= 0 with P = nu + sum mu_i s_i + sum lam_ij s_i s_j ; exact."""
    keys = [(-1, -1)] + [(-1, i) for i in range(n)] + [(i, j) for i in range(n) for j in range(i, n)]
    cols = [{(-1, -1): Fr(1)}]
    for c in cons: cols.append(pform(c))
    for i in range(len(cons)):
        for j in range(i, len(cons)):
            cols.append(pmul_aff(cons[i], cons[j]))
    C = [[col.get(k, Fr(0)) for k in keys] for col in cols]
    rhs = [P.get(k, Fr(0)) for k in keys]
    sol = None
    try:
        import numpy as _np
        from fastlp import _simplex_std, feas_basis
        A = _np.array([[float(C[j][i]) for j in range(len(C))] for i in range(len(keys))])
        bb = _np.array([float(x) for x in rhs])
        sc = max(1.0, float(_np.abs(bb).max()))
        st, basis = _simplex_std(A, bb / sc, _np.zeros(len(C)))
        if st == 'opt': sol = feas_basis(C, rhs, basis)
    except Exception:
        sol = None
    if sol is not None: ok = True
    else: ok, sol = feas_std(C, rhs)
    if ok:   # verify identity exactly
        R = {}
        for k, x in sol.items(): R = padd(R, cols[k], x)
        assert all(R.get(k, 0) == P.get(k, 0) for k in set(R) | set(P)), 'certificate mismatch'
        assert all(x >= 0 for x in sol.values())
    return ok

def terms_from_prep(out, NV=5, drop=(1,)):
    """convert pre2 output to (mu, rows) over q = params minus dropped indices"""
    keep = [i for i in range(NV) if i not in drop]
    T = []
    for (eqs, ys), mu in out:
        rows = []
        for g in eqs:      # equality g = 0 as two parameter-only rows
            gq = tuple(g[i] for i in keep) + (g[NV],)
            rows.append((gq, (Fr(0), Fr(0)))); rows.append((fscal(gq, -1), (Fr(0), Fr(0))))
        for g, c in ys:
            gq = tuple(g[i] for i in keep) + (g[NV],)
            c = (Fr(c[0]), Fr(c[1]))
            # scale to integer primitive coefficients in z
            den = 1
            for x in c: den = den * x.denominator // __import__('math').gcd(den, x.denominator)
            if den != 1: c = (c[0] * den, c[1] * den); gq = fscal(gq, den)
            rows.append((gq, c))
        T.append((mu, rows))
    return T

def reg_to_cons(reg, NV=5, drop=(1,)):
    keep = [i for i in range(NV) if i not in drop]
    cons = []
    for a, b in reg:       # a.p <= b  ->  b - a.p >= 0
        if all(a[i] == 0 for i in keep):
            continue
        cons.append(tuple(-a[i] for i in keep) + (Fr(b),))
    return cons

def solve(T, cons, n, log=None, maxnodes=100000, state=None):
    stack = [(cons, {})] if state is None else state
    nodes = 0; leaves = 0; fails = []
    while stack:
        ent = stack.pop(); nodes += 1
        c, kn = ent[0], ent[1]
        i0, F = (ent[2], ent[3]) if len(ent) > 2 else (0, {})
        node = Node(c, n, kn)
        if not node.feasible(): continue
        i = i0
        try:
            # terms before i0 were counted in an ancestor node; those counts stay valid in this sub-node
            for i in range(i0, len(T)):
                mu, nf, rows = T[i]
                F = padd(F, count_any(node, nf, rows, n, mu), mu)
        except NeedBranch as nb:
            f = nb.f
            k1 = dict(node.known); k1[f] = 'ge'
            k2 = dict(node.known); k2[f] = 'lt'
            if fint(f):
                stack.append((c + [f], k1, i, F)); stack.append((c + [fadd(fscal(f, -1), tuple([Fr(0)] * n + [Fr(-1)]))], k2, i, F))
            else:
                stack.append((c + [f], k1, i, F)); stack.append((c + [fscal(f, -1)], dict(node.known), i, F))
            continue
        except NeedResidue as nr:
            for r in range(nr.d):
                k1 = dict(node.known); k1[('mod', nr.X, nr.d)] = r
                stack.append((c, k1, i, F))
            continue
        leaves += 1
        ok = handelman(F, c, n)
        if not ok: fails.append((c, F))
        if log: print('leaf', leaves, 'nodes', nodes, 'ok', ok, 'stack', len(stack), flush=True, file=log)
        if nodes > maxnodes: break
    return nodes, leaves, fails, stack

# ---------------- generic terms (nf = 0,1,2) ----------------
ONEf = lambda n: tuple([Fr(0)] * n + [Fr(1)])
import itertools as _it
_UNIMOD = [((a, b), (c, d)) for a, b, c, d in _it.product(range(-2, 3), repeat=4) if a * d - b * c in (1, -1)]
_UNIMOD.sort(key=lambda M: sum(abs(x) for r in M for x in r))
def rows_good(rows):
    """count_poly can handle these rows exactly: some orientation with all inner coefficients in {-1,0,1}"""
    best = None
    for o, w in ((0, 1), (1, 0)):
        if any(abs(c[w]) > 1 for g, c in rows): continue
        if any(c[o] != int(c[o]) or c[w] != int(c[w]) for g, c in rows): continue
        sl = [(-c[o] if c[w] == 1 else c[o]) for g, c in rows if c[w] != 0]
        spread = (max(sl) - min(sl)) if sl else 0
        oc = max([abs(c[o]) for g, c in rows if c[w] == 0] + [1])
        cost = spread + oc
        if best is None or cost < best[0]: best = (cost, (o, w))
    return best[1] if best else None
def normalize_rows(rows):
    """find unimodular M (z = M z') making the rows good; returns transformed rows or None"""
    if rows_good(rows): return rows
    for M in _UNIMOD:
        new = [(g, (c[0] * M[0][0] + c[1] * M[1][0], c[0] * M[0][1] + c[1] * M[1][1])) for g, c in rows]
        if rows_good(new): return new
    return None

def soft_ge(node, f):
    r = node.sign(f)
    return r == 'ge'

def shape_ok(rows):
    for o, w in ((0, 1), (1, 0)):
        if all(abs(c[w]) <= 1 for g, c in rows) and all(abs(c[o]) <= 1 or c[w] != 0 for g, c in rows): return True
    return False

def count_any(node, nf, rows, n, mu=-1):
    """exact count, or a valid bound in the direction that keeps sum mu*count >= ... sound:
       for mu>0 a lower bound, for mu<0 an upper bound (only where exactness is impossible)."""
    if nf == 2:
        if rows_good(rows) is None:
            nr = normalize_rows(rows)
            if nr is None:
                if mu > 0: return {}                       # positive term dropped (lower bound 0)
                raise ValueError('no unimodular normalization')
            rows = nr
        try:
            return count_poly(node, rows, n)
        except ValueError:
            if mu > 0: return {}                           # positive term dropped (lower bound 0)
            raise
    for g, c in rows:
        if all(x == 0 for x in c):
            if not ge(node, g): return {}
    if nf == 0: return {(-1, -1): Fr(1)}
    L, U = [], []
    for g, c in rows:
        d = c[0]
        if d == 0: continue
        if d > 0:   # z <= g/d ; floor
            U.append(fscal(g, Fr(1, d)) if (d == 1 or mu < 0) else fscal(fadd(g, ONEf(n), -(d - 1)), Fr(1, d)))
        else:       # z >= g/d (d<0) ; ceil
            e = -d
            lo = fscal(g, Fr(-1, e))          # -g/e
            L.append(lo if (e == 1 or mu < 0) else fadd(lo, ONEf(n), Fr(e - 1, e)))
    if not L or not U: raise ValueError('unbounded 1D')
    lo = L[argbest(node, L, True)]; up = U[argbest(node, U, False)]
    ln = fadd(fadd(up, lo, -1), ONEf(n))
    if mu > 0 and not (fint(ln)):
        return pform(ln) if soft_ge(node, ln) else {}
    if not ge(node, ln): return {}
    return pform(ln)

def gterms_to_q(terms, NV=5, drop=(1,)):
    import math
    keep = [i for i in range(NV) if i not in drop]
    T = []
    for mu, nf, rows in terms:
        R = []
        for g, c in rows:
            gq = tuple(g[i] for i in keep) + (g[NV],)
            c = tuple(Fr(x) for x in c)
            den = 1
            for x in c: den = den * x.denominator // math.gcd(den, x.denominator)
            if den != 1: c = tuple(x * den for x in c); gq = fscal(gq, den)
            R.append((gq, c))
        T.append((mu, nf, R))
    return T


def cg_round(cons, n):
    """each row g.q + g0 >= 0 scaled to integer primitive coefficients and the constant floored (valid for integer q)"""
    import math
    R = []
    for g in cons:
        den = 1
        for x in g: den = den * Fr(x).denominator // math.gcd(den, Fr(x).denominator)
        a = [int(Fr(x) * den) for x in g[:n]]; b = Fr(g[n]) * den
        gg = 0
        for v in a: gg = math.gcd(gg, abs(v))
        if gg == 0: continue
        R.append(tuple(Fr(v // gg) for v in a) + (Fr(math.floor(b / gg)),))
    return R

def cg_empty(cons, n):
    """True if the polyhedron {q: g.q + g0 >= 0} has no integer point, shown by rounding each row (Chvatal-Gomory) and an exact LP."""
    import math
    R = []
    for g in cons:
        den = 1
        for x in g: den = den * Fr(x).denominator // math.gcd(den, Fr(x).denominator)
        a = [int(Fr(x) * den) for x in g[:n]]; b = Fr(g[n]) * den
        gg = 0
        for v in a: gg = math.gcd(gg, abs(v))
        if gg == 0:
            if b < 0: return True
            continue
        R.append(tuple(Fr(v // gg) for v in a) + (Fr(math.floor(b / gg)),))
    A = [[-x for x in g[:n]] for g in R]; bb = [g[n] for g in R]
    return lp_min([Fr(0)] * n, A, bb)[0] == 'inf'

def solve_any(T, cons, n, log=None, maxnodes=10**7, state=None, ckpt=None, fails0=None, counts0=(0, 0)):
    """T: list of (mu, nf, rows). DFS branch and bound; optional checkpoint file for resuming."""
    stack = [(cons, {})] if state is None else list(state)
    nodes, leaves = counts0; fails = list(fails0 or []); t_last = time.time()
    T2 = []
    for mu, nf, rows in T:
        if nf == 2:
            nr = normalize_rows(rows)
            if nr is None:
                if mu > 0: continue
                raise ValueError('no unimodular normalization for a negative term')
            rows = nr
        T2.append((mu, nf, rows))
    T = [(mu, nf, [(tuple(_z(x) for x in g), tuple(_z(x) for x in cc)) for g, cc in rows]) for mu, nf, rows in T2]
    stack = [(tuple(e[0]) if False else [tuple(_z(x) for x in g) for g in e[0]],) + tuple(e[1:]) for e in stack]
    while stack:
        c, kn = stack.pop(); nodes += 1
        node = Node(c, n, kn)
        if not node.feasible(): continue
        try:
            F = {}
            for mu, nf, rows in T:
                F = padd(F, count_any(node, nf, rows, n, mu), mu)
        except NeedBranch as nb:
            f = nb.f
            k1 = dict(node.known); k1[f] = 'ge'
            k2 = dict(node.known); k2[f] = 'lt'
            if fint(f):
                stack.append((c + [f], k1)); stack.append((c + [fadd(fscal(f, -1), tuple([Fr(0)] * n + [Fr(-1)]))], k2))
            else:
                stack.append((c + [f], k1)); stack.append((c + [fscal(f, -1)], dict(node.known)))
            continue
        except NeedResidue as nr:
            for r in range(nr.d):
                k1 = dict(node.known); k1[('mod', nr.X, nr.d)] = r
                stack.append((c, k1))
            continue
        leaves += 1
        ok = handelman(F, c, n)
        if not ok and cg_empty(c, n): ok = True
        if not ok: ok = handelman(F, cg_round(c, n), n)
        if not ok: fails.append((c, F))
        if log and leaves % 100 == 0: print('leaf', leaves, 'nodes', nodes, 'fails', len(fails), 'stack', len(stack), flush=True, file=log)
        if ckpt and time.time() - t_last > 300:
            pickle.dump(([(e[0], {k: v for k, v in e[1].items() if isinstance(k, tuple) and k and k[0] == 'mod'}) + tuple(e[2:]) for e in stack], nodes, leaves, fails), open(ckpt + '.tmp', 'wb')); os.replace(ckpt + '.tmp', ckpt); t_last = time.time()
        if nodes > maxnodes: break
    return nodes, leaves, fails, stack
