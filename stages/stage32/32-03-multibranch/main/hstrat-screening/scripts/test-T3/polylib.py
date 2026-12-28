"""Pure-Python polynomial tools for TEST-T3 (P20).
Polynomials are lists of coefficients low -> high.
No sympy.  Contents:
  - integer polys, F_p polys, F_q = F_p[t]/(phi) polys
  - squarefree / distinct-degree / Cantor-Zassenhaus factorisation over F_p and F_q
  - Sturm real-root count, Bareiss determinant (discriminant)
  - first-order Montes (Newton polygon + residual polynomial) local factor degrees
"""
from fractions import Fraction
import random, re

random.seed(12345)

# ---------------------------------------------------------------- loading
F16 = [69522857666015625,-259552001953125000,386279296875000000,-288125244140625000,108854438476562500,-16921580390625000,-126641031250000,54945201875000,31961595318750,3557111457000,257740037664,11693749320,387256020,4349576,57072,-536,1][::-1]
F21 = [36947297000885009765625, -155178647403717041015625,
       269895899336242675781250, -248405624152404785156250,
       126681317445025634765625, -32818497157531494140625,
       2511366768904921875000, 397101972964640625000,
       -11800995480262968750, -4691167626714831250,
       -1297953897753812500, -174581640505856700,
       -16297170122796006, -1271679181193514, -76432978873224,
       -3625076164440, -136002746091, -3533051205, -60835102,
       -827578, -6579, 27][::-1]


def parse_gp(text):
    text = text.replace(' ', '').replace('\n', '').replace('\\', '')
    terms = re.findall(r'([+-]?[0-9]*)\*?(x(\^[0-9]+)?)?', text)
    coeffs = {}
    for c, xs, pw in terms:
        if c == '' and xs == '':
            continue
        if c in ('', '+'):
            cv = 1
        elif c == '-':
            cv = -1
        else:
            cv = int(c)
        if xs == '':
            k = 0
        elif pw == '':
            k = 1
        else:
            k = int(pw[1:])
        coeffs[k] = coeffs.get(k, 0) + cv
    n = max(coeffs)
    return [coeffs.get(i, 0) for i in range(n + 1)]


def vp(n, p):
    if n == 0:
        return 10 ** 9
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

# ---------------------------------------------------------------- F_p polys

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, p):
    return trim([x % p for x in a])


def padd(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def psub(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def pmul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return pmod(r, p)


def pdivmod(a, b, p):
    a = a[:]; q = [0] * max(len(a) - len(b) + 1, 1)
    inv = pow(b[-1], p - 2, p)
    while len(a) >= len(b) and a:
        c = a[-1] * inv % p
        d = len(a) - len(b)
        q[d] = c
        for i, y in enumerate(b):
            a[d + i] = (a[d + i] - c * y) % p
        trim(a)
    return trim(q), a


def pgcd(a, b, p):
    a = pmod(a, p); b = pmod(b, p)
    while b:
        a, b = b, pdivmod(a, b, p)[1]
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [x * inv % p for x in a]
    return a


def pderiv(a, p):
    return trim([(i * a[i]) % p for i in range(1, len(a))])


def ppowmod(base, e, m, p):
    r = [1]; b = pdivmod(base, m, p)[1]
    while e:
        if e & 1:
            r = pdivmod(pmul(r, b, p), m, p)[1]
        b = pdivmod(pmul(b, b, p), m, p)[1]
        e >>= 1
    return r


def monic(a, p):
    inv = pow(a[-1], p - 2, p)
    return [x * inv % p for x in a]

# generic field ops wrapper so that F_p and F_q share the factor code
class Fp:
    def __init__(self, p):
        self.p = p; self.q = p
    def add(self, x, y): return (x + y) % self.p
    def sub(self, x, y): return (x - y) % self.p
    def mul(self, x, y): return x * y % self.p
    def inv(self, x): return pow(x, self.p - 2, self.p)
    def zero(self): return 0
    def one(self): return 1
    def iszero(self, x): return x % self.p == 0
    def rand(self): return random.randrange(self.p)
    def frompint(self, n): return n % self.p


class Fq:
    """F_p[t]/(phi), phi monic irreducible over F_p, elements tuples len k."""
    def __init__(self, p, phi):
        self.p = p; self.phi = phi; self.k = len(phi) - 1; self.q = p ** self.k
    def norm(self, a):
        a = list(a) + [0] * (self.k - len(a))
        return tuple(a[:self.k])
    def red(self, poly):
        r = pdivmod(pmod(poly, self.p), self.phi, self.p)[1] if poly else []
        return self.norm(r)
    def add(self, x, y): return tuple((a + b) % self.p for a, b in zip(x, y))
    def sub(self, x, y): return tuple((a - b) % self.p for a, b in zip(x, y))
    def mul(self, x, y):
        return self.red(pmul(trim(list(x)), trim(list(y)), self.p))
    def zero(self): return tuple([0] * self.k)
    def one(self): return self.norm([1])
    def iszero(self, x): return all(c == 0 for c in x)
    def inv(self, x):
        # x^(q-2)
        r = self.one(); b = x; e = self.q - 2
        while e:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b); e >>= 1
        return r
    def rand(self): return tuple(random.randrange(self.p) for _ in range(self.k))
    def frompint(self, n): return self.norm([n % self.p])

# polynomials over a field object K: lists of field elements, low->high

def ktrim(K, a):
    while a and K.iszero(a[-1]):
        a.pop()
    return a


def kmul(K, a, b):
    if not a or not b:
        return []
    r = [K.zero()] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if K.iszero(x):
            continue
        for j, y in enumerate(b):
            r[i + j] = K.add(r[i + j], K.mul(x, y))
    return ktrim(K, r)


def kdivmod(K, a, b):
    a = a[:]; q = [K.zero()] * max(len(a) - len(b) + 1, 1)
    inv = K.inv(b[-1])
    while len(a) >= len(b) and a:
        c = K.mul(a[-1], inv); d = len(a) - len(b); q[d] = c
        for i, y in enumerate(b):
            a[d + i] = K.sub(a[d + i], K.mul(c, y))
        ktrim(K, a)
    return ktrim(K, q), a


def kmonic(K, a):
    inv = K.inv(a[-1]); return [K.mul(x, inv) for x in a]


def kgcd(K, a, b):
    a = ktrim(K, a[:]); b = ktrim(K, b[:])
    while b:
        a, b = b, kdivmod(K, a, b)[1]
    return kmonic(K, a) if a else a


def kderiv(K, a):
    return ktrim(K, [K.mul(K.frompint(i), a[i]) for i in range(1, len(a))])


def kpowmod(K, base, e, m):
    r = [K.one()]; b = kdivmod(K, base, m)[1]
    while e:
        if e & 1:
            r = kdivmod(K, kmul(K, r, b), m)[1]
        b = kdivmod(K, kmul(K, b, b), m)[1]; e >>= 1
    return r


def ksub(K, a, b):
    n = max(len(a), len(b))
    return ktrim(K, [K.sub(a[i] if i < len(a) else K.zero(), b[i] if i < len(b) else K.zero()) for i in range(n)])


def kpth_root(K, a):
    """a is a polynomial in x^p; return its p-th root (coefficientwise x^(1/p) root)."""
    p = K.p
    # coefficient c -> c^(q/p)
    def root(c):
        r = c; e = K.q // p
        res = K.one(); b = c
        while e:
            if e & 1:
                res = K.mul(res, b)
            b = K.mul(b, b); e >>= 1
        return res
    return ktrim(K, [root(a[i]) for i in range(0, len(a), p)])


def ksqf(K, f):
    """Squarefree decomposition: list of (g, m) with f = prod g^m (monic)."""
    out = []
    f = kmonic(K, f)
    def rec(f, mult):
        if len(f) <= 1:
            return
        df = kderiv(K, f)
        if not df:
            rec(kpth_root(K, f), mult * K.p)
            return
        c = kgcd(K, f, df)
        w = kdivmod(K, f, c)[0]
        i = 1
        while len(w) > 1:
            y = kgcd(K, w, c)
            z = kdivmod(K, w, y)[0]
            if len(z) > 1:
                out.append((kmonic(K, z), i * mult))
            i += 1
            w = y
            c = kdivmod(K, c, y)[0]
        if len(c) > 1:
            rec(kpth_root(K, c), mult * K.p)
    rec(f, 1)
    return out


def kddf(K, f):
    """f squarefree monic. returns list of (g_d, d) with g_d product of irreducibles of degree d."""
    res = []; d = 0
    x = [K.zero(), K.one()]
    h = x[:]
    f = f[:]
    while len(f) - 1 >= 2 * (d + 1):
        d += 1
        h = kpowmod(K, h, K.q, f)
        g = kgcd(K, f, ksub(K, h, x))
        if len(g) > 1:
            res.append((g, d))
            f = kdivmod(K, f, g)[0]
            h = kdivmod(K, h, f)[1]
    if len(f) > 1:
        res.append((kmonic(K, f), len(f) - 1))
    return res


def kedf(K, g, d):
    """equal-degree split of g (product of irreducibles of degree d)."""
    n = len(g) - 1
    if n == d:
        return [g]
    while True:
        a = [K.rand() for _ in range(n)]
        a = ktrim(K, a)
        if len(a) < 2:
            continue
        if K.p == 2:
            # trace map
            k = (K.q).bit_length() - 1  # q = 2^k
            t = a[:]; s = a[:]
            for _ in range(k * d - 1):
                s = kdivmod(K, kmul(K, s, s), g)[1]
                t = ktrim(K, [K.add(t[i] if i < len(t) else K.zero(), s[i] if i < len(s) else K.zero()) for i in range(max(len(t), len(s)))])
            b = t
        else:
            e = (K.q ** d - 1) // 2
            b = kpowmod(K, a, e, g)
            b = ksub(K, b, [K.one()])
        h = kgcd(K, g, b)
        if 1 < len(h) < len(g):
            return kedf(K, h, d) + kedf(K, kdivmod(K, g, h)[0], d)


def kfactor(K, f):
    """full factorisation: list of (irreducible monic, multiplicity)."""
    out = []
    for g, m in ksqf(K, f):
        for gd, d in kddf(K, g):
            for h in kedf(K, gd, d):
                out.append((h, m))
    return out


def kfactor_degrees(K, f):
    out = []
    for g, m in ksqf(K, f):
        for gd, d in kddf(K, g):
            out += [(d, m)] * ((len(gd) - 1) // d)
    return out

# ---------------------------------------------------------------- Frobenius cycle type

def frob_type(f, p):
    """cycle type of Frob_p on roots if p unramified-looking (squarefree mod p and p not | lc)."""
    if f[-1] % p == 0:
        return None
    g = pmod(f, p)
    if pgcd(g, pderiv(g, p), p) != [1]:
        return None
    K = Fp(p)
    degs = []
    for gd, d in kddf(K, monic(g, p)):
        degs += [d] * ((len(gd) - 1) // d)
    return sorted(degs, reverse=True)

# ---------------------------------------------------------------- Sturm

def ipoly_eval_sign_inf(a, sign):
    # sign of a at +inf (sign=1) or -inf (sign=-1)
    a = trim(a[:])
    if not a:
        return 0
    lc = a[-1]; d = len(a) - 1
    s = 1 if lc > 0 else -1
    if sign < 0 and d % 2 == 1:
        s = -s
    return s


def qrem(a, b):
    a = [Fraction(x) for x in a]; b = [Fraction(x) for x in b]
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]; d = len(a) - len(b)
        for i, y in enumerate(b):
            a[d + i] -= c * y
        trim(a)
    return a


def real_roots(f):
    seq = [[Fraction(x) for x in f], [Fraction(i * f[i]) for i in range(1, len(f))]]
    while True:
        r = qrem(seq[-2], seq[-1])
        if not r:
            break
        # normalise to keep sizes moderate
        m = max(abs(x) for x in r)
        seq.append([-x / m for x in r])
    def changes(sign):
        s = [ipoly_eval_sign_inf(q, sign) for q in seq]
        s = [x for x in s if x != 0]
        return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
    return changes(-1) - changes(1)

# ---------------------------------------------------------------- discriminant (Bareiss)

def bareiss_det(M):
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def resultant(a, b):
    m = len(a) - 1; n = len(b) - 1
    N = m + n
    M = []
    for i in range(n):
        row = [0] * N
        for j, c in enumerate(reversed(a)):
            row[i + j] = c
        M.append(row)
    for i in range(m):
        row = [0] * N
        for j, c in enumerate(reversed(b)):
            row[i + j] = c
        M.append(row)
    return bareiss_det(M)


def discriminant(f):
    n = len(f) - 1
    df = [i * f[i] for i in range(1, len(f))]
    r = resultant(f, df)
    s = -1 if (n * (n - 1) // 2) % 2 else 1
    assert r % f[-1] == 0
    return s * r // f[-1]

# ---------------------------------------------------------------- Newton polygon / Montes order 1

def lower_hull(pts):
    pts = sorted(pts)
    hull = []
    for P in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (P[0] - x1) >= (P[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(P)
    return hull


def phi_expansion(f, phi):
    """integer f, integer monic phi: f = sum a_i phi^i, deg a_i < deg phi."""
    out = []
    a = f[:]
    while a:
        q = [0] * max(len(a) - len(phi) + 1, 1)
        r = a[:]
        while len(r) >= len(phi) and r:
            c = r[-1]; d = len(r) - len(phi); q[d] = c
            for i, y in enumerate(phi):
                r[d + i] -= c * y
            trim(r)
        out.append(r)
        a = trim(q)
    return out


def vpoly(a, p):
    return min((vp(c, p) for c in a if c), default=10 ** 9)


def montes1(f, p):
    """First-order Montes.  Returns list of pieces:
    ('exact', e, fdeg)  -> one local factor, ramification e, residue degree fdeg
    ('cluster', size, e0, f0, how) -> size roots whose local factors have e multiple of e0,
                                       f multiple of f0 (unresolved at order 1)."""
    pieces = []
    # x-adic polygon (all roots incl. negative valuation)
    pts = [(i, vp(c, p)) for i, c in enumerate(f) if c]
    hull = lower_hull(pts)
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        L = x2 - x1; sl = Fraction(y2 - y1, L)
        if sl == 0:
            # unit roots: reduce
            g = [f[i] % p if vp(f[i], p) == y1 else 0 for i in range(x1, x2 + 1)]
            g = [c // p ** 0 for c in g]
            g = pmod([ (f[i] // p ** y1) % p if f[i] and vp(f[i], p) >= y1 else 0 for i in range(x1, x2 + 1)], p)
            K = Fp(p)
            for phi, m in kfactor(K, monic(g, p)):
                if phi == [0, 1]:
                    continue
                if m == 1:
                    pieces.append(('exact', 1, len(phi) - 1))
                else:
                    pieces += phi_polygon(f, p, phi, m)
            continue
        e = sl.denominator; h = -sl.numerator
        # residual over F_p
        K = Fp(p)
        R = []
        for j in range(L // e + 1):
            i = x1 + j * e
            target = y1 - j * h
            c = f[i]
            if c and vp(c, p) == target:
                R.append((c // p ** target) % p)
            else:
                R.append(0)
        R = trim(R)
        for psi, m in kfactor(K, monic(R, p)):
            if m == 1:
                pieces.append(('exact', e, len(psi) - 1))
            else:
                pieces.append(('cluster', e * (len(psi) - 1) * m, e, len(psi) - 1, 'x-slope %s psi^%d' % (sl, m)))
    return pieces


def phi_polygon(f, p, phi_bar, m):
    phi = phi_bar[:]  # integer lift (coefficients 0..p-1), monic
    k = len(phi) - 1
    a = phi_expansion(f, phi)
    pts = [(i, vpoly(c, p)) for i, c in enumerate(a[:m + 1]) if c]
    hull = lower_hull(pts)
    # principal part: from i=0 to i=m (must have v(a_m)=0)
    pieces = []
    Kq = Fq(p, phi_bar)
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        L = x2 - x1; sl = Fraction(y2 - y1, L)
        if sl >= 0:
            continue
        e = sl.denominator; h = -sl.numerator
        R = []
        for j in range(L // e + 1):
            i = x1 + j * e; target = y1 - j * h
            c = a[i]
            if c and vpoly(c, p) == target:
                R.append(Kq.red([x // p ** target for x in c]))
            else:
                R.append(Kq.zero())
        R = ktrim(Kq, R)
        for d, mm in kfactor_degrees(Kq, kmonic(Kq, R)):
            if mm == 1:
                pieces.append(('exact', e, k * d))
            else:
                pieces.append(('cluster', e * k * d * mm, e, k * d, 'phi=%s slope %s psi^%d' % (phi_bar, sl, mm)))
    return pieces


def summarize(pieces):
    ex = sorted([(e * fd, e, fd) for t, e, fd in [(x[0], x[1], x[2]) for x in pieces if x[0] == 'exact']], reverse=True)
    cl = [x for x in pieces if x[0] == 'cluster']
    return ex, cl

# ---------------------------------------------------------------- integer-centre descent (crude order >=2)

def taylor_shift(f, a):
    """coefficients of f(x+a) (integers)."""
    n = len(f) - 1
    g = f[:]
    for i in range(n):
        for j in range(n - 1, i - 1, -1):
            g[j] += a * g[j + 1]
    return g


def descend(f, p, a, vmin, depth=0, maxdepth=40):
    """Analyse roots x with v(x-a) > vmin.  Returns list of pieces as montes1."""
    g = taylor_shift(f, a)
    pts = [(i, vp(c, p)) for i, c in enumerate(g) if c]
    hull = lower_hull(pts)
    pieces = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        L = x2 - x1; sl = Fraction(y2 - y1, L)
        s = -sl
        if s <= vmin:
            continue
        e = sl.denominator; h = -sl.numerator
        R = []
        for j in range(L // e + 1):
            i = x1 + j * e; target = y1 - j * h
            c = g[i]
            R.append((c // p ** target) % p if c and vp(c, p) == target else 0)
        R = trim(R)
        K = Fp(p)
        for psi, m in kfactor(K, monic(R, p)):
            if psi == [0, 1]:
                continue
            if m == 1:
                pieces.append(('exact', e, len(psi) - 1))
            elif e == 1 and len(psi) == 2 and depth < maxdepth:
                c0 = (-psi[0]) % p
                pieces += descend(f, p, a + c0 * p ** h, s, depth + 1, maxdepth)
            else:
                pieces.append(('cluster', e * (len(psi) - 1) * m, e, len(psi) - 1, 'centre %d slope %s psi^%d' % (a, sl, m)))
    return pieces


def local_pieces(f, p):
    """montes1, then for clusters on unit roots with linear phi try integer-centre descent."""
    pcs = montes1(f, p)
    out = []
    for pc in pcs:
        if pc[0] == 'cluster' and pc[4].startswith('phi=[') and pc[3] == 1 and pc[2] == 1:
            # phi linear: phi=[c,1] -> root -c
            import ast
            phi = ast.literal_eval(pc[4].split(' slope')[0][4:])
            if len(phi) == 2:
                a = (-phi[0]) % p
                sub = descend(f, p, a, Fraction(0))
                tot = sum(x[1] * x[2] if x[0] == 'exact' else x[1] for x in sub)
                if tot == pc[1]:
                    out += sub
                    continue
        out.append(pc)
    return out

# ---------------------------------------------------------------- characteristic polynomial of an element of Q[x]/f

def charpoly_elem(f, P):
    """char poly (low->high, Fractions, monic) of multiplication by P(x) on Q[x]/(f)."""
    n = len(f) - 1
    fm = [Fraction(c, f[-1]) for c in f]
    def mulx_red(v):  # v length n, times x mod f
        r = [Fraction(0)] + v[:-1]
        top = v[-1]
        if top:
            for i in range(n):
                r[i] -= top * fm[i]
        return r
    # matrix columns: P * x^j mod f
    Pv = [Fraction(c) for c in P]
    # reduce P mod f
    Pr = [Fraction(0)] * n
    xj = [Fraction(0)] * n; xj[0] = Fraction(1)
    for c in Pv:
        if c:
            for i in range(n):
                Pr[i] += c * xj[i]
        xj = mulx_red(xj)
    cols = []
    v = Pr[:]
    for j in range(n):
        cols.append(v)
        v = mulx_red(v)
    M = [[cols[j][i] for j in range(n)] for i in range(n)]
    # Hessenberg reduction then charpoly
    for m in range(1, n - 1):
        piv = None
        for i in range(m, n):
            if M[i][m - 1] != 0:
                piv = i; break
        if piv is None:
            continue
        if piv != m:
            M[piv], M[m] = M[m], M[piv]
            for r in M:
                r[piv], r[m] = r[m], r[piv]
        for i in range(m + 1, n):
            if M[i][m - 1] != 0:
                u = M[i][m - 1] / M[m][m - 1]
                for k in range(n):
                    M[i][k] -= u * M[m][k]
                for r in M:
                    r[m] += u * r[i]
    # charpoly of Hessenberg via recurrence
    polys = [[Fraction(1)]]
    for k in range(1, n + 1):
        # p_k = (x - h_kk) p_{k-1} - sum_{i<k} h_{ik} * prod_{j=i+1}^{k} h_{j,j-1} * p_{i-1}
        pk = [Fraction(0)] + polys[k - 1]
        for i in range(len(polys[k - 1])):
            pk[i] -= M[k - 1][k - 1] * polys[k - 1][i]
        prod = Fraction(1)
        for i in range(k - 1, 0, -1):
            prod *= M[i][i - 1]
            c = M[i - 1][k - 1] * prod
            if c:
                for t in range(len(polys[i - 1])):
                    pk[t] -= c * polys[i - 1][t]
        polys.append(pk)
    return polys[n]


def frac_to_int_poly(c):
    from math import gcd
    L = 1
    for x in c:
        L = L * x.denominator // gcd(L, x.denominator)
    v = [int(x * L) for x in c]
    g = 0
    for x in v:
        g = gcd(g, x)
    return [x // g for x in v]

# ---------------------------------------------------------------- integer Sturm sequence (primitive PRS, sign-correct)

def iprem(a, b):
    a = a[:]; k = len(a) - len(b) + 1; lc = b[-1]
    while len(a) >= len(b) and a:
        c = a[-1]; d = len(a) - len(b)
        a = [x * lc for x in a]
        for i, y in enumerate(b):
            a[d + i] -= c * y
        trim(a)
        k -= 1
    # a = lc^(k_used) * rem; remaining k means extra multiplications not done
    used = (len(a) and 0)  # placeholder
    return a


def real_roots_int(f):
    from math import gcd
    def prim(a):
        g = 0
        for x in a: g = gcd(g, x)
        return [x // g for x in a] if g else a
    s0 = prim(f[:]); s1 = prim([i * f[i] for i in range(1, len(f))])
    seq = [s0, s1]
    while True:
        a, b = seq[-2], seq[-1]
        # exact sign-correct pseudo remainder: multiply a by |lc(b)|^(da-db+1)
        k = len(a) - len(b) + 1
        A = [x * abs(b[-1]) ** k for x in a]
        # now do exact division over Z (possible since lc divides after scaling? use Fraction-free loop)
        r = A[:]
        while len(r) >= len(b) and r:
            c = r[-1]
            if c % b[-1] != 0:
                # fall back: scale
                r = [x * abs(b[-1]) for x in r]; continue
            q = c // b[-1]; d = len(r) - len(b)
            for i, y in enumerate(b):
                r[d + i] -= q * y
            trim(r)
        if not r:
            break
        seq.append(prim([-x for x in r]))
    def sgn_inf(q, sign):
        lc = q[-1]; d = len(q) - 1
        s = 1 if lc > 0 else -1
        if sign < 0 and d % 2: s = -s
        return s
    def ch(sign):
        s = [sgn_inf(q, sign) for q in seq]
        return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
    return ch(-1) - ch(1)
