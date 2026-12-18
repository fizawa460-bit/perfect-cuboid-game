"""Tiny dense LP solver (no scipy here): maximize c.x  s.t.  A_ub x <= b_ub, A_eq x = b_eq, x free.
Two-phase simplex (Bland's rule) on the standard form with x = xp - xm, slacks, artificials.  Float, tolerances 1e-9.
Returns (status, value, x) with status in {'opt','infeasible','unbounded'}."""
import numpy as np
def lp_max(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, tol=1e-9, maxit=200000):
    c = np.asarray(c, float); n = len(c)
    A_ub = np.zeros((0, n)) if A_ub is None else np.asarray(A_ub, float); b_ub = np.zeros(0) if b_ub is None else np.asarray(b_ub, float)
    A_eq = np.zeros((0, n)) if A_eq is None else np.asarray(A_eq, float); b_eq = np.zeros(0) if b_eq is None else np.asarray(b_eq, float)
    mu, me = len(b_ub), len(b_eq)
    # columns: xp (n), xm (n), slack (mu)
    A = np.zeros((mu + me, 2 * n + mu)); b = np.concatenate([b_ub, b_eq])
    A[:mu, :n] = A_ub; A[:mu, n:2*n] = -A_ub; A[:mu, 2*n:] = np.eye(mu)
    A[mu:, :n] = A_eq; A[mu:, n:2*n] = -A_eq
    neg = b < 0; A[neg] *= -1; b[neg] *= -1
    m, N = A.shape
    # phase 1 with artificials
    T = np.zeros((m + 1, N + m + 1)); T[:m, :N] = A; T[:m, N:N+m] = np.eye(m); T[:m, -1] = b
    basis = list(range(N, N + m))
    def pivot(r, k):
        T[r] /= T[r, k]
        for i in range(T.shape[0]):
            if i != r and abs(T[i, k]) > 0: T[i] -= T[i, k] * T[r]
        basis[r] = k
    def run(obj_row, allowed):
        it = 0
        while True:
            it += 1
            if it > maxit: raise RuntimeError('maxit')
            red = T[-1, :-1]
            cand = [k for k in allowed if red[k] < -tol]
            if not cand: return 'opt'
            k = cand[0]
            col = T[:-1, k]; ratios = [(T[i, -1] / col[i], basis[i], i) for i in range(m) if col[i] > tol]
            if not ratios: return 'unbounded'
            mn = min(r[0] for r in ratios)
            r = min((bi, i) for rr, bi, i in ratios if rr <= mn + tol)[1]
            pivot(r, k)
    T[-1, :] = 0; T[-1, N:N+m] = 1
    for i in range(m): T[-1] -= T[i]
    run(None, list(range(N + m)))
    if T[-1, -1] < -1e-7: return 'infeasible', None, None
    # drive artificials out of the basis
    for i in range(m):
        if basis[i] >= N:
            nz = [k for k in range(N) if abs(T[i, k]) > 1e-9]
            if nz: pivot(i, nz[0])
    T2 = np.zeros((m + 1, N + 1)); T2[:m, :N] = T[:m, :N]; T2[:m, -1] = T[:m, -1]
    cc = np.concatenate([c, -c, np.zeros(mu)])
    T2[-1, :N] = -cc
    T = T2
    for i in range(m):
        if basis[i] < N: T[-1] -= T[-1, basis[i]] * T[i]
    allowed = list(range(N))
    st = run(None, allowed)
    if st == 'unbounded': return 'unbounded', None, None
    x = np.zeros(N)
    for i in range(m):
        if basis[i] < N: x[basis[i]] = T[i, -1]
    xx = x[:n] - x[n:2*n]
    return 'opt', float(c @ xx), xx
if __name__ == '__main__':
    print(lp_max([1, 1], A_ub=[[1, 2], [3, 1]], b_ub=[4, 6]))     # opt 2.8 at (1.6, 1.2)
    print(lp_max([1, 0], A_ub=[[1, 1]], b_ub=[1], A_eq=[[0, 1]], b_eq=[-2]))  # x=3
