"""VERIFY-V2: independent local factor degrees of the quotient polynomials (no PARI, no sympy).
Method: Zassenhaus Round 2 (p-radical + ring of multipliers) gives a p-maximal order O starting from Z[theta]
(theta = root of a monic integer transform g of the quotient polynomial).  Then A = O/pO is an F_p-algebra,
ker(Frob - 1) is spanned by the primitive idempotents e_i (one per prime above p), dim(A e_i) = e_i f_i
(= degree of the corresponding Q_p-irreducible factor), rank(Frob^k restricted to A e_i) = f_i.
Usage: python3 -I round2_local.py <name> p1 p2 ...   (name in Q16, Q21, Q28)
"""
import sys, os, time, itertools
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    txt = open(os.path.join(HERE, 'GF16_21.wl' if name in ('Q16', 'Q21') else 'GF28dir.wl')).read()
    key = {'Q16': 'GF16rev', 'Q21': 'GF21dir', 'Q28': 'GF28dir'}[name]
    line = [l for l in txt.splitlines() if l.startswith(key)][0]
    body = line.split('=', 1)[1].strip().rstrip(';')
    coeffs = {}
    for term in body.split('+'):
        c, e = term.split('*x^')
        coeffs[int(e)] = int(c.strip('()'))
    n = max(coeffs)
    return [coeffs.get(i, 0) for i in range(n + 1)]


def polmulmod(a, b, g):
    n = len(g) - 1
    prod = [0] * (2 * n - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    prod[i + j] += x * y
    for k in range(2 * n - 2, n - 1, -1):
        c = prod[k]
        if c:
            for i in range(n):
                prod[k - n + i] -= c * g[i]
            prod[k] = 0
    return prod[:n]


def hnf(rows, n):
    """row-style HNF of an integer matrix of full column rank n; returns n x n upper triangular."""
    A = [list(r) for r in rows if any(r)]
    out = []
    for col in range(n):
        piv = [r for r in A if r[col] != 0]
        rest = [r for r in A if r[col] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[col]))
            p0 = piv[0]
            new = [p0]
            for r in piv[1:]:
                q = r[col] // p0[col]
                rr = [x - q * y for x, y in zip(r, p0)]
                if rr[col] != 0:
                    new.append(rr)
                elif any(rr):
                    rest.append(rr)
            piv = new
        assert piv, 'not full rank'
        p0 = piv[0]
        if p0[col] < 0:
            p0 = [-x for x in p0]
        out.append(p0)
        A = rest
    for i in range(n):
        for k in range(i):
            q = out[k][i] // out[i][i]
            if q:
                out[k] = [x - q * y for x, y in zip(out[k], out[i])]
    return out


def solve_upper(B, w):
    """c with c.B = w, B upper triangular (rows)."""
    n = len(B)
    c = [Fraction(0)] * n
    for j in range(n):
        s = Fraction(w[j])
        for i in range(j):
            if c[i] and B[i][j]:
                s -= c[i] * B[i][j]
        c[j] = s / B[j][j]
    return c


def nullspace_mod(M, p):
    """left kernel: vectors y with y.M = 0 mod p. M: list of rows (len m each), returns list of y (len rows)."""
    nr = len(M)
    nc = len(M[0]) if M else 0
    # transpose system: M^T y = 0
    A = [[M[i][j] % p for i in range(nr)] for j in range(nc)]
    pivcols = []
    r = 0
    for c in range(nr):
        pr = None
        for i in range(r, len(A)):
            if A[i][c]:
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        pivcols.append(c)
        r += 1
        if r == len(A):
            break
    free = [c for c in range(nr) if c not in pivcols]
    basis = []
    for fc in free:
        y = [0] * nr
        y[fc] = 1
        for i, pc in enumerate(pivcols):
            y[pc] = (-A[i][fc]) % p
        basis.append(y)
    return basis


def rank_mod(M, p):
    A = [[x % p for x in r] for r in M]
    rk = 0
    ncol = len(A[0]) if A else 0
    for c in range(ncol):
        pr = None
        for i in range(rk, len(A)):
            if A[i][c]:
                pr = i
                break
        if pr is None:
            continue
        A[rk], A[pr] = A[pr], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


class Order:
    def __init__(self, g, Bint, den):
        self.g, self.B, self.den, self.n = g, Bint, den, len(g) - 1
        self._tab = None

    def coords(self, w):  # w: integer or Fraction vector in power basis -> coords in O
        return [x * self.den for x in solve_upper(self.B, w)]

    def elem(self, c):  # O-coords -> power-basis Fraction vector
        n = self.n
        v = [Fraction(0)] * n
        for i, ci in enumerate(c):
            if ci:
                for j in range(i, n):
                    if self.B[i][j]:
                        v[j] += Fraction(ci) * self.B[i][j]
        return [x / self.den for x in v]

    def table(self):
        if self._tab is None:
            n = self.n
            T = [[None] * n for _ in range(n)]
            for i in range(n):
                for j in range(i, n):
                    prod = polmulmod(self.B[i], self.B[j], self.g)
                    c = self.coords([Fraction(x, self.den * self.den) for x in prod])
                    assert all(x.denominator == 1 for x in c), 'order not closed'
                    T[i][j] = T[j][i] = [int(x) for x in c]
            self._tab = T
        return self._tab

    def mulmod(self, u, v, p):
        T = self.table(); n = self.n
        out = [0] * n
        for i in range(n):
            if u[i]:
                for j in range(n):
                    if v[j]:
                        c = u[i] * v[j]
                        Tij = T[i][j]
                        for k in range(n):
                            if Tij[k]:
                                out[k] += c * Tij[k]
        return [x % p for x in out]


def frob_matrix(O, p):
    n = O.n
    cols = []
    for i in range(n):
        e = [0] * n; e[i] = 1
        r = e[:]
        for _ in range(p - 1):
            r = O.mulmod(r, e, p)
        cols.append(r)
    # F as rows-image: image of basis i is cols[i]; we use row-vector convention y -> y.F with F[i] = cols[i]
    return cols


def matmul_mod(A, B, p):
    n = len(A); m = len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)) if A[i][k]) % p for j in range(m)] for i in range(n)]


def round2(O, p):
    n = O.n
    while True:
        F = frob_matrix(O, p)
        k = 1
        while p ** k < n:
            k += 1
        Fk = F
        for _ in range(k - 1):
            Fk = matmul_mod(Fk, F, p)
        rad = nullspace_mod(Fk, p)  # y with y.F^k = 0 : nilpotent elements of O/pO
        # I = span(rad) + pO, basis in O-coords
        W = hnf(rad + [[p if j == i else 0 for j in range(n)] for i in range(n)], n)
        # multiplier condition: y in O/pO with y*w_j in pI for all j
        Wp_rows = [[x * p for x in r] for r in W]  # basis of pI in O-coords (upper triangular)
        rows = []
        T = O.table()
        for i in range(n):
            row = []
            for wj in W:
                # O-coords of b_i * w_j
                v = [0] * n
                for a in range(n):
                    if wj[a]:
                        for kk in range(n):
                            if T[i][a][kk]:
                                v[kk] += wj[a] * T[i][a][kk]
                c = solve_upper(Wp_rows, v)  # coords in pI basis; need integrality <=> in pI
                # coords in I basis are integers (I ideal); c = (I-coords)/p ; condition: I-coords = 0 mod p
                ci = [x * p for x in c]
                assert all(x.denominator == 1 for x in ci)
                row.extend(int(x) % p for x in ci)
            rows.append(row)
        ker = nullspace_mod(rows, p)
        if not ker:
            return O
        # new order (1/p)(span ker + pO) in power-basis integer rows with denominator den*p
        gens = []
        for y in ker:
            v = [sum(y[i] * O.B[i][j] for i in range(n)) for j in range(n)]
            gens.append(v)
        gens += [[p * x for x in r] for r in O.B]
        Bn = hnf(gens, n)
        den = O.den * p
        # remove common factor
        from math import gcd
        gg = den
        for r in Bn:
            for x in r:
                gg = gcd(gg, x)
        Bn = [[x // gg for x in r] for r in Bn]
        O = Order(O.g, Bn, den // gg)
        print('   round2 p=%d: enlarged, index step p^%d' % (p, len(ker)), flush=True)


def local_degrees(O, p):
    n = O.n
    F = frob_matrix(O, p)
    ker = nullspace_mod([[(F[i][j] - (1 if i == j else 0)) % p for j in range(n)] for i in range(n)], p)
    allv = set()
    for coeffs in itertools.product(range(p), repeat=len(ker)):
        v = tuple(sum(c * kv[j] for c, kv in zip(coeffs, ker)) % p for j in range(n))
        if any(v):
            allv.add(v)
    idem = [v for v in allv if O.mulmod(list(v), list(v), p) == list(v)]
    prim = [e for e in idem if not any(e2 != e and O.mulmod(list(e), list(e2), p) == list(e2) for e2 in idem)]
    Fk = F
    for _ in range(7):
        Fk = matmul_mod(Fk, F, p)
    out = []
    for e in prim:
        Le = [O.mulmod([1 if j == i else 0 for j in range(n)], list(e), p) for i in range(n)]  # images of basis under *e
        dim = rank_mod(Le, p)
        fi = rank_mod(matmul_mod(Le, Fk, p), p)
        out.append((dim, fi, dim // fi))
    return sorted(out)


if __name__ == '__main__':
    name = sys.argv[1]
    ps = [int(x) for x in sys.argv[2:]]
    g = load(name)
    n = len(g) - 1
    assert g[-1] == 1
    print(name, 'monic transform degree', n, flush=True)
    O0 = Order(g, [[1 if i == j else 0 for j in range(n)] for i in range(n)], 1)
    for p in ps:
        t = time.time()
        O = round2(O0, p)
        res = local_degrees(O, p)
        print(name, 'p=%d' % p, '(deg, f, e) per prime:', res, 'sum deg', sum(r[0] for r in res), '[%.0fs]' % (time.time() - t), flush=True)
