"""E31 section 18: high-precision check of the eta identity on one cover (refined as in refine_cover.py).
usage: python3 -I eta_identity_mp.py FILE INDEX DPS
"""
import sys, pickle, numpy as np, mpmath as mp
src = open(__file__.replace('eta_identity_mp.py', 'refine_cover.py')).read()
src = src.split("pickle.dump(")[0].replace("__file__.replace('refine_cover.py', 'scale_gap.py')", repr(__file__.replace('eta_identity_mp.py', 'scale_gap.py')))
exec(src)
P, Q = X[:N1], X[N1:2 * N1]
r1, r2 = mp.mpc(R1), mp.mpc(R2)
Bv = [mp.mpc(0), None, mp.mpc(1), mp.mpc(-1), mp.mpc(0, 1), mp.mpc(0, -1)]
Opts, Ores, Vpts = [], [], []
dblr = [X[2 * N1 + t] for t in range(len(dbl))]
for k, (bn, bd) in enumerate(BP):
    G = [bd * P[i] - bn * Q[i] for i in range(N1)]
    while abs(G[-1]) < mp.mpf(10) ** (-dps // 2): G = G[:-1]
    rts = mp.polyroots(G[::-1], maxsteps=800, extraprec=6 * dps)
    for r in rts:
        if min(abs(r - b) for b in dblr) < mp.mpf(10) ** (-dps // 4):
            continue
        t = (r - r1) / (r - r2)
        # residue of eta at t: (dF/dt)^2 / f6'(b), F = p or 1/p
        num = sum(P[i] * r ** i for i in range(N1)); den = sum(Q[i] * r ** i for i in range(N1))
        dnum = sum(i * P[i] * r ** (i - 1) for i in range(1, N1)); dden = sum(i * Q[i] * r ** (i - 1) for i in range(1, N1))
        dvdt = (r1 - r2) / (t - 1) ** 2
        if k == 1:
            dF = (dden * num - den * dnum) / num ** 2 * dvdt; b = 0
        else:
            dF = (dnum * den - num * dden) / den ** 2 * dvdt; b = Bv[k]
        Opts.append(t); Ores.append(dF ** 2 / (5 * b ** 4 - 1))
    if len(G) - 1 == n - 1:
        raise SystemExit('cone point at v = infinity: not handled')
Vpts = [(r - r1) / (r - r2) for r in dblr]
print('cone points', len(Opts), 'double points', len(Vpts))
kap = []
for i, c in enumerate(Opts):
    Fv = mp.fprod([c - b for b in Vpts]) / mp.fprod([c - c2 for j, c2 in enumerate(Opts) if j != i])
    kap.append(Ores[i] / Fv)
print('max relative spread of kappa:', mp.nstr(max(abs(k / kap[0] - 1) for k in kap), 5))
