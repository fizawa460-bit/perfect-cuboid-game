"""Refine a slack-0 leg (p,q, critical points with targets) by Newton in clongdouble."""
import numpy as np
LD = np.clongdouble
BPV = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
def solve(A, b):
    A = A.copy(); b = b.copy(); m = len(b)
    for c in range(m):
        p = c + int(np.argmax(np.abs(A[c:, c]))); A[[c, p]] = A[[p, c]]; b[[c, p]] = b[[p, c]]
        f = A[c + 1:, c] / A[c, c]; A[c + 1:, c:] -= f[:, None] * A[c, c:][None, :]; b[c + 1:] -= f * b[c]
    x = np.zeros(m, dtype=LD)
    for c in range(m - 1, -1, -1): x[c] = (b[c] - A[c, c + 1:] @ x[c + 1:]) / A[c, c]
    return x
def refine(x, crit, ys, n, iters=12):
    a = np.array(x[:n + 1], dtype=LD); b = np.array(x[n + 1:], dtype=LD)
    crit = np.array(crit, dtype=LD); K = len(crit)
    rng = np.random.default_rng(1); rr = np.array(rng.normal(size=2 * n + 2), dtype=LD)
    norm0 = rr @ np.concatenate([a, b])
    bn = np.array([BPV[y][0] for y in ys], dtype=LD); bd = np.array([BPV[y][1] for y in ys], dtype=LD)
    pw = np.arange(n + 1)
    for it in range(iters):
        c = crit
        V = c[:, None] ** pw[None, :]                      # K x n+1
        D = np.zeros_like(V); D[:, 1:] = pw[1:] * c[:, None] ** (pw[1:] - 1)
        D2 = np.zeros_like(V); D2[:, 2:] = pw[2:] * (pw[2:] - 1) * c[:, None] ** (pw[2:] - 2)
        P = V @ a; Q = V @ b; Pd = D @ a; Qd = D @ b; Pdd = D2 @ a; Qdd = D2 @ b
        F = np.concatenate([bd * P - bn * Q, bd * Pd - bn * Qd, [rr @ np.concatenate([a, b]) - norm0]])
        m = 2 * K + 1; N = 2 * n + 2 + (K - 3)
        J = np.zeros((m, N), dtype=LD)
        J[:K, :n + 1] = bd[:, None] * V; J[:K, n + 1:2 * n + 2] = -bn[:, None] * V
        J[K:2 * K, :n + 1] = bd[:, None] * D; J[K:2 * K, n + 1:2 * n + 2] = -bn[:, None] * D
        for k in range(3, K):
            J[k, 2 * n + 2 + k - 3] = bd[k] * Pd[k] - bn[k] * Qd[k]
            J[K + k, 2 * n + 2 + k - 3] = bd[k] * Pdd[k] - bn[k] * Qdd[k]
        J[2 * K, :2 * n + 2] = rr
        assert m == N, (m, N)
        dx = solve(J, -F)
        a += dx[:n + 1]; b += dx[n + 1:2 * n + 2]; crit = crit.copy(); crit[3:] += dx[2 * n + 2:]
    c = crit; V = c[:, None] ** pw[None, :]; D = np.zeros_like(V); D[:, 1:] = pw[1:] * c[:, None] ** (pw[1:] - 1)
    F = np.concatenate([bd * (V @ a) - bn * (V @ b), bd * (D @ a) - bn * (D @ b)])
    scale = max(np.abs(a).max(), np.abs(b).max()) * max(1, np.abs(c).max()) ** n * n
    return a, b, crit, float(np.max(np.abs(F)) / scale)
def polish_root(a, b, y, z, deriv=0, iters=40):
    g = np.array(BPV[y][1], dtype=LD) * a - np.array(BPV[y][0], dtype=LD) * b   # ascending
    g = g[::-1]
    for _ in range(deriv): g = np.polyder(g)
    gd = np.polyder(g); z = LD(z)
    for _ in range(iters):
        dz = np.polyval(g, z) / np.polyval(gd, z); z = z - dz
        if abs(dz) < 1e-19 * (1 + abs(z)): break
    return z
