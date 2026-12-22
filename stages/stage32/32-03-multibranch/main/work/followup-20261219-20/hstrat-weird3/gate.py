#!/usr/bin/env python3
"""Weird combos round 2 gates G1-G3. Criteria pre-registered in prereg.md.
Existing 18 U elimination polynomials only. Cloud, exact/modular arithmetic.
"""
import itertools, os
from fractions import Fraction
import sympy as sp

s = sp.symbols('s')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FILES = {
    Fraction(-1): 'hstrat-methods/m3_Um1', Fraction(2): 'hstrat-methods/m3_U2',
    Fraction(3): 'hstrat-methods/m3_U3', Fraction(-2): 'hstrat-methods/m3_Um2',
    Fraction(5): 'hstrat-methods/m3_U5', Fraction(-3): 'hstrat-methods/m3_Um3',
    Fraction(1, 2): 'hstrat-methods/m3_U1_2', Fraction(4): 'hstrat-methods/m3_U4',
    Fraction(9): 'hstrat-weird/m3_U9', Fraction(1, 4): 'hstrat-weird/m3_U1_4',
    Fraction(6): 'hstrat-weird/m3_U6', Fraction(7): 'hstrat-weird/m3_U7',
    Fraction(8): 'hstrat-weird/m3_U8', Fraction(10): 'hstrat-weird/m3_U10',
    Fraction(11): 'hstrat-weird/m3_U11', Fraction(12): 'hstrat-weird/m3_U12',
    Fraction(16): 'hstrat-weird/m3_U16', Fraction(19): 'hstrat-weird/m3_U19',
}

def largest_factor(U):
    txt = open(os.path.join(BASE, FILES[U] + '.ms.out')).read()
    poly = sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')].replace('^', '**'))
    fac = sp.factor_list(poly)[1]
    polys = [sp.Poly(f, s) for f, m in fac for _ in range(m)]
    return max(polys, key=lambda p: p.degree())

# ---------- G1: Mobius automorphism group of branch set {0,inf,+-1,+-sqrt(U)}
INF = sp.oo
def branch_set(U):
    r = sp.sqrt(sp.Rational(U.numerator, U.denominator))
    return [sp.Integer(0), INF, sp.Integer(1), sp.Integer(-1), r, -r]

def mobius_from_triples(src, dst):
    # map src[i]->dst[i], i=0,1,2; return (a,b,c,d) or None
    # solve using sympy linear equations in a,b,c,d with normalization via matrix
    rows = []
    for x, y in zip(src, dst):
        if x == INF and y == INF:
            rows.append([0, 1, 0, 0])          # b? (a x+b)/(c x+d): x=inf->a/c=inf => c=0
            rows[-1] = [0, 0, 1, 0]
        elif x == INF:
            rows.append([1, 0, -y, 0])         # a - y c = 0
        elif y == INF:
            rows.append([0, 0, x, 1])          # c x + d = 0
        else:
            rows.append([x, 1, -y * x, -y])    # a x + b - y(c x + d) = 0
    M = sp.Matrix(rows)
    ns = M.nullspace()
    if len(ns) != 1:
        return None
    v = ns[0]
    return tuple(sp.simplify(t) for t in v)

def apply_mobius(m, x):
    a, b, c, d = m
    if x == INF:
        return INF if sp.simplify(c) == 0 else sp.simplify(a / c)
    den = sp.simplify(c * x + d)
    if den == 0:
        return INF
    return sp.simplify((a * x + b) / den)

def eq_pt(x, y):
    if x == INF or y == INF:
        return x == INF and y == INF
    return sp.simplify(x - y) == 0

def maps_set_to(m, src, dst):
    used = [False] * len(dst)
    for x in src:
        y = apply_mobius(m, x)
        hit = None
        for i, z in enumerate(dst):
            if not used[i] and eq_pt(y, z):
                hit = i; break
        if hit is None:
            return False
        used[hit] = True
    return True

def aut_order(U):
    S = branch_set(U)
    src = S[:3]  # 0, inf, 1
    count = 0
    for dst in itertools.permutations(S, 3):
        m = mobius_from_triples(src, list(dst))
        if m is not None and maps_set_to(m, S, S):
            count += 1
    return count

def equivalent(U1, U2):
    S1, S2 = branch_set(U1), branch_set(U2)
    src = S1[:3]
    for dst in itertools.permutations(S2, 3):
        m = mobius_from_triples(src, list(dst))
        if m is not None and maps_set_to(m, S1, S2):
            return True
    return False

print('=== G1 branch-set Mobius automorphism orders ===')
for U in [Fraction(-1), Fraction(2), Fraction(-3), Fraction(3), Fraction(4),
          Fraction(9), Fraction(1, 4), Fraction(16), Fraction(19), Fraction(5)]:
    print('U=%s |Aut|=%d' % (U, aut_order(U)))
print('equivalent S_2 ~ S_{1/2} (positive control):', equivalent(Fraction(2), Fraction(1, 2)))
print('equivalent S_9 ~ S_{1/4} (T(9)=1/4):', equivalent(Fraction(9), Fraction(1, 4)))
print('equivalent S_-3 ~ S_3:', equivalent(Fraction(-3), Fraction(3)))
print('equivalent S_4 ~ S_{1/4} (inverse pair):', equivalent(Fraction(4), Fraction(1, 4)))

# ---------- G2: affine symmetry of root set of largest factor, mod primes
def coeffs_mod(poly, ell):
    # monic coefficients (Fraction) reduced mod ell; None if denom divisible by ell
    lc = poly.LC()
    out = []
    for c in poly.all_coeffs():
        q = sp.Rational(c) / sp.Rational(lc)
        if q.q % ell == 0:
            return None
        out.append((int(q.p) % ell) * pow(int(q.q) % ell, -1, ell) % ell)
    return out  # degree n down to 0, monic

def shift_coeffs_mod(coeffs, a, ell):
    # P(a+t) coefficients ascending in t; coeffs descending monic
    n = len(coeffs) - 1
    # synthetic: evaluate Taylor via repeated Horner
    asc = coeffs[::-1]
    res = []
    cur = asc[:]
    for k in range(n + 1):
        # value at a
        v = 0
        for c in reversed(cur):
            v = (v * a + c) % ell
        res.append(v)
        # divide cur by (x-a): quotient coeffs ascending
        if len(cur) > 1:
            quot = [0] * (len(cur) - 1)
            carry = 0
            for i in range(len(cur) - 1, 0, -1):
                carry = (cur[i] + carry) % ell
                quot[i - 1] = carry
                carry = carry * a % ell
            cur = quot
    return res  # res[k] = coeff of t^k

def symmetry_flags(U, ell):
    poly = largest_factor(U)
    n = poly.degree()
    coeffs = coeffs_mod(poly, ell)
    if coeffs is None:
        return None
    a = (-coeffs[1] * pow(n, -1, ell)) % ell  # mean of roots
    shifted = shift_coeffs_mod(coeffs, a, ell)
    flags = {}
    for order in (2, 3, 4):
        # P(a+wt)=w^n P(a+t): coeff of t^k must vanish unless k=n (mod order)
        flags['rot%d' % order] = all(shifted[k] == 0 for k in range(n + 1)
                                     if k % order != n % order)
    # inversion x -> c/x: a_{n-j} c^j = a_n a_j for all j (coeffs descending, a_0=1)
    a_ = coeffs
    if a_[n - 1] % ell != 0:
        c = a_[n] * a_[1] % ell * pow(a_[n - 1], -1, ell) % ell
        flags['inversion'] = all(a_[n - j] * pow(c, j, ell) % ell == a_[n] * a_[j] % ell
                                 for j in range(n + 1))
    else:
        flags['inversion'] = 'undetermined'
    return n, flags

print()
print('=== G2 root-set affine rotation symmetry (mod 1000003, 999983) ===')
for U in sorted(FILES, key=lambda u: (u == Fraction(-1), u)):
    row = []
    for ell in (1000003, 999983):
        r = symmetry_flags(U, ell)
        row.append(r)
    print('U=%s %s' % (U, row))

# ---------- G3: interpolation in U of monic 42-factor coefficients mod ell
print()
print('=== G3 interpolation in U (mod 1000003) ===')
ELL = 1000003
train = [Fraction(u) for u in [2, 3, -2, 5, -3, Fraction(1, 2), 4, 6, 7, 8, 9, 10]]
test = [Fraction(u) for u in [11, 12, 16, 19, Fraction(1, 4)]]
def coeff_vector(U):
    poly = largest_factor(U)
    assert poly.degree() == 42, (U, poly.degree())
    return coeffs_mod(poly, ELL)
data = {U: coeff_vector(U) for U in train + test}
print('coeff vectors None count:', sum(1 for v in data.values() if v is None))
def mod_frac(fr):
    return (fr.numerator % ELL) * pow(fr.denominator % ELL, -1, ELL) % ELL
xs_train = [mod_frac(u) for u in train]
xs_test = [mod_frac(u) for u in test]

def lagrange_eval(xs, ys, x):
    total = 0
    for i in range(len(xs)):
        num, den = 1, 1
        for j in range(len(xs)):
            if j != i:
                num = num * (x - xs[j]) % ELL
                den = den * (xs[i] - xs[j]) % ELL
        total = (total + ys[i] * num % ELL * pow(den, -1, ELL)) % ELL
    return total

def solve_mod(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] % ELL), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, ELL)
        M[col] = [v * inv % ELL for v in M[col]]
        for r in range(n):
            if r != col and M[r][col]:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % ELL for k in range(n + 1)]
    return [M[i][n] for i in range(n)]

# (a) polynomial degree<=11 ; (b) rational [5/6]: P(x)-y Q(x)=0, Q monic deg6
for name in ('poly11', 'rat5_6'):
    match = mismatch = 0
    first_bad = None
    for ci in range(43):
        ys = [data[u][ci] for u in train]
        if name == 'poly11':
            preds = [lagrange_eval(xs_train, ys, x) for x in xs_test]
        else:
            A, b = [], []
            for x, y in zip(xs_train, ys):
                row = [pow(x, k, ELL) for k in range(6)] + \
                      [(-y * pow(x, k, ELL)) % ELL for k in range(6)]
                A.append(row); b.append(y * pow(x, 6, ELL) % ELL)
            sol = solve_mod(A, b)
            if sol is None:
                preds = [None] * len(test)
            else:
                preds = []
                for x in xs_test:
                    num = sum(sol[k] * pow(x, k, ELL) for k in range(6)) % ELL
                    den = (pow(x, 6, ELL) + sum(sol[6 + k] * pow(x, k, ELL)
                           for k in range(6))) % ELL
                    preds.append(num * pow(den, -1, ELL) % ELL if den else None)
        for ti, u in enumerate(test):
            if preds[ti] == data[u][ci]:
                match += 1
            else:
                mismatch += 1
                if first_bad is None:
                    first_bad = (ci, str(u))
    print('%s: match=%d mismatch=%d first_bad(coeff_index,U)=%s'
          % (name, match, mismatch, first_bad))
