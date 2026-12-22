#!/usr/bin/env python3
"""221111 (p=5) 32+32 blocks: direct count in the leg quotient ring.

Legs: f = x*N^2/D^2, N=x^2+a1*x+a0, D=x^2+b1*x+b0, critical values
mu4 (type 221111).  Equations eqs.txt and saturation factor Delta are
from hstrat-q21 (record 2026-12-18); the saturated Groebner basis mod
a prime ell=1 mod 4 is recomputed here with Singular (sat + groebner,
dp order a1>a0>b1>b0), giving the 240-dimensional leg algebra A/F_ell.

Sigma (type-preserving base symmetries, dihedral of order 8) acts by
postcomposition + source renormalisation to standard form:
  rho: w -> i*w   : (a1,a0,b1,b0) -> (i*a1,-a0,i*b1,-b0)
  iota: w -> 1/w  : c=r^2, r=b0/a0,
        (a1,a0,b1,b0) -> (b1*b0/a0^2, b0^3/a0^4, a1*b0^2/a0^3, b0^4/a0^5)
(neg = rho^2: a0 unchanged, so a0 identifies neg pairs; iota sends
a0 -> r^3/a0, matching the record.)  Traces of these operators on A
are fixed-point counts (A etale, gated by a separable primitive
element of degree 240).  Fixed loci are quotient algebras
A/(var - sigma(var)); dimensions are fixed-point counts, and the
minimal polynomial of a0 there counts distinct a0 values.  Factor
degrees of a separating element's minimal polynomial over F_ell are
Frobenius cycle lengths at the prime above ell with i -> emb.
"""
import re, subprocess, sys, itertools
import numpy as np
import sympy as sp

ELL = int(sys.argv[1]) if len(sys.argv) > 1 else 257
EMB = int(sys.argv[2]) if len(sys.argv) > 2 else 16
assert (EMB*EMB + 1) % ELL == 0
VARS = ['a1', 'a0', 'b1', 'b0']
Q21 = '/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes/hstrat-q21/'

# ---------- Groebner basis via Singular ----------
def get_gb(ell):
    eqs = open(Q21 + 'eqs.txt').read().strip().splitlines()
    S = "a0^2-a0*a1*b1-2*a0*b0+a0*b1^2+a1^2*b0-a1*b0*b1+b0^2"
    Delta = f"a0*b0*({S})*(a1^2-4*a0)*(b1^2-4*b0)"
    inp = ('LIB "elim.lib";\n'
           f'ring r={ell},(a1,a0,b1,b0),dp;\n'
           'ideal I=' + ','.join(eqs) + ';\n'
           f'poly D={Delta};\n'
           'list L=sat(I,D);\nideal J=L[1];\nJ=groebner(J);\n'
           'print(size(J));\nprint(vdim(J));\nJ;\nquit;\n')
    out = subprocess.run(['/home/hatch/workspace/bin/Singular', '-q'],
                         input=inp, capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stderr
    lines = out.stdout.strip().splitlines()
    size, vdim = int(lines[0]), int(lines[1])
    polys = []
    for ln in lines[2:]:
        m = re.match(r'J\[\d+\]=(.*)', ln)
        assert m, ln[:80]
        polys.append(parse_poly(m.group(1), ell))
    assert len(polys) == size
    print(f'ell={ell} emb_i={EMB} GB size={size} vdim={vdim}')
    assert vdim == 240
    return polys

def parse_poly(text, mod):
    """dict exp-tuple -> coeff mod `mod` (mod=None: integers)."""
    text = text.replace(' ', '').replace('-', '+-')
    out = {}
    for term in text.split('+'):
        if not term:
            continue
        coeff = 1
        ex = [0, 0, 0, 0]
        for part in term.split('*'):
            if part.startswith('-'):
                coeff *= -1
                part = part[1:]
            m = re.fullmatch(r'(a1|a0|b1|b0)(?:\^(\d+))?', part)
            if m:
                ex[VARS.index(m.group(1))] += int(m.group(2) or 1)
            else:
                coeff *= int(part)
        ex = tuple(ex)
        out[ex] = out.get(ex, 0) + coeff
    if mod:
        out = {e: c % mod for e, c in out.items() if c % mod}
    else:
        out = {e: c for e, c in out.items() if c}
    return out

GB = get_gb(ELL)
# leading term = first printed term; recover order by re-parsing raw order:
# parse_poly loses order, so recompute LT by degrevlex (dp, a1>a0>b1>b0)
def dp_key(ex):
    return (sum(ex), -ex[3], -ex[2], -ex[1], -ex[0])
GB_LT = []
for p in GB:
    lt = max(p.keys(), key=dp_key)
    assert p[lt] == 1, (lt, p[lt])
    GB_LT.append(lt)

# ---------- standard monomials and reduction ----------
std = []
for ex in itertools.product(range(13), repeat=4):
    if not any(all(ex[i] >= lt[i] for i in range(4)) for lt in GB_LT):
        std.append(ex)
std.sort(key=lambda e: (sum(e), e))
assert len(std) == 240, len(std)
std_index = {e: i for i, e in enumerate(std)}
print('standard monomials', len(std),
      'max exponents', [max(e[i] for e in std) for i in range(4)])

sys.setrecursionlimit(10000)
from functools import lru_cache

def reduce_monomial(exp):
    """coeff vector (tuple) of monomial exp in A."""
    return _red(exp)

@lru_cache(maxsize=None)
def _red(exp):
    if exp in std_index:
        v = np.zeros(240, dtype=np.int64); v[std_index[exp]] = 1
        return tuple(v.tolist())
    for p, lt in zip(GB, GB_LT):
        if all(exp[i] >= lt[i] for i in range(4)):
            q = tuple(exp[i] - lt[i] for i in range(4))
            v = np.zeros(240, dtype=np.int64)
            for e, c in p.items():
                if e == lt:
                    continue
                ne = tuple(q[i] + e[i] for i in range(4))
                v = (v - c * np.array(_red(ne), dtype=np.int64)) % ELL
            return tuple(v.tolist())
    raise AssertionError(f'irreducible non-standard monomial {exp}')

def vec_of_poly(p):
    v = np.zeros(240, dtype=np.int64)
    for e, c in p.items():
        v = (v + (c % ELL) * np.array(reduce_monomial(e), dtype=np.int64)) % ELL
    return v

def var_vec(i):
    e = [0, 0, 0, 0]; e[i] = 1
    return np.array(reduce_monomial(tuple(e)), dtype=np.int64)

CONST = np.zeros(240, dtype=np.int64); CONST[std_index[(0, 0, 0, 0)]] = 1

# multiplication matrices by variables, then by standard monomials
Mvar = []
for i in range(4):
    cols = []
    for e in std:
        ne = list(e); ne[i] += 1
        cols.append(np.array(reduce_monomial(tuple(ne)), dtype=np.int64))
    Mvar.append(np.array(cols, dtype=np.int64).T % ELL)
print('Mvar built; memoised monomial reductions', _red.cache_info().currsize)

def mm(A, B):
    """matrix product mod ELL via float64 BLAS (exact: entries < ELL,
    dot sums <= 240*ELL^2 << 2^53 for ELL <= 10009)."""
    return np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % ELL
Mvar_f = [m.astype(np.float64) for m in Mvar]


MonMat = [None] * 240
MonMat[std_index[(0, 0, 0, 0)]] = np.eye(240, dtype=np.int64)
for j, e in enumerate(std):
    if MonMat[j] is not None:
        continue
    for i in range(4):
        if e[i] > 0:
            pe = list(e); pe[i] -= 1; pe = tuple(pe)
            assert pe in std_index
            MonMat[j] = mm(Mvar[i], MonMat[std_index[pe]])
            break
MonMat = np.array(MonMat, dtype=np.int64)
print('MonMat built', MonMat.shape)
MonMat_f = MonMat.astype(np.float64)

def elem_mul(y, x):
    """product of elements y,x (coeff vectors) in A."""
    Ymat = np.rint(np.tensordot((y % ELL).astype(np.float64),
                                MonMat_f, axes=1)).astype(np.int64) % ELL
    return np.rint(Ymat.astype(np.float64) @ (x % ELL).astype(np.float64)).astype(np.int64) % ELL

def mult_matrix(y):
    return np.rint(np.tensordot((y % ELL).astype(np.float64),
                                MonMat_f, axes=1)).astype(np.int64) % ELL

# ---------- linear algebra mod ELL ----------
def rref(mat):
    """mat: list of row vectors. Returns (rows, pivots) reduced row echelon."""
    A = np.array([np.array(r, dtype=np.int64) % ELL for r in mat], dtype=np.int64)
    if A.size == 0:
        return [], []
    nrows, ncols = A.shape
    pivots = []
    r = 0
    for c in range(ncols):
        col = A[r:, c] % ELL
        nz = np.nonzero(col)[0]
        if len(nz) == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), -1, ELL)
        A[r] = (A[r] * inv) % ELL
        factors = A[:, c].copy()
        factors[r] = 0
        if factors.any():
            A = (A - np.outer(factors, A[r])) % ELL
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return [A[i] for i in range(r)], pivots

def solve(mat_cols, target):
    """solve sum c_j mat_cols[j] = target; return c or None."""
    n = len(target)
    aug = [np.concatenate([np.array([mat_cols[j][i] for j in range(len(mat_cols))],
                                     dtype=np.int64),
                           np.array([target[i]], dtype=np.int64)])
           for i in range(n)]
    rows, pivots = rref(aug)
    if len(mat_cols) in pivots:
        return None
    c = np.zeros(len(mat_cols), dtype=np.int64)
    for row, p in zip(rows, pivots):
        c[p] = row[len(mat_cols)]
    # verify
    chk = sum((int(c[j]) * mat_cols[j] for j in range(len(mat_cols))),
              np.zeros(n, dtype=np.int64)) % ELL
    assert np.array_equal(chk, target % ELL)
    return c

def factor_degrees(coeffs):
    x = sp.symbols('x')
    f = sum(int(c) * x**i for i, c in enumerate(coeffs))
    fac = sp.factor_list(f, modulus=ELL)[1]
    return sorted((sp.Poly(g, x).degree() for g, m in fac for _ in range(m)),
                  reverse=True)

def separable(coeffs):
    x = sp.symbols('x')
    f = sp.Poly(sum(int(c) * x**i for i, c in enumerate(coeffs)), x, modulus=ELL)
    return sp.gcd(f, f.diff()).degree() == 0

def berlekamp_massey(s):
    """minimal recurrence for sequence s over F_ELL; returns coeffs
    low->high of monic polynomial whose roots are the values present."""
    C = [1]
    B = [1]
    L = 0
    m = 1
    b = 1
    for n in range(len(s)):
        d = s[n] % ELL
        for i in range(1, L + 1):
            d = (d + C[i] * s[n - i]) % ELL
        if d == 0:
            m += 1
            continue
        T = C[:]
        coef = d * pow(b, -1, ELL) % ELL
        if len(C) < len(B) + m:
            C += [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % ELL
        if 2 * L <= n:
            L = n + 1 - L
            B = T
            b = d
            m = 1
        else:
            m += 1
    # C = [1, c1, ..., cL], recurrence s_n = -sum c_i s_{n-i};
    # polynomial x^L + c1 x^{L-1} + ... + cL
    coeffs = [C[L - i] if L - i < len(C) else 0 for i in range(L)] + [1]
    return L, coeffs

def minpoly_via_trace(mat, dim, one=None):
    """Minimal polynomial of element a (mat = multiplication by a) via
    Berlekamp-Massey on s_k = phi(a^k), phi a fixed pseudo-random
    functional; two functionals must agree.  Degree = number of
    distinct values of a (weights phi at points are generically
    nonzero; agreement of two functionals + separability gates it)."""
    if one is None:
        one = np.zeros(dim, dtype=np.int64); one[std_index[(0, 0, 0, 0)]] = 1
    mat_f = mat.astype(np.float64)
    results = []
    for seed in (12345, 67890, 24680):
        rng = np.random.default_rng(seed)
        phi = rng.integers(0, ELL, dim).astype(np.float64)
        v = one.astype(np.float64)
        s = []
        for _ in range(2 * dim + 2):
            s.append(int(np.rint(phi @ v)) % ELL)
            v = np.rint(mat_f @ v).astype(np.int64) % ELL
            v = v.astype(np.float64)
        results.append(berlekamp_massey(s))
    maxdeg = max(d for d, _ in results)
    best = [r for r in results if r[0] == maxdeg]
    assert all(r == best[0] for r in best), results
    return best[0]

# ---------- gates on A ----------
a1v, a0v, b1v, b0v = (var_vec(i) for i in range(4))
deg_a0, mp_a0 = minpoly_via_trace(Mvar[1], 240)
print(f'distinct a0 values in A: minpoly degree {deg_a0} separable {separable(mp_a0)}')
a0inv = solve([Mvar[1][:, j] for j in range(240)], CONST)
assert a0inv is not None
r_elem = (Mvar[3] @ a0inv) % ELL
deg_r, mp_r = minpoly_via_trace(mult_matrix(r_elem), 240)
print(f'distinct r=b0/a0 values in A: minpoly degree {deg_r} separable {separable(mp_r)}')

prim = None
for coeffs in [(1, 2, 3, 5), (1, 3, 7, 11), (2, 3, 5, 7), (1, 5, 11, 13)]:
    t = sum(c * var_vec(i) for i, c in enumerate(coeffs)) % ELL
    d, mp = minpoly_via_trace(mult_matrix(t), 240)
    print(f'primitive candidate {coeffs}: minpoly degree {d}')
    if d == 240:
        prim = (coeffs, t, mp)
        break
assert prim is not None
print(f'A etale gate: primitive element {prim[0]} degree 240 separable {separable(prim[2])}')

# ---------- Sigma operators ----------
# rho: diagonal
rho_diag = np.array([(pow(EMB, e[0], ELL) * pow(ELL-1, e[1], ELL)
                      * pow(EMB, e[2], ELL) * pow(ELL-1, e[3], ELL)) % ELL
                     for e in std], dtype=np.int64)
T_rho = np.diag(rho_diag) % ELL
# iota: substitution elements
a0inv2 = elem_mul(a0inv, a0inv)
a0inv3 = elem_mul(a0inv2, a0inv)
a0inv4 = elem_mul(a0inv2, a0inv2)
a0inv5 = elem_mul(a0inv4, a0inv)
b0sq = elem_mul(b0v, b0v)
sig_vars = [
    elem_mul(elem_mul(b1v, b0v), a0inv2),          # a1'
    elem_mul(elem_mul(b0sq, b0v), a0inv4),         # a0' = b0^3/a0^4
    elem_mul(elem_mul(a1v, b0sq), a0inv3),         # b1'
    elem_mul(elem_mul(b0sq, b0sq), a0inv5),        # b0'
]
# gate: sigma vars satisfy the leg equations and Delta(sigma vars) is a unit
eqs = [parse_poly(ln, ELL) for ln in open(Q21 + 'eqs.txt').read().strip().splitlines()]
def eval_poly(p, elems):
    powers = [[CONST.copy()] for _ in range(4)]
    maxe = [max(e[i] for e in p) for i in range(4)]
    for i in range(4):
        for _ in range(maxe[i]):
            powers[i].append(elem_mul(elems[i], powers[i][-1]))
    out = np.zeros(240, dtype=np.int64)
    for e, c in p.items():
        term = CONST.copy()
        for i in range(4):
            if e[i]:
                term = elem_mul(powers[i][e[i]], term)
        out = (out + c * term) % ELL
    return out
for idx, p in enumerate(eqs):
    val = eval_poly(p, sig_vars)
    print(f'iota gate: eq{idx}(sigma vars) = 0 ? {not val.any()}')
    assert not val.any()
S_poly = parse_poly("a0^2-a0*a1*b1-2*a0*b0+a0*b1^2+a1^2*b0-a1*b0*b1+b0^2", ELL)
def delta_elem(elems):
    a1e, a0e, b1e, b0e = elems
    out = elem_mul(a0e, b0e)
    out = elem_mul(out, eval_poly(S_poly, elems))
    out = elem_mul(out, (elem_mul(a1e, a1e) - 4 * a0e) % ELL)
    out = elem_mul(out, (elem_mul(b1e, b1e) - 4 * b0e) % ELL)
    return out
d_sig = delta_elem(sig_vars)
inv_test = solve([mult_matrix(d_sig)[:, j] for j in range(240)], CONST)
print(f'iota gate: Delta(sigma vars) is a unit ? {inv_test is not None}')
assert inv_test is not None

# T_iota columns by recursion on monomial degree
T_iota_cols = [None] * 240
T_iota_cols[std_index[(0, 0, 0, 0)]] = CONST.copy()
for j, e in enumerate(std):
    if T_iota_cols[j] is not None:
        continue
    for i in range(4):
        if e[i] > 0:
            pe = list(e); pe[i] -= 1; pe = tuple(pe)
            T_iota_cols[j] = elem_mul(sig_vars[i], T_iota_cols[std_index[pe]])
            break
T_iota = np.array(T_iota_cols, dtype=np.int64).T % ELL
print('T_iota built; T_iota^2=I ?', np.array_equal(mm(T_iota, T_iota),
                                                   np.eye(240, dtype=np.int64)))
assert np.array_equal(mm(T_iota, T_iota), np.eye(240, dtype=np.int64))
assert np.array_equal(np.linalg.matrix_power(T_rho, 4) % ELL,
                      np.eye(240, dtype=np.int64))

def trace(mat):
    return int(np.trace(mat) % ELL)

T_neg = mm(T_rho, T_rho)
ops = {'1': np.eye(240, dtype=np.int64), 'rho': T_rho, 'neg=rho^2': T_neg,
       'rho^3': mm(T_neg, T_rho), 'iota': T_iota}
for k in range(4):
    ops[f'rho^{k}*iota'] = mm(np.linalg.matrix_power(T_rho, k) % ELL, T_iota)
print('traces (= fixed leg counts mod ell):')
for name, mat in ops.items():
    print(f'  {name}: {trace(mat)}')

# reflections with Fix=40 are e1,e2
refl = {k: ops[f'rho^{k}*iota'] for k in range(4)}
e_keys = [k for k in range(4) if trace(refl[k]) == 40]
print('reflection keys with Fix=40:', e_keys)
assert len(e_keys) == 2
e1_key, e2_key = e_keys
T_e1, T_e2 = refl[e1_key], refl[e2_key]
# check e2 = neg o e1 (operator composition either order, they commute)
print('T_e2 == T_neg@T_e1 ?', np.array_equal(T_e2, mm(T_neg, T_e1)),
      ' T_e1@T_neg ?', np.array_equal(T_e2, mm(T_e1, T_neg)))

# ---------- fixed-locus quotient algebras ----------
def fixed_quotient(T_sig):
    """A/(var - sigma(var)); returns (dim, basis_idx, project, op_matrix_fn)"""
    sig_var_vecs = [T_sig[:, std_index[tuple(1 if i == k else 0 for i in range(4))]]
                    for k in range(4)]
    gens = [(var_vec(k) - sig_var_vecs[k]) % ELL for k in range(4)]
    rows = []
    for g in gens:
        for j in range(240):
            rows.append((MonMat[j] @ g) % ELL)
    rrows, pivots = rref(rows)
    basis_idx = [j for j in range(240) if j not in pivots]
    dim = len(basis_idx)
    def project(v):
        v = np.array(v, dtype=np.int64) % ELL
        for row, p in zip(rrows, pivots):
            if v[p] % ELL:
                v = (v - v[p] * row) % ELL
        return v[basis_idx] % ELL
    def op_matrix(mat):
        cols = []
        for j in basis_idx:
            cols.append(project(mat[:, j]))
        return np.array(cols, dtype=np.int64).T % ELL
    return dim, basis_idx, project, op_matrix

for name, T_sig in [('neg', T_neg), ('e1', T_e1), ('e2', T_e2)]:
    dim, basis_idx, project, op_matrix = fixed_quotient(T_sig)
    print(f'Fix({name}) quotient dim = {dim}')
    # distinct a0 values there: minpoly of mult-by-a0 from constant 1
    Ma0_q = op_matrix(Mvar[1])
    one_q = project(CONST)
    d_a0, mp = minpoly_via_trace(Ma0_q, dim, one_q)
    print(f'  distinct a0 values on Fix({name}): {d_a0} '
          f'separable {separable(mp)} factor degrees {factor_degrees(mp)}')
    if name in ('e1', 'e2'):
        # neg action on this fixed locus (neg commutes with e1/e2)
        Tneg_q = op_matrix(T_neg)
        print(f'  trace of neg on Fix({name}) algebra = {trace(Tneg_q)}')
        # Frobenius cycles: separating element t in quotient
        for coeffs in [(1, 2, 3, 5), (1, 3, 7, 11), (2, 3, 5, 7),
                       (1, 5, 11, 13), (3, 1, 4, 1), (1, 7, 3, 9)]:
            t_elem = sum(c * var_vec(i) for i, c in enumerate(coeffs)) % ELL
            Mt_q = op_matrix(mult_matrix(t_elem))
            d_t, mp_t = minpoly_via_trace(Mt_q, dim, one_q)
            if d_t == dim:
                print(f'  separating t {coeffs}: minpoly degree {d_t} '
                      f'separable {separable(mp_t)} '
                      f'Frobenius cycle lengths {factor_degrees(mp_t)}')
                break
        else:
            print('  no separating t found among candidates')

# Fix(Klein) = Fix(neg) cap Fix(e1): quotient by both sets of generators
def fixed_quotient2(T_a, T_b):
    rows = []
    for T_sig in (T_a, T_b):
        sig_var_vecs = [T_sig[:, std_index[tuple(1 if i == k else 0 for i in range(4))]]
                        for k in range(4)]
        for k in range(4):
            g = (var_vec(k) - sig_var_vecs[k]) % ELL
            for j in range(240):
                rows.append((MonMat[j] @ g) % ELL)
    rrows, pivots = rref(rows)
    return 240 - len(pivots)
print('Fix(neg and e1) quotient dim =', fixed_quotient2(T_neg, T_e1))
print('done')
