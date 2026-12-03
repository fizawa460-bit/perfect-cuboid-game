"""E31 section 16: refine a degree-n slack-0 cover to high precision (Gauss-Newton, minimal-norm steps, mpmath),
then recompute the scale ratios s of a given Mobius map (src -> tgt cone indices).
usage: python3 -I refine_cover.py FILE INDEX DPS
"""
import sys, pickle, numpy as np, mpmath as mp
exec(open(__file__.replace('refine_cover.py', 'scale_gap.py')).read().split("if __name__")[0])
f, ci, dps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
mp.mp.dps = dps
d = pickle.load(open(f, 'rb')); n = d['n']; x, aut = d['covers'][ci]
p0, q0 = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
# double points over each branch value
dbl = []
for k, (bn, bd) in enumerate(BP):
    c = np.trim_zeros(bd * p0 - bn * q0, 'b'); deg = len(c) - 1
    roots = list(np.roots(c[::-1])); used = [False] * len(roots)
    for i, r in enumerate(roots):
        if used[i]: continue
        grp = [r]
        for j in range(i + 1, len(roots)):
            if not used[j] and abs(roots[j] - r) < 1e-4 * (1 + abs(r)):
                used[j] = True; grp.append(roots[j])
        if len(grp) == 2: dbl.append((k, np.mean(grp)))
    assert n - deg in (0, 1), 'double point at infinity: not handled'
print('double points', len(dbl))
X = [mp.mpc(c) for c in x] + [mp.mpc(r) for _, r in dbl]
N1 = n + 1
def F(X):
    P, Q = X[:N1], X[N1:2 * N1]; out = []
    for t, (k, _) in enumerate(dbl):
        r = X[2 * N1 + t]; bn, bd = BP[k]
        G = [bd * P[i] - bn * Q[i] for i in range(N1)]
        out.append(sum(G[i] * r ** i for i in range(N1)))
        out.append(sum(i * G[i] * r ** (i - 1) for i in range(1, N1)))
    out.append(Q[n] - mp.mpc(x[2 * N1 - 1]))   # fix scale
    return mp.matrix(out)
def J(X):
    h = mp.mpf(10) ** (-dps // 2); f0 = F(X); M = mp.matrix(len(f0), len(X))
    for j in range(len(X)):
        Y = list(X); Y[j] += h; fj = F(Y)
        for i in range(len(f0)): M[i, j] = (fj[i] - f0[i]) / h
    return M
for it in range(30):
    f0 = F(X); res = mp.norm(f0)
    print('iter', it, 'residual', mp.nstr(res, 5), flush=True)
    if res < mp.mpf(10) ** (-(dps - 10)): break
    Jm = J(X); JT = Jm.H
    step = JT * mp.lu_solve(Jm * JT, f0)
    X = [X[i] - step[i] for i in range(len(X))]
pickle.dump([complex(c) for c in X], open('/dev/null', 'wb'))
P, Q = X[:N1], X[N1:2 * N1]
r1, r2 = mp.mpc(R1), mp.mpc(R2)
rts = mp.polyroots(P[::-1], maxsteps=500, extraprec=4 * dps)
O, K = cone(p0, q0, n)
ts = [(r - r1) / (r - r2) for r in rts]
idx = [min(range(len(ts)), key=lambda k: abs(ts[k] - complex(O[i]))) for i in range(3)]
c = [ts[k] for k in idx]; v = [rts[k] for k in idx]
pv = lambda C, z: sum(C[i] * z ** i for i in range(len(C)))
dpv = lambda C, z: sum(i * C[i] * z ** (i - 1) for i in range(1, len(C)))
Nn = [abs(dpv(P, v[i]) / pv(Q, v[i]) * (r1 - r2) / (c[i] - 1) ** 2) for i in range(3)]
def mm(z1, z2, z3): return mp.matrix([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
M = mm(c[1], c[0], c[2]) ** -1 * mm(c[0], c[1], c[2]); det = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
tgt = [1, 0, 2]
for i in range(3):
    print('log s_%d = %s' % (i, mp.nstr(mp.log(Nn[tgt[i]] * abs(det / (M[1, 0] * c[i] + M[1, 1]) ** 2) / Nn[i]), 10)))
