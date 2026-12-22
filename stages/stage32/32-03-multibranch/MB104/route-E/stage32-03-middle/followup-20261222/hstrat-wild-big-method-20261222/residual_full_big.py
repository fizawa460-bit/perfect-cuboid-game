#!/usr/bin/env python3
"""Full residual factorization (with multiplicities) + cluster bounds
for a big quotient polynomial, at l=2,3,5,7 over Q(i).

Why: newton_big.py prints only the squarefree-part factor degrees of
each Newton segment's residual polynomial R.  Lemma B feasibility and
the cheapest next measurement depend on the full factorization
R = prod phi_i^{m_i}:  the roots above phi_i form a cluster of size
d*delta_i*m_i (d = slope denominator, delta_i = deg phi_i), every
prime in the cluster has d | e and delta_i | f, hence e <= d*m_i and
the wild orbit size l^{v_l(e)} is bounded by the largest l-power
dividing some multiple of d that is <= d*m_i.  If m_i = l (prime),
the cluster is all-or-nothing for Fix(W): either one prime with
e = d*l, f = delta_i (Fix contribution 0) or every prime has
l not | e (Fix contribution = whole cluster).  See record-20261222.md.

Also prints, for l=5, the factorpadic representation threshold:
with the global scaling x = y/5^k of make_factorpadic_big.py, the
scaled coefficient at Newton-polygon vertex i has valuation
v_i + k*(N-i); reducing coefficients mod 5^prec zeroes every vertex
coefficient with valuation >= prec, so prec must exceed the maximum
vertex valuation before the representative polynomial even has the
same Newton polygon.  (Gate: 012333 threshold 284, prec640 worked;
022233-368 threshold 443, prec320 failed / prec640 worked.)

Factorization over the residue field (F_l, or F_{l^2} for inert l):
squarefree kernel with p-th root extraction, distinct-degree
factorization, Cantor-Zassenhaus equal-degree splitting; adapted
from ../hstrat-wild2-finish-20261222/residual_factor.py, with the
residual coefficients taken from ../hstrat-wild-big-20261222/
newton_big.py (segment_residual).  Polynomial files are read as
text data only (parse_big.parse_poly), never executed.

Usage: residual_full_big.py <polyfile> <label> [b1,b2,...]
  b list = block-size candidates, for the impossibility screen:
  if every cluster's max wild orbit <= b and b | N, then Lemma B at
  this l can never eliminate b (either a nontrivial orbit <= b
  exists, or W is trivial and Fix(W) = N is divisible by b).
"""
import os
import random
import sys
from fractions import Fraction
from math import ceil

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'hstrat-wild-big-20261222'))
from parse_big import parse_poly, newton          # noqa: E402
from newton_big import (segment_residual, ptr, pmod, pmulmod,  # noqa: E402
                        ppowmod, pgcd, pderiv, psub, pdiv_exact,
                        fmul, finv, ZERO, ONE)


# ---- polynomial arithmetic over residue field, coeffs (a,b) mod p
def pdeg(a):
    return len(ptr(a)) - 1


def pmul(a, b, p):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == ZERO:
            continue
        for j, y in enumerate(b):
            if y != ZERO:
                s = fmul(x, y, p)
                out[i + j] = ((out[i + j][0] + s[0]) % p,
                              (out[i + j][1] + s[1]) % p)
    return ptr(out)


def monic(a, p):
    a = ptr(a)
    if not a:
        return a
    inv = finv(a[-1], p)
    return [fmul(c, inv, p) for c in a]


def pth_root(a, p, quad):
    """a is a p-th power: coeffs at multiples of p, inverse Frobenius
    on coefficients (F_p: identity; F_{p^2}=F_p[i], p odd inert:
    (u+vi)^p = u-vi, so p-th root of c is its conjugate)."""
    out = []
    for i, c in enumerate(a):
        if i % p == 0:
            out.append((c[0] % p, (-c[1]) % p) if quad else c)
        else:
            assert c == ZERO, 'not a p-th power'
    return ptr(out)


def squarefree_kernel(a, p, quad):
    """Product of distinct irreducible factors of a."""
    a = monic(a, p)
    if pdeg(a) <= 0:
        return a
    d = pderiv(a, p)
    if not d:                       # a = b^p
        return squarefree_kernel(pth_root(a, p, quad), p, quad)
    g = pgcd(a, d, p)
    w = pdiv_exact(a, g, p)
    gg = g
    while True:                     # strip factors already in w
        h = pgcd(gg, w, p)
        if pdeg(h) <= 0:
            break
        gg = pdiv_exact(gg, h, p)
    if pdeg(gg) <= 0:
        return w
    rest = squarefree_kernel(gg, p, quad)
    h = pgcd(rest, w, p)
    if pdeg(h) > 0:
        rest = pdiv_exact(rest, h, p)
    return monic(pmul(w, rest, p), p)


def ddf(a, p, q):
    """a squarefree -> [(degree, product of irreducibles of that degree)]"""
    out, rem, x = [], a, [ZERO, ONE]
    h, d = x[:], 1
    while pdeg(rem) >= 2 * d:
        h = ppowmod(h, q, rem, p)
        g = pgcd(rem, psub(h, x, p), p)
        if pdeg(g) > 0:
            out.append((d, g))
            rem = pdiv_exact(rem, g, p)
            h = pmod(h, rem, p) if pdeg(rem) > 0 else h
        d += 1
    if pdeg(rem) > 0:
        out.append((pdeg(rem), rem))
    return out


def edf(a, d, p, q, quad, rng):
    """a = product of distinct irreducibles, all of degree d."""
    if pdeg(a) == d:
        return [a]
    n = pdeg(a)
    while True:
        cand = ptr([(rng.randrange(p), rng.randrange(p) if quad else 0)
                    for _ in range(n)])
        if pdeg(cand) < 1:
            continue
        g = pgcd(a, cand, p)
        if 0 < pdeg(g) < n:
            return (edf(g, d, p, q, quad, rng)
                    + edf(pdiv_exact(a, g, p), d, p, q, quad, rng))
        if q % 2 == 1:
            b = psub(ppowmod(cand, (q ** d - 1) // 2, a, p), [ONE], p)
        else:                       # q=2: trace map
            b, t = cand[:], cand[:]
            for _ in range(d - 1):
                t = ppowmod(t, q, a, p)
                m = max(len(b), len(t))
                b = ptr([(((b[i] if i < len(b) else ZERO)[0]
                           + (t[i] if i < len(t) else ZERO)[0]) % p,
                          ((b[i] if i < len(b) else ZERO)[1]
                           + (t[i] if i < len(t) else ZERO)[1]) % p)
                         for i in range(m)])
        g = pgcd(a, b, p)
        if 0 < pdeg(g) < n:
            return (edf(g, d, p, q, quad, rng)
                    + edf(pdiv_exact(a, g, p), d, p, q, quad, rng))


def factor_residual(res, p, q, quad):
    """Sorted [(irreducible degree delta, multiplicity m)]."""
    res = monic(res, p)
    if pdeg(res) <= 0:
        return []
    rng = random.Random(20261222)
    kern = squarefree_kernel(res, p, quad)
    facs = []
    for d, chunk in ddf(kern, p, q):
        facs += edf(chunk, d, p, q, quad, rng)
    out, rem = [], res
    for f in facs:
        m = 0
        while not pmod(rem, f, p):
            rem, m = pdiv_exact(rem, f, p), m + 1
        assert m >= 1
        out.append((pdeg(f), m))
    assert pdeg(rem) == 0, (pdeg(rem), out)
    return sorted(out)


def max_wild_orbit(l, d, m):
    """Largest l^{v_l(e)} over e with d | e, e <= d*m (e>=d)."""
    best = 1
    e = d
    while e <= d * m:
        w, t = 1, e
        while t % l == 0:
            t //= l
            w *= l
        best = max(best, w)
        e += d
    return best


def analyze(coeffs, label, bs):
    n = len(coeffs) - 1
    print(f'== {label} deg={n} b_candidates={bs}')
    cases = [(2, (1, 1), 2, False), (3, (3, 0), 9, True),
             (5, (2, -1), 5, False), (5, (2, 1), 5, False),
             (7, (7, 0), 49, True)]
    for l, prime, q, quad in cases:
        segs = newton(coeffs, l, prime if l == 5 else None)
        print(f' l={l} prime={prime} segments='
              f'{[(ln, str(sl)) for ln, sl, _, _ in segs]}')
        fix_known, clusters = 0, []
        for seg in segs:
            length, slope, x1, y1 = seg
            res, d = segment_residual(coeffs, l, prime, seg)
            fac = factor_residual(res, l, q, quad)
            assert sum(delta * m for delta, m in fac) == length // d, \
                (seg, fac)
            desc = []
            for delta, m in fac:
                size = d * delta * m
                wmax = max_wild_orbit(l, d, m)
                clusters.append((size, wmax))
                desc.append(f'(delta={delta},m={m},cluster={size},'
                            f'e<={d * m},wild<={wmax})')
            # separable residual (all m=1): e=d exactly for every prime
            if all(m == 1 for _, m in fac):
                w = max_wild_orbit(l, d, 1)
                if w == 1:
                    fix_known += length
            print(f'   seg len={length} slope={slope} d={d} '
                  f'Rfac={fac} ' + ' '.join(desc))
        wmax_all = max((w for _, w in clusters), default=1)
        print(f'   -> Fix(W) known>={fix_known}, '
              f'max possible nontrivial wild orbit<={wmax_all}')
        for b in bs:
            if wmax_all <= b and n % b == 0:
                print(f'   -> b={b}: Lemma B at l={l} IMPOSSIBLE '
                      f'(max wild orbit {wmax_all} <= b and b | N={n})')
        if l == 5:
            # factorpadic representation threshold (see docstring);
            # monic normalization shifts all valuations by -v(lead),
            # and the top vertex is the leading coefficient.
            k = max(0, ceil(max(sl for _, sl, _, _ in segs)))
            ytop = segs[-1][3] + segs[-1][0] * segs[-1][1]
            verts = []
            for length, slope, x1, y1 in segs:
                for x, y in [(x1, y1), (x1 + length, y1 + length * slope)]:
                    verts.append((x, y - ytop + k * (n - x)))
            thr = max(v for _, v in verts)
            print(f'   -> factorpadic k={k}, scaled vertex valuations '
                  f'{[(x, str(v)) for x, v in verts]}, '
                  f'representation threshold prec>{thr}')


if __name__ == '__main__':
    coeffs = parse_poly(open(sys.argv[1]).read())
    label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
    bs = ([int(v) for v in sys.argv[3].split(',')]
          if len(sys.argv) > 3 else [])
    analyze(coeffs, label, bs)
