# small dense two-phase simplex (vectorised pivots, Bland's rule): minimize c.x s.t. A x <= b, x free (split).
import numpy as np
def linprog_free(c, A, b):
    A = np.array(A, float); b = np.array(b, float); c = np.array(c, float)
    m, n = A.shape
    A2 = np.hstack([A, -A, np.eye(m)]); c2 = np.concatenate([c, -c, np.zeros(m)])
    neg = b < 0; A2[neg] *= -1; b2 = b.copy(); b2[neg] *= -1
    nart = int(neg.sum()); N = A2.shape[1]
    art = np.zeros((m, nart)); basis = []; k = 0
    for i in range(m):
        if neg[i]: art[i, k] = 1; basis.append(N + k); k += 1
        else: basis.append(2 * n + i)
    T = np.hstack([A2, art]); NT = T.shape[1]; basis = np.array(basis)
    def simplex(T, b2, basis, cost):
        while True:
            red = cost - cost[basis] @ T
            cand = np.nonzero(red < -1e-9)[0]
            if len(cand) == 0: return T, b2, basis
            ent = cand[0]; col = T[:, ent]
            ok = col > 1e-12
            if not ok.any(): raise Exception("unbounded")
            ratios = np.where(ok, b2 / np.where(ok, col, 1), np.inf)
            mn = ratios.min(); rows = np.nonzero(ratios <= mn + 1e-12)[0]
            r = rows[np.argmin(basis[rows])]
            piv = T[r, ent]; T[r] /= piv; b2[r] /= piv
            f = T[:, ent].copy(); f[r] = 0
            T -= np.outer(f, T[r]); b2 -= f * b2[r]
            basis[r] = ent
    cost1 = np.zeros(NT); cost1[N:] = 1
    T, b2, basis = simplex(T, b2, basis, cost1)
    if cost1[basis] @ b2 > 1e-7: raise Exception("infeasible")
    cost2 = np.concatenate([c2, np.full(nart, 1e6)])
    T, b2, basis = simplex(T, b2, basis, cost2)
    x = np.zeros(NT); x[basis] = b2
    return x[:n] - x[n:2 * n]
