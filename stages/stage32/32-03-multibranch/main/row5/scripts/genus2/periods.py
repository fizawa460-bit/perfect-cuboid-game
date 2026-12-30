"""Genus-2 curve y^2 = prod (s - w_j) (6 finite points). Periods of forms P(s) ds / y over the
cycles lifting straight segments w_j -> w_k (period = 2 * integral). Then the complementary
elliptic factor of a given form om1 = (s - d) ds / y: periods of ds/y on the kernel of om1-periods.
numpy only; Gauss-Chebyshev in theta with continuity of sqrt(R)."""
import numpy as np, itertools
from fractions import Fraction

def seg_int(W, j, k, polys, N=4000):
    a, b = W[j], W[k]
    others = np.array([W[m] for m in range(len(W)) if m not in (j, k)])
    th = (np.arange(N) + 0.5) * np.pi / N
    s = (1 + np.cos(th[::-1])) / 2            # from 0 to 1
    t = a + (b - a) * s
    R = np.prod(t[:, None] - others[None, :], axis=1)
    sq = np.sqrt(R)
    for m in range(1, N):                      # continuity
        if abs(sq[m] - sq[m - 1]) > abs(sq[m] + sq[m - 1]): sq[m] = -sq[m]
    out = []
    for P in polys:
        val = np.polyval(P, t) / sq
        out.append(2 * (np.pi / N) * val.sum() / 1j)
    return out, np.min(np.abs(t[:, None] - others[None, :]))

def all_periods(W, polys, N=4000, rel=3e-2):
    res = []; mind = 9
    for j, k in itertools.combinations(range(len(W)), 2):
        L = abs(W[k] - W[j])
        others = [W[m] for m in range(len(W)) if m not in (j, k)]
        # distance of other points to the segment
        dist = min(abs((o - W[j]) - (W[k] - W[j]) * min(1, max(0, ((o - W[j]) / (W[k] - W[j])).real))) for o in others)
        if dist < rel * L: continue
        NN = int(min(200000, max(N, 40 * L / dist * 30)))
        v, md = seg_int(W, j, k, polys, NN); res.append(v); mind = min(mind, md)
    return np.array(res), mind          # rows: cycles, cols: forms

TOLR = None
def rat(x, maxden=10**6, tol=1e-7):
    if TOLR is not None: tol = max(tol, TOLR); maxden = min(maxden, 3000)
    f = Fraction(x).limit_denominator(maxden)
    return f if abs(float(f) - x) < tol * max(1, abs(x)) else None

def express(p, basis2):
    A = np.array([[basis2[0].real, basis2[1].real], [basis2[0].imag, basis2[1].imag]])
    return np.linalg.solve(A, np.array([p.real, p.imag]))

def lattice_rank2_coords(vals, tol=1e-9):
    """vals: complex numbers spanning (numerically) a rank-2 Z-lattice up to Q. Return rational coords."""
    nz = [v for v in vals if abs(v) > 1e-9]
    scale = max(abs(v) for v in nz)
    b1 = max(nz, key=abs)
    b2 = max(nz, key=lambda v: abs((v / b1).imag) * abs(v))
    if abs((b2 / b1).imag) < 1e-6: return None
    co = []
    for v in vals:
        x, y = express(v, (b1, b2))
        fx, fy = rat(x, tol=tol), rat(y, tol=tol)
        if fx is None or fy is None: return None
        co.append((fx, fy))
    return co, (b1, b2)

def rat_kernel(M):
    """M: list of rows (Fractions), m x N. Return basis of rational kernel as integer vectors."""
    m = len(M); N = len(M[0]); A = [row[:] for row in M]; piv = []; r = 0
    for c in range(N):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; inv = 1 / A[r][c]; A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == m: break
    free = [c for c in range(N) if c not in piv]; ker = []
    for fcol in free:
        v = [Fraction(0)] * N; v[fcol] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -A[i][fcol]
        den = 1
        for x in v:
            import math; den = den * x.denominator // math.gcd(den, x.denominator)
        ker.append([int(x * den) for x in v])
    return ker

def in_field(z, D, maxden=10**4, tol=1e-10):
    """is z in Q(sqrt(-D))? (D=1 -> Q(i), D=3 -> Q(sqrt-3) via basis 1, sqrt(-3))"""
    a = z.real; b = z.imag / np.sqrt(D)
    return rat(a, maxden, tol) is not None and rat(b, maxden, tol) is not None

import paths
def complement_test(W, d, D=1, N=4000):
    P1 = np.array([1.0, -d]); P2 = np.array([1.0])
    per, mind = paths.all_periods(W, [P1, P2])
    p1, p2 = per[:, 0], per[:, 1]
    lc = lattice_rank2_coords(p1)
    if lc is None: return dict(ok=False, why='om1 periods not rank-2 rational', mind=mind)
    co, (b1, b2) = lc
    tau1 = b2 / b1
    M = [[c[0] for c in co], [c[1] for c in co]]
    ker = rat_kernel(M)
    z = [sum(k * p for k, p in zip(kv, p2)) for kv in ker]
    z = [v for v in z if abs(v) > 1e-6 * max(abs(p2))]
    if len(z) < 2: return dict(ok=False, why='kernel periods degenerate', mind=mind)
    z1 = max(z, key=abs)
    ratios = [v / z1 for v in z]
    if max(abs(r.imag) for r in ratios) < 1e-6: return dict(ok=False, why='kernel periods rank 1', mind=mind)
    cmE = in_field(tau1, 1)
    cm = all(in_field(r, D) for r in ratios)
    # also report a basis ratio tau'' for j
    lc2 = lattice_rank2_coords(z)
    return dict(ok=True, tau1=tau1, om1_CM_Qi=cmE, comp_CM=cm, nz=len(z), mind=mind,
                tau2=(lc2[1][1] / lc2[1][0]) if lc2 else None)
