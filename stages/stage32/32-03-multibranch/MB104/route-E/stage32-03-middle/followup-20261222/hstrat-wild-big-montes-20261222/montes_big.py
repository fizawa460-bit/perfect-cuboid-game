#!/usr/bin/env python3
"""Montes next stage for l=5 clusters with multiplicity m>=25 in the two
big quotient polynomials (112233 Omega756, 121233 Omega1456).

Question per cluster: is there a prime with 25 | e (wild orbit >= 25),
or do all primes in the cluster have 5-part of e at most 5?

Method (exact, certified by truncation precision, no factorpadic ladder):
Embed Q(i) into Q_5 by i -> t, t^2 = -1, t = s0 mod 5 (s0=2 for the
prime pi=2-i, s0=3 for pi=2+i; v_pi becomes v_5).  For a Newton segment
of slope -r (root valuation r) put z = x / 5^r (d=1) resp.
z = x / tau^{3r}, tau^3 = 5 (d=3, tame extension Q_5(tau); the 5-part
of e is unchanged since the extension degree 3 is prime to 5 and to the
possible common factor).  F(z) is integral, F mod 5 (resp. mod tau) is
z^{x1} R'(z) (resp. z^{x1} R'(z^3)) with R' a unit-scaled residual.
A cluster is a factor phi'^m of R'.  Shift z = alpha0 + w with alpha0 a
lift of the cluster centre (integer lift if deg phi'=1; theta with
phi'(theta)=0 in the unramified quadratic extension if deg phi'=2;
integer cube root of the centre if d=3).  Exactly m roots have
v(w) > 0.  The Newton polygon of G(w) = F(alpha0+w) over j=0..m gives
the next Montes stage: a segment of slope -s and residual factor of
degree delta2, multiplicity m2 forces denom(s) | e and delta2 | f;
if the residual is separable (all m2=1) then e = denom(s) exactly.
Hence: some segment with 25 | denom(s)  => orbit >= 25 in the cluster;
all segments separable with 5-part of denom(s) <= 5 => all orbits <= 5;
an inseparable segment with 5-part of denom(s) <= 5 needs a further
stage (reported as UNDECIDED, with the subcluster data).

Coefficients are carried modulo 5^{Aeff}, Aeff = A + 70, so G_j is known
modulo 5^{Aeff - v5(j!)} and valuations < A are exact with exact unit
part mod 5.  G_m is a unit (checked), which certifies the hull endpoint.
Polynomial files are parsed as text data only (parse_big.parse_poly).

Usage: montes_big.py <polyfile> <label> [A]
"""
import os
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'hstrat-wild-big-20261222'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'hstrat-wild-big-method-20261222'))
from parse_big import parse_poly, newton          # noqa: E402
from newton_big import segment_residual, ptr, pmod, pgcd, pderiv, \
    psub, pdiv_exact, fmul, finv, ZERO, ONE       # noqa: E402
from residual_full_big import squarefree_kernel, ddf, edf, monic, \
    pdeg                                          # noqa: E402
import random                                     # noqa: E402

INF = 10 ** 9


def factor_full(res, p=5, q=5):
    """[(phi, m)] irreducible factors with multiplicity, over F_p
    (coeffs are (a,0) pairs)."""
    res = monic(res, p)
    if pdeg(res) <= 0:
        return []
    rng = random.Random(20261222)
    kern = squarefree_kernel(res, p, False)
    facs = []
    for d, chunk in ddf(kern, p, q):
        facs += edf(chunk, d, p, q, False, rng)
    out, rem = [], res
    for f in facs:
        m = 0
        while not pmod(rem, f, p):
            rem, m = pdiv_exact(rem, f, p), m + 1
        assert m >= 1
        out.append((f, m))
    assert pdeg(rem) == 0
    return sorted(out, key=lambda fm: (pdeg(fm[0]), fm[1],
                                       [c[0] for c in fm[0]]))


def v5_int(n):
    if n == 0:
        return INF
    v = 0
    while n % 5 == 0:
        n //= 5
        v += 1
    return v


def frac_5adic(fr, Rd):
    """Fraction -> (v, unit mod 5^Rd), unit not divisible by 5."""
    if fr == 0:
        return INF, 0
    num, den = fr.numerator, fr.denominator
    vn, vd = v5_int(num), v5_int(den)
    mod = 5 ** Rd
    un = (num // 5 ** vn) % mod if vn < 200 else \
        (num % 5 ** (Rd + vn)) // 5 ** vn
    ud = (den // 5 ** vd) % mod if vd < 200 else \
        (den % 5 ** (Rd + vd)) // 5 ** vd
    return vn - vd, un * pow(ud, -1, mod) % mod


def sqrt_minus1(s0, Rd):
    """t mod 5^Rd, t^2 = -1, t = s0 mod 5 (Hensel)."""
    t, prec = s0, 1
    while prec < Rd:
        prec2 = min(2 * prec, Rd)
        mod = 5 ** prec2
        # Newton: t' = t - (t^2+1)/(2t)
        t = (t - (t * t + 1) * pow(2 * t, -1, mod)) % mod
        prec = prec2
    assert (t * t + 1) % 5 ** Rd == 0
    return t


def embed_coeff(c, t, Rd):
    """c=(a,b) gaussian rational -> (v, unit mod 5^{Rd'}) for a + b*t in
    Q_5.  Rd' may shrink if cancellation occurs; v is exact unless the
    sum vanishes mod 5^Rd, in which case v >= vmin + Rd is returned as
    (vmin+Rd, 0) flagging 'at least'."""
    a, b = c
    va, ua = frac_5adic(a, Rd)
    vb, ub = frac_5adic(b, Rd)
    mod = 5 ** Rd
    ub = ub * (t % mod) % mod
    vmin = min(va, vb)
    if vmin >= INF:
        return INF, 0
    s = 0
    if va - vmin < Rd:
        s += ua * 5 ** (va - vmin)
    if vb - vmin < Rd:
        s += ub * 5 ** (vb - vmin)
    s %= mod
    if s == 0:
        return vmin + Rd, 0          # v >= vmin+Rd, unit unknown
    vs = v5_int(s)
    return vmin + vs, (s // 5 ** vs) % 5 ** (Rd - vs)


def taylor_G(F, alpha, m, Aeff, ring):
    """G_j = F^{(j)}(alpha)/j! for j=0..m.
    ring='scalar': F[k] int mod 5^Aeff, alpha int.
    ring='theta': F[k] int, alpha=theta, phi=(p0,p1) passed via alpha
        as tuple ('theta', p0, p1); G_j = (u, v) meaning u + v*theta.
    ring='tau': F[k] = (a0,a1,a2) mod 5^Aeff (tau^3=5), alpha int;
        G_j = (a0,a1,a2).
    Returns list of G_j (each known mod 5^{Aeff-v5(j!)})."""
    mod = 5 ** Aeff
    N = len(F) - 1
    D = list(F)                       # D[k] = F[k] * fall(k, j)
    out = []
    fact_v, fact_u = 0, 1             # j! = 5^fact_v * fact_u
    for j in range(m + 1):
        if j > 0:
            # D[k] *= (k-j+1); j! update
            for k in range(j, N + 1):
                if D[k]:
                    D[k] = D[k] * (k - j + 1) % mod if ring != 'tau' \
                        else tuple(x * (k - j + 1) % mod for x in D[k])
            fv = v5_int(j)
            fact_v += fv
            fact_u = fact_u * (j // 5 ** fv) % mod
        # Horner evaluate sum_k D[k] alpha^{k-j}  (k>=j)
        if ring == 'scalar':
            acc = 0
            for k in range(N, j - 1, -1):
                acc = (acc * alpha + D[k]) % mod
            val = acc
        elif ring == 'theta':
            _, p0, p1 = alpha
            au, av = 0, 0
            for k in range(N, j - 1, -1):
                # acc *= theta: (au+av*th)*th = -av*p0 + (au-av*p1) th
                au, av = (-av * p0) % mod, (au - av * p1) % mod
                au = (au + D[k]) % mod
            val = (au, av)
        else:                         # tau, alpha integer scalar
            a0 = a1 = a2 = 0
            for k in range(N, j - 1, -1):
                a0 = (a0 * alpha + D[k][0]) % mod
                a1 = (a1 * alpha + D[k][1]) % mod
                a2 = (a2 * alpha + D[k][2]) % mod
            val = (a0, a1, a2)
        # divide by j!
        inv_u = pow(fact_u, -1, mod)
        pw = 5 ** fact_v
        if ring == 'scalar':
            assert val % pw == 0, (j, val, fact_v)
            out.append((val // pw) * inv_u % (mod // pw))
        else:
            comps = []
            for x in val:
                assert x % pw == 0, (j, val, fact_v)
                comps.append((x // pw) * inv_u % (mod // pw))
            out.append(tuple(comps))
    return out


def valuation_G(g, ring, A):
    """(v, unit residue) with v exact if v < A; unit in F_5 as int, or
    F_25 as (u,v) for theta ring, F_5 for tau ring (v in tau units)."""
    if ring == 'scalar':
        v = v5_int(g)
        if v >= A:
            return None, None
        return v, (g // 5 ** v) % 5
    if ring == 'theta':
        v = min(v5_int(g[0]), v5_int(g[1]))
        if v >= A:
            return None, None
        return v, ((g[0] // 5 ** v) % 5, (g[1] // 5 ** v) % 5)
    # tau: v' = min_i i + 3 v5(a_i)
    cand = [(i + 3 * v5_int(g[i]), i) for i in range(3)]
    v, i = min(cand)
    if v >= 3 * A:
        return None, None
    return v, (g[i] // 5 ** v5_int(g[i])) % 5


def hull_segments(pts):
    """pts: [(j, v)] v may be None meaning >= bound (treated as +inf
    for hull shape; caller certifies).  Returns segments
    (j1, j2, slope Fraction) of lower hull from first to last point."""
    hull = []
    for j, v in pts:
        if v is None:
            continue
        p = (j, Fraction(v))
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    return [(hull[i][0], hull[i + 1][0],
             Fraction(hull[i + 1][1] - hull[i][1],
                      hull[i + 1][0] - hull[i][0]))
            for i in range(len(hull) - 1)], hull


def residual_of_segment(pts_units, j1, j2, slope):
    """Residual polynomial coeffs (residue-field elements as (a,0) or
    (a,b) pairs) along segment; step = denominator of slope."""
    d = slope.denominator
    assert (j2 - j1) % d == 0
    res = []
    for t in range((j2 - j1) // d + 1):
        j = j1 + t * d
        v, unit = pts_units[j]
        line_v = pts_units[j1][0] + slope * (j - j1)
        if v is None or v > line_v:
            res.append(ZERO)
        else:
            assert v == line_v, (j, v, line_v)
            res.append(unit if isinstance(unit, tuple) else (unit, 0))
    return res, d


def analyze_cluster(coeffs, emb, seg, phi, m, s0, A):
    length, slope, x1, y1 = seg
    d = slope.denominator
    r = -slope
    C = y1 + r * x1
    Aeff = A + 70
    mod = 5 ** Aeff
    N = len(coeffs) - 1
    # Build F coefficients
    if d == 1:
        F = [0] * (N + 1)
        for k in range(N + 1):
            v, unit = emb[k]
            vF = v + r * k - C
            assert vF.denominator == 1 and vF >= 0, (k, v, vF)
            vF = int(vF)
            if vF < Aeff:
                assert unit != 0 or vF >= A, (k, v, unit)
                F[k] = (5 ** vF * unit) % mod
        # F mod 5 residual check
        Fmod = [(F[k] % 5, 0) for k in range(N + 1)]
        # strip z^{x1}: R'(z) = F(z)/z^{x1} mod 5, degree length
        Rp = ptr(Fmod[x1:x1 + length + 1])
        assert len(Rp) - 1 == length, (len(Rp) - 1, length)
        facs = factor_full(Rp)
        return F, facs, r, C
    elif d == 3:
        F = [(0, 0, 0)] * (N + 1)
        for k in range(N + 1):
            v, unit = emb[k]
            e = 3 * (v + r * k - C)
            assert e.denominator == 1 and e >= 0, (k, v, e)
            e = int(e)
            if e < 3 * Aeff:
                comp = [0, 0, 0]
                comp[e % 3] = (unit * 5 ** (e // 3)) % mod
                F[k] = tuple(comp)
        # R'(y): k = x1 + 3j, unit part of F[k] (e=0 there)
        Rp = []
        for j in range(length // 3 + 1):
            k = x1 + 3 * j
            v, unit = emb[k]
            e = 3 * (v + r * k - C)
            Rp.append((unit % 5, 0) if e == 0 else ZERO)
        Rp = ptr(Rp)
        assert len(Rp) - 1 == length // 3, (len(Rp) - 1, length)
        facs = factor_full(Rp)
        return F, facs, r, C
    else:
        raise ValueError(f'd={d} not implemented')


def cluster_stage(coeffs, emb, seg, s0, A, label):
    length, slope, x1, y1 = seg
    d = slope.denominator
    # first build F once (phi/m dummy) to get R' factorization
    F, facs, r, C = analyze_cluster(coeffs, emb, seg, None, None, s0, A)
    print(f'  seg len={length} slope={slope} d={d} x1={x1} '
          f'Rprime facs={[(pdeg(f), m, [c[0] for c in f]) for f, m in facs]}')
    Aeff = A + 70
    for phi, m in facs:
        if m < 25:
            continue
        delta = pdeg(phi)
        print(f'  cluster delta={delta} m={m} phi={[c[0] for c in phi]} '
              f'size={d * delta * m}')
        if d == 1 and delta == 1:
            alpha = (-phi[0][0] * pow(phi[1][0], -1, 5)) % 5
            G = taylor_G(F, alpha, m, Aeff, 'scalar')
            ring = 'scalar'
            print(f'    alpha={alpha}')
        elif d == 1 and delta == 2:
            # phi monic: theta^2 + p1 theta + p0
            assert phi[2][0] == 1
            p0, p1 = phi[0][0], phi[1][0]
            G = taylor_G(F, ('theta', p0, p1), m, Aeff, 'theta')
            ring = 'theta'
            print(f'    theta: theta^2+{p1}theta+{p0}=0')
        elif d == 3 and delta == 1:
            alpha_y = (-phi[0][0] * pow(phi[1][0], -1, 5)) % 5
            alpha = [a for a in range(5) if a ** 3 % 5 == alpha_y][0]
            G = taylor_G(F, alpha, m, Aeff, 'tau')
            ring = 'tau'
            print(f'    alpha_y={alpha_y} alpha0={alpha}')
        else:
            print(f'    SKIP d={d} delta={delta} not implemented')
            continue
        pts_units = [valuation_G(G[j], ring, A) for j in range(m + 1)]
        print(f'    v(G_0..G_m)={[p[0] for p in pts_units]}')
        assert pts_units[m][0] == 0, 'G_m not a unit: cluster m wrong?'
        segs, hull = hull_segments([(j, pts_units[j][0])
                                     for j in range(m + 1)])
        print(f'    hull vertices={hull}')
        # certification: points with unknown valuation (>= A, resp.
        # >= 3A in tau units) must lie strictly above the hull line,
        # else A is too small to certify the hull.
        bound = 3 * A if ring == 'tau' else A
        for j1, j2, sl in segs:
            for j in range(j1, j2 + 1):
                line_v = pts_units[j1][0] + sl * (j - j1)
                if pts_units[j][0] is None:
                    assert line_v < bound, \
                        f'A too small at j={j}: line {line_v} >= {bound}'
        verdicts = []
        for j1, j2, sl in segs:
            assert sl < 0, (j1, j2, sl)
            res, denom = residual_of_segment(pts_units, j1, j2, sl)
            # residual factorization over F_5 (scalar/tau) or F_25
            if ring == 'theta':
                # factor over F_25 = F_5[theta]/(phi): use generic
                # separability + factor degrees via newton_big routines
                # with p=5, q=25 (coeffs (a,b) = a+bI representation is
                # NOT theta basis; convert: theta satisfies
                # theta^2+p1 theta+p0=0.  Use brute force roots /
                # gcd separability only, plus factor degrees by
                # distinct-degree with Frobenius in theta basis.)
                facs2 = factor_f25(res, phi)
            else:
                facs2 = factor_full(res)
            sep = all(mm == 1 for _, mm in facs2)
            wild5 = 1
            dd = denom
            while dd % 5 == 0:
                dd //= 5
                wild5 *= 5
            print(f'    next-seg j={j1}..{j2} slope={sl} denom={denom} '
                  f'wild5_from_denom={wild5} residual_deg={len(res)-1} '
                  f'facs={[(pdeg(f), mm) for f, mm in facs2]} '
                  f'separable={sep}')
            if wild5 >= 25:
                verdicts.append('ORBIT>=25')
            elif sep:
                verdicts.append(f'orbit={wild5}')
            else:
                verdicts.append('UNDECIDED(inseparable residual)')
        print(f'    => cluster verdict: {verdicts}')


def factor_f25(res, phi):
    """Factor polynomial over F_25 = F_5[theta]/(theta^2+p1 theta+p0).
    res coeffs are (a,b) = a + b*theta.  Returns [(factor, m)] with
    factor coeffs in same representation.  Brute-force / generic
    algorithm with explicit F_25 arithmetic (degrees here <= 50)."""
    p0, p1 = phi[0][0], phi[1][0]

    def add(x, y): return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)
    def sub(x, y): return ((x[0] - y[0]) % 5, (x[1] - y[1]) % 5)
    def mul(x, y):
        # (a+b th)(c+d th) = ac + (ad+bc) th + bd th^2
        # th^2 = -p0 - p1 th
        return ((x[0] * y[0] - x[1] * y[1] * p0) % 5,
                (x[0] * y[1] + x[1] * y[0] - x[1] * y[1] * p1) % 5)
    def inv(x):
        # norm: (a+b th)(a' + b' th); conjugate root th' = -p1-th
        # (a+b th)((a-b p1) - b th) = a(a-bp1) + b^2 p0  (check sign
        # via brute force below instead)
        for u in range(5):
            for v in range(5):
                if mul(x, (u, v)) == (1, 0):
                    return (u, v)
        raise ZeroDivisionError(x)

    Z, O = (0, 0), (1, 0)

    def trim(a):
        a = list(a)
        while a and a[-1] == Z:
            a.pop()
        return a

    def pmod25(a, b):
        a = trim(a)
        binv = inv(b[-1])
        while len(a) >= len(b) and a:
            k = len(a) - len(b)
            c = mul(a[-1], binv)
            for j in range(len(b)):
                a[k + j] = sub(a[k + j], mul(c, b[j]))
            a = trim(a)
        return a

    def pdiv25(a, b):
        a = trim(a)
        q = [Z] * max(0, len(a) - len(b) + 1)
        binv = inv(b[-1])
        while len(a) >= len(b) and a:
            k = len(a) - len(b)
            c = mul(a[-1], binv)
            q[k] = c
            for j in range(len(b)):
                a[k + j] = sub(a[k + j], mul(c, b[j]))
            a = trim(a)
        assert not a
        return trim(q)

    def pgcd25(a, b):
        a, b = trim(a), trim(b)
        while b:
            a, b = b, pmod25(a, b)
        if a:
            iv = inv(a[-1])
            a = [mul(c, iv) for c in a]
        return a

    def pmulmod25(a, b, mod):
        out = [Z] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] = add(out[i + j], mul(x, y))
        return pmod25(out, mod)

    def ppowmod25(a, e, mod):
        r = [O]
        while e:
            if e & 1:
                r = pmulmod25(r, a, mod)
            a = pmulmod25(a, a, mod)
            e >>= 1
        return r

    def pderiv25(a):
        return trim([((i % 5) * a[i][0] % 5, (i % 5) * a[i][1] % 5)
                     for i in range(1, len(a))])

    def monic25(a):
        iv = inv(a[-1])
        return [mul(c, iv) for c in trim(a)]

    # squarefree kernel via gcd with derivative + p-th root (Frobenius
    # on F_25: (a+b th)^5 = a + b th^5; th^5 = conjugate = -p1 - th)
    def frob(x):
        # x^5
        return mul(mul(mul(mul(x, x), x), x), x)

    def pth_root25(a):
        out = []
        for i, c in enumerate(a):
            if i % 5 == 0:
                # inverse Frobenius = Frobenius (order 2)
                out.append(frob(c))
            else:
                assert c == Z
        return trim(out)

    def sqfree_kernel(a):
        a = monic25(a)
        if len(a) <= 1:
            return a
        d = pderiv25(a)
        if not d:
            return sqfree_kernel(pth_root25(a))
        g = pgcd25(a, d)
        w = pdiv25(a, g)
        gg = g
        while True:
            h = pgcd25(gg, w)
            if len(h) <= 1:
                break
            gg = pdiv25(gg, h)
        if len(gg) <= 1:
            return w
        rest = sqfree_kernel(gg)
        h = pgcd25(rest, w)
        if len(h) > 1:
            rest = pdiv25(rest, h)
        # multiply w*rest
        out = [Z] * (len(w) + len(rest) - 1)
        for i, x in enumerate(w):
            for j, y in enumerate(rest):
                out[i + j] = add(out[i + j], mul(x, y))
        return monic25(out)

    res = monic25(res)
    if len(res) <= 1:
        return []
    kern = sqfree_kernel(res)
    # distinct-degree factorization, q=25
    facs, rem, h, d = [], kern, [Z, O], 1
    xpoly = [Z, O]
    while len(rem) - 1 >= 2 * d:
        h = ppowmod25(h, 25, rem)
        g = pgcd25(rem, [sub(h[i] if i < len(h) else Z,
                             xpoly[i] if i < len(xpoly) else Z)
                         for i in range(max(len(h), len(xpoly)))])
        if len(g) > 1:
            # equal-degree split by brute force roots if d=1, else
            # Cantor-Zassenhaus with random polys
            facs += edf25(g, d, add, sub, mul, inv, pmod25, pdiv25,
                          pgcd25, ppowmod25, trim, Z, O)
            rem = pdiv25(rem, g)
            h = pmod25(h, rem) if len(rem) > 1 else h
        d += 1
    if len(rem) > 1:
        facs.append(rem)
    out = []
    r = res
    for f in facs:
        m = 0
        while not pmod25(r, f):
            r, m = pdiv25(r, f), m + 1
        assert m >= 1
        out.append((f, m))
    assert len(r) <= 1
    return out


def edf25(a, d, add, sub, mul, inv, pmod25, pdiv25, pgcd25, ppowmod25,
          trim, Z, O):
    if len(a) - 1 == d:
        return [a]
    rng = random.Random(20261222)
    n = len(a) - 1
    while True:
        cand = trim([(rng.randrange(5), rng.randrange(5))
                     for _ in range(n)])
        if len(cand) < 1:
            continue
        g = pgcd25(a, cand)
        if 0 < len(g) - 1 < n:
            return (edf25(g, d, add, sub, mul, inv, pmod25, pdiv25,
                          pgcd25, ppowmod25, trim, Z, O)
                    + edf25(pdiv25(a, g), d, add, sub, mul, inv, pmod25,
                            pdiv25, pgcd25, ppowmod25, trim, Z, O))
        # q=25 odd: cand^{(q^d-1)/2} - 1
        b = ppowmod25(cand, (25 ** d - 1) // 2, a)
        b = trim([sub(b[0], O)] + list(b[1:])) if b else [sub(Z, O)]
        g = pgcd25(a, b)
        if 0 < len(g) - 1 < n:
            return (edf25(g, d, add, sub, mul, inv, pmod25, pdiv25,
                          pgcd25, ppowmod25, trim, Z, O)
                    + edf25(pdiv25(a, g), d, add, sub, mul, inv, pmod25,
                            pdiv25, pgcd25, ppowmod25, trim, Z, O))


def main():
    polyfile, label = sys.argv[1], sys.argv[2]
    A = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    coeffs = parse_poly(open(polyfile).read())
    print(f'== {label} deg={len(coeffs)-1} A={A}')
    Rd = A + 90
    for s0, prime in [(2, (2, -1)), (3, (2, 1))]:
        print(f' pi={prime} s0={s0}')
        t = sqrt_minus1(s0, Rd)
        emb = [embed_coeff(c, t, Rd) for c in coeffs]
        segs = newton(coeffs, 5, prime)
        print(f'  segments={[(ln, str(sl)) for ln, sl, _, _ in segs]}')
        for seg in segs:
            length, slope, x1, y1 = seg
            res, d = segment_residual(coeffs, 5, prime, seg)
            facs = factor_full(res)
            if any(m >= 25 for _, m in facs):
                cluster_stage(coeffs, emb, seg, s0, A, label)


if __name__ == '__main__':
    main()
