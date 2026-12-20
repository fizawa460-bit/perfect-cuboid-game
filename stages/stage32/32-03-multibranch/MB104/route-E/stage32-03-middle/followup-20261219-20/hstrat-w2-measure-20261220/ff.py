"""Finite field F_p or F_p[t]/(t^2+1) polynomial arithmetic + factorization.
Elements encoded as ints: F_p: a; quadratic: a + p*b for a+b*t, t^2=-1."""
import random


class FF:
    def __init__(self, p, quad=False):
        self.p = p
        self.quad = quad
        self.q = p * p if quad else p
        self.zero = 0
        self.one = 1
        # tables
        q = self.q
        self.add_t = [[self._add_raw(a, b) for b in range(q)] for a in range(q)]
        self.mul_t = [[self._mul_raw(a, b) for b in range(q)] for a in range(q)]
        self.neg_t = [self._neg_raw(a) for a in range(q)]
        self.inv_t = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul_t[a][b] == 1:
                    self.inv_t[a] = b
                    break
            assert self.inv_t[a], a

    def _split(self, a):
        return a % self.p, a // self.p

    def _add_raw(self, a, b):
        if not self.quad:
            return (a + b) % self.p
        a1, a2 = self._split(a); b1, b2 = self._split(b)
        return (a1 + b1) % self.p + self.p * ((a2 + b2) % self.p)

    def _neg_raw(self, a):
        if not self.quad:
            return (-a) % self.p
        a1, a2 = self._split(a)
        return (-a1) % self.p + self.p * ((-a2) % self.p)

    def _mul_raw(self, a, b):
        if not self.quad:
            return (a * b) % self.p
        a1, a2 = self._split(a); b1, b2 = self._split(b)
        return (a1 * b1 - a2 * b2) % self.p + self.p * ((a1 * b2 + a2 * b1) % self.p)

    def add(self, a, b): return self.add_t[a][b]
    def sub(self, a, b): return self.add_t[a][self.neg_t[b]]
    def mul(self, a, b): return self.mul_t[a][b]
    def neg(self, a): return self.neg_t[a]
    def inv(self, a): return self.inv_t[a]

    def pow(self, a, e):
        r = 1
        while e:
            if e & 1: r = self.mul_t[r][a]
            a = self.mul_t[a][a]; e >>= 1
        return r

    def frobenius_inv(self, a):
        # inverse of c -> c^p ; identity on F_p, conjugation on F_{p^2}
        if not self.quad:
            return a
        a1, a2 = self._split(a)
        return a1 + self.p * ((-a2) % self.p)

    def __repr__(self):
        return f"F{self.q}"


def trim(f):
    f = list(f)
    while f and f[-1] == 0:
        f.pop()
    return f


def deg(f):
    return len(trim(f)) - 1


def padd(F, a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r[i] = F.add_t[x][y]
    return trim(r)


def psub(F, a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r[i] = F.add_t[x][F.neg_t[y]]
    return trim(r)


def pmul(F, a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    mt, at = F.mul_t, F.add_t
    for i, x in enumerate(a):
        if x == 0:
            continue
        mx = mt[x]
        for j, y in enumerate(b):
            if y:
                r[i + j] = at[r[i + j]][mx[y]]
    return trim(r)


def pdivmod(F, a, b):
    a = trim(a); b = trim(b)
    assert b, "div by zero poly"
    if len(a) < len(b):
        return [], a
    r = a[:]
    q = [0] * (len(a) - len(b) + 1)
    inv_lead = F.inv_t[b[-1]]
    for k in range(len(a) - len(b), -1, -1):
        coef = F.mul_t[r[k + len(b) - 1]][inv_lead] if k + len(b) - 1 < len(r) else 0
        q[k] = coef
        if coef:
            for j in range(len(b)):
                r[k + j] = F.add_t[r[k + j]][F.neg_t[F.mul_t[coef][b[j]]]]
    return trim(q), trim(r[:len(b) - 1])


def pmod(F, a, b):
    return pdivmod(F, a, b)[1]


def pdiv(F, a, b):
    q, r = pdivmod(F, a, b)
    assert not r, "not divisible"
    return q


def monic(F, a):
    a = trim(a)
    if not a:
        return a
    inv = F.inv_t[a[-1]]
    return [F.mul_t[c][inv] for c in a]


def pgcd(F, a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, pmod(F, a, b)
    return monic(F, a) if a else a


def pderiv(F, a):
    r = []
    for i in range(1, len(a)):
        c = a[i]
        # multiply by i mod p (scalar)
        r.append(F.mul_t[c][i % F.p] if not F.quad else
                 F.mul_t[c][i % F.p])  # i%p encodes scalar in both cases
    return trim(r)


def ppowmod(F, a, e, mod):
    r = [1]
    base = pmod(F, a, mod)
    while e:
        if e & 1:
            r = pmod(F, pmul(F, r, base), mod)
        e >>= 1
        if e:
            base = pmod(F, pmul(F, base, base), mod)
    return r


def pth_root(F, a):
    """a = h(T^p); return h. Coefficients: h_k = a_{kp}^{1/p}."""
    p = F.p
    r = []
    for i, c in enumerate(a):
        if i % p == 0:
            r.append(F.frobenius_inv(c))
        else:
            assert c == 0, "not a p-th power poly"
    return trim(r)


def _edf(F, g, k, rng):
    """g squarefree product of distinct irreducibles of degree k over F_q."""
    if deg(g) == k:
        return [g]
    q = F.q
    while True:
        a = trim([rng.randrange(q) for _ in range(deg(g))])
        if deg(a) < 1:
            continue
        if q % 2 == 1:
            b = ppowmod(F, a, (q ** k - 1) // 2, g)
            d = pgcd(F, g, psub(F, b, [1]))
        else:
            # trace from F_{q^k} to F_q
            b = []
            cur = pmod(F, a, g)
            for _ in range(k):
                b = padd(F, b, cur)
                cur = ppowmod(F, cur, q, g)
            d = pgcd(F, g, b)
        if 0 < deg(d) < deg(g):
            return _edf(F, d, k, rng) + _edf(F, pdiv(F, g, d), k, rng)


def factor_squarefree(F, f, rng):
    """f monic squarefree. Return list of monic irreducible factors."""
    f = monic(F, f)
    if deg(f) <= 1:
        return [f] if deg(f) == 1 else []
    out = []
    h = [0, 1]  # T
    k = 1
    while deg(f) >= 2 * k:
        h = ppowmod(F, h, F.q, f)
        g = pgcd(F, f, psub(F, h, [0, 1]))
        if deg(g) > 0:
            out.extend(_edf(F, g, k, rng))
            f = pdiv(F, f, g)
            if deg(f) < 1:
                return out
            h = pmod(F, h, f)
        k += 1
    if deg(f) >= 1:
        out.append(f)
    return out


def factor(F, f, rng=None):
    """Return list of (monic irreducible factor, multiplicity)."""
    if rng is None:
        rng = random.Random(20261220)
    f = monic(F, f)
    if deg(f) <= 0:
        return []
    if deg(f) == 1:
        return [(f, 1)]
    df = pderiv(F, f)
    if not df:
        # f = h(T^p) = prod phi_i(T)^{p*m_i} with phi_i = twist of factors of h
        h = pth_root(F, f)
        out = []
        for phi, m in factor(F, h, rng):
            # f = h(T)^p, so irreducible factors are those of h, mult x p
            out.append((phi, m * F.p))
        return out
    g = pgcd(F, f, df)
    if deg(g) == 0:
        return [(phi, 1) for phi in factor_squarefree(F, f, rng)]
    # f = (f/g) * g, both of smaller degree
    combined = {}
    for part in (pdiv(F, f, g), g):
        for phi, m in factor(F, part, rng):
            combined[tuple(phi)] = combined.get(tuple(phi), 0) + m
    return [(list(phi), m) for phi, m in combined.items()]


def factor_degrees(F, f):
    fac = factor(F, f)
    # verify reconstruction
    prod = [1]
    for phi, m in fac:
        for _ in range(m):
            prod = pmul(F, prod, phi)
    assert prod == monic(F, f), "factorization reconstruction failed"
    return sorted((deg(phi), m) for phi, m in fac), fac
