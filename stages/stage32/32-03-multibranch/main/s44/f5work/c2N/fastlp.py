# float simplex (numpy) to find a basis, then exact verification with Fractions.
import numpy as np
from fractions import Fraction as Fr

def _simplex_std(A, b, c, maxit=500):
    """maximize c.y s.t. A y = b, y >= 0 (dense float). returns ('opt', basis) | ('inf',None) | ('unb',None) | ('fail',None)"""
    m, N = A.shape
    A = A.copy(); b = b.copy()
    neg = b < 0
    A[neg] *= -1; b[neg] *= -1
    # phase 1 with artificials
    T = np.zeros((m + 1, N + m + 1))
    T[:m, :N] = A; T[:m, N:N + m] = np.eye(m); T[:m, -1] = b
    basis = list(range(N, N + m))
    def pivot(r, col):
        T[r] /= T[r, col]
        for i in range(T.shape[0]):
            if i != r and abs(T[i, col]) > 0: T[i] -= T[i, col] * T[r]
        basis[r] = col
    def run(cost, allowed):
        for _ in range(maxit):
            cb = cost[basis]
            rc = cost[:N + m] - cb @ T[:m, :N + m]
            cand = [j for j in allowed if rc[j] < -1e-9 and j not in basis]
            if not cand: return 'opt'
            col = cand[0]
            ratios = [(T[i, -1] / T[i, col], basis[i], i) for i in range(m) if T[i, col] > 1e-12]
            if not ratios: return 'unb'
            r = min(ratios)[2]
            pivot(r, col)
        return 'fail'
    c1 = np.concatenate([np.zeros(N), np.ones(m)])
    st = run(c1, list(range(N + m)))
    if st != 'opt': return ('fail', None)
    if sum(T[i, -1] for i in range(m) if basis[i] >= N) > 1e-7: return ('inf', None)
    for i in range(m):
        if basis[i] >= N:
            for j in range(N):
                if abs(T[i, j]) > 1e-9 and j not in basis: pivot(i, j); break
    c2 = np.concatenate([-c, np.zeros(m)])
    st = run(c2, list(range(N)))
    if st == 'unb': return ('unb', None)
    if st != 'opt': return ('fail', None)
    return ('opt', [j for j in basis])

def _bareiss_solve(M, v):
    """integer system: fraction-free elimination; returns list of Fractions or None if singular"""
    n = len(M); A = [list(row) + [v[i]] for i, row in enumerate(M)]
    prev = 1
    for k in range(n):
        p = next((r for r in range(k, n) if A[r][k] != 0), None)
        if p is None: return None
        if p != k: A[k], A[p] = A[p], A[k]
        akk = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]; Ai = A[i]; Ak = A[k]
            A[i] = [(akk * Ai[j] - aik * Ak[j]) // prev if j > k else 0 for j in range(n + 1)]
        prev = akk
    x = [Fr(0)] * n
    for i in range(n - 1, -1, -1):
        s_ = Fr(A[i][n]) - sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s_ / A[i][i]
    return x

def exact_solve(M, v):
    """solve square Fraction system M x = v (lists); None if singular"""
    if all(type(x) is int for row in M for x in row) and all(type(x) is int for x in v):
        return _bareiss_solve(M, v)
    n = len(M); A = [[Fr(x) for x in row] + [Fr(v[i])] for i, row in enumerate(M)]
    for col in range(n):
        p = next((r for r in range(col, n) if A[r][col] != 0), None)
        if p is None: return None
        A[col], A[p] = A[p], A[col]
        pv = A[col][col]; A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    return [A[i][n] for i in range(n)]

def verify_basis(cols, rhs, obj, basis):
    """exact: basis (list of column indices, possibly artificial >= N) optimal for max obj.y s.t. sum y_k cols_k = rhs, y>=0 ?
    returns value or None"""
    m = len(rhs); N = len(cols)
    if any(j >= N for j in basis): return None
    B = [[cols[j][i] for j in basis] for i in range(m)]
    yB = exact_solve(B, rhs)
    if yB is None or any(x < 0 for x in yB): return None
    # dual: pi B = obj_B ; reduced costs obj_j - pi.col_j <= 0 for all j
    Bt = [[cols[j][i] for i in range(m)] for j in basis]
    pi = exact_solve(Bt, [obj[j] for j in basis])
    if pi is None: return None
    import math
    D = 1
    for x in pi: D = D * x.denominator // math.gcd(D, x.denominator)
    piD = [int(x * D) for x in pi]
    if all(type(x) is int for x in obj) and all(type(x) is int for col in cols for x in col):
        # integer reduced costs: D*(obj_j - pi.col_j) <= 0
        for j in range(N):
            cj = cols[j]
            if obj[j] * D - sum(piD[i] * cj[i] for i in range(m)) > 0: return None
    else:
        for j in range(N):
            if obj[j] - sum(pi[i] * cols[j][i] for i in range(m)) > 0: return None
    return sum(obj[j] * y for j, y in zip(basis, yB))

def feas_basis(cols, rhs, basis):
    """exact: x>=0 with sum x_k cols_k = rhs supported on basis ? returns dict or None"""
    m = len(rhs); N = len(cols)
    if any(j >= N for j in basis): return None
    B = [[cols[j][i] for j in basis] for i in range(m)]
    x = exact_solve(B, rhs)
    if x is None or any(v < 0 for v in x): return None
    return {j: v for j, v in zip(basis, x) if v != 0}
