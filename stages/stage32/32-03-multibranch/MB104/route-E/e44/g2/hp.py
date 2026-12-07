"""40-digit Newton polish of a slack-0 cover (mono.System equations) and high-precision special points."""
import mpmath as mp, numpy as np
mp.mp.dps = 50
BPh = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
def polish(p, q, c, ys, fixed, L, n, it=8):
    K = len(c); m = 2 * (n + 1) + K - 3
    u = [mp.mpc(x) for x in list(p) + list(q) + list(c[3:])]
    fx = [mp.mpc(x) for x in fixed]; Lm = [mp.mpc(x) for x in L]
    for _ in range(it):
        P = u[:n + 1]; Q = u[n + 1:2 * n + 2]; cc = fx + u[2 * n + 2:]
        F = []; J = mp.zeros(m, m)
        for k in range(K):
            y0, y1 = BPh[ys[k]]; z = cc[k]
            pw = [z ** j for j in range(n + 1)]
            dpw = [0] + [j * z ** (j - 1) for j in range(1, n + 1)]
            ddpw = [0, 0] + [j * (j - 1) * z ** (j - 2) for j in range(2, n + 1)]
            Pv = mp.fsum(P[j] * pw[j] for j in range(n + 1)); Qv = mp.fsum(Q[j] * pw[j] for j in range(n + 1))
            Pd = mp.fsum(P[j] * dpw[j] for j in range(n + 1)); Qd = mp.fsum(Q[j] * dpw[j] for j in range(n + 1))
            Pdd = mp.fsum(P[j] * ddpw[j] for j in range(n + 1)); Qdd = mp.fsum(Q[j] * ddpw[j] for j in range(n + 1))
            r1 = len(F); F.append(y1 * Pv - y0 * Qv); r2 = len(F); F.append(y1 * Pd - y0 * Qd)
            for j in range(n + 1):
                J[r1, j] = y1 * pw[j]; J[r1, n + 1 + j] = -y0 * pw[j]
                J[r2, j] = y1 * dpw[j]; J[r2, n + 1 + j] = -y0 * dpw[j]
            if k >= 3:
                J[r1, 2 * n + 2 + k - 3] = y1 * Pd - y0 * Qd; J[r2, 2 * n + 2 + k - 3] = y1 * Pdd - y0 * Qdd
        F.append(mp.fsum(Lm[j] * u[j] for j in range(2 * n + 2)) - 1)
        for j in range(2 * n + 2): J[len(F) - 1, j] = Lm[j]
        Fv = mp.matrix(F); d = mp.lu_solve(J, Fv)
        u = [u[i] - d[i] for i in range(m)]
        if mp.norm(d) < mp.mpf(10) ** (-40): break
    return u[:n + 1], u[n + 1:2 * n + 2], fx + u[2 * n + 2:], float(mp.norm(Fv))
def special(P, Q, cc, ys, n):
    out = {}
    for b, (z0, z1) in enumerate(BPh):
        R = [z1 * P[j] - z0 * Q[j] for j in range(n + 1)]      # ascending
        # deflate double roots at critical points over b
        for k, y in enumerate(ys):
            if y != b: continue
            for _ in range(2):
                # synthetic division of ascending poly by (t - c)
                desc = R[::-1]; c = cc[k]; qd = [desc[0]]
                for a in desc[1:]: qd.append(a + qd[-1] * c)
                R = qd[:-1][::-1]
        while len(R) > 1 and abs(R[-1]) < mp.mpf(10) ** (-35): R = R[:-1]
        roots = mp.polyroots(R[::-1], maxsteps=400, extraprec=400) if len(R) > 1 else []
        out[b] = list(roots)
    return out
