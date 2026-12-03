"""E31 section 24: equilateral-triangulation view. omega_i = eta_i^(1/3) = W_i U_i^(-1/3) ds (multivalued 1-form);
the developing map D_i = int omega_i sends vertices of the triangulation T_i to l * (rotated) Eisenstein lattice,
l = int_0^1 (w^5 - w)^(-1/3) dw.  For a near-candidate pair we integrate omega_1, omega_2 along the SAME straight
segments from a base shared cone point c0 to the other shared cone points c and compare X_c = D_1, Y_c = D_2.
usage: python3 develop.py near.pkl all_n.pkl [max_pairs]
"""
import sys, pickle, collections, numpy as np
from numpy.polynomial import polynomial as Pl
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
MAXP = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
def comp(p, A):
    n = len(p) - 1; x = np.array([A[0, 1], A[0, 0]]); y = np.array([A[1, 1], A[1, 0]]); out = np.zeros(1, complex)
    for m in range(n + 1): out = Pl.polyadd(out, p[m] * Pl.polymul(Pl.polypow(x, m), Pl.polypow(y, n - m)))
    return out
def WU(P, Q):
    W = Pl.polysub(Pl.polymul(Pl.polyder(P), Q), Pl.polymul(P, Pl.polyder(Q)))
    U = Pl.polymul(Pl.polymul(P, Q), Pl.polysub(Pl.polypow(P, 4), Pl.polypow(Q, 4))); return W, U
NS = 40000
sg = (np.arange(NS) + 0.5) / NS; h = sg ** 3 / (sg ** 3 + (1 - sg) ** 3)
dh = (3 * sg ** 2 * (1 - sg) ** 3 + 3 * sg ** 3 * (1 - sg) ** 2) / (sg ** 3 + (1 - sg) ** 3) ** 2
def integrate(W, U, a, b, root0=None):
    z = a + (b - a) * h; f = Pl.polyval(z, W); u = Pl.polyval(z, U)
    # continuous branch of u^(-1/3) along the path
    r = np.abs(u) ** (-1 / 3) * np.exp(-1j * np.unwrap(np.angle(u)) / 3)
    if root0 is not None: r = r * (root0 / r[0])           # align the starting branch
    return np.sum(f * r * (b - a) * dh) / NS, r[0]
ell = None
s = (np.arange(200000) + 0.5) / 200000; t = s ** 3 / (s ** 3 + (1 - s) ** 3); dt = (3 * s ** 2 * (1 - s) ** 3 + 3 * s ** 3 * (1 - s) ** 2) / (s ** 3 + (1 - s) ** 3) ** 2
import mpmath as mp
ell = float(mp.beta(mp.mpf(1) / 6, mp.mpf(2) / 3) / 4)
omega = np.exp(2j * np.pi / 3)
def eis(zs):          # best rotation u (|u|=1) putting zs/ell near Z[omega]; returns integer coords and residual
    best = None
    for th in np.linspace(0, np.pi / 3, 721):
        v = zs / ell * np.exp(1j * th); b = (v.imag / np.sin(np.pi / 3)); a = v.real + b / 2   # v = a + b*omega^-?  use basis 1, e^{i pi/3}
        A = np.round(v.real - v.imag / np.sqrt(3)); B = np.round(2 * v.imag / np.sqrt(3))
        res = np.max(np.abs(v - (A + B * np.exp(1j * np.pi / 3)))) if len(v) else 0
        if best is None or res < best[0]: best = (res, th, A, B)
    return best
out = collections.Counter(); rows = []; SEGD = []
for idx, (fi, qi, M, om, j, hh, ii, jj) in enumerate(bir[:MAXP]):
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    raw = np.array([z for y in range(6) for k in (0, 1) for z in an1[y][k] if z is not None])
    if len(raw) < sum(len(an1[y][k]) for y in range(6) for k in (0, 1)): continue
    cen = raw.mean(); rad = np.sqrt(np.mean(np.abs(raw - cen) ** 2)) * 1.3
    A1 = np.array([[rad, cen], [0, 1]]); A2 = M @ A1; A1i = np.linalg.inv(A1); A2i = np.linalg.inv(A2)
    def sp(an, Ai):
        o = []
        for y in range(6):
            for k in (0, 1):
                for z in an[y][k]:
                    v = Ai @ (np.array([1, 0], complex) if z is None else np.array([z, 1], complex)); o.append((v[0] / v[1], y // 2, k))
        return o
    S1, S2 = sp(an1, A1i), sp(an2, A2i)
    allp = np.array([x[0] for x in S1 + S2])
    shared = [x for x in S1 if x[2] == 0 and any(abs(y[0] - x[0]) < 1e-7 and y[2] == 0 and y[1] == x[1] for y in S2)]
    if len(shared) < 3: continue
    dd = np.abs(allp[:, None] - allp[None, :]); dd = dd[dd > 1e-6]
    if dd.min() < 1e-2: out['cluster'] += 1; continue
    W1, U1 = WU(comp(p1, A1), comp(q1, A1)); W2, U2 = WU(comp(p2, A2), comp(q2, A2))
    c0 = shared[0][0]; X = []; Y = []; ok = True
    for (c, l, k) in shared[1:]:
        # segment must stay away from other singular points
        oth = allp[(np.abs(allp - c0) > 1e-6) & (np.abs(allp - c) > 1e-6)]
        found = False
        for off in (0, 0.25, -0.25, 0.5, -0.5, 0.8, -0.8):
            m = (c0 + c) / 2 + off * 1j * (c - c0)
            sA = c0 + (m - c0) * np.linspace(0.01, 1, 300); sB = m + (c - m) * np.linspace(0, 0.99, 300)
            segp = np.concatenate([sA, sB])
            if np.min(np.abs(segp[:, None] - oth[None, :])) > 0.03 * abs(c - c0): found = True; break
        if not found: ok = False; break
        if off == 0:
            x, _ = integrate(W1, U1, c0, c); y, _ = integrate(W2, U2, c0, c)
        else:   # two pieces; second piece starts at a regular point m: continue the branch
            x1, _ = integrate(W1, U1, c0, m); y1, _ = integrate(W2, U2, c0, m)
            # branch at m from the end of piece 1
            def endroot(U, a, b):
                z = a + (b - a) * h; u = Pl.polyval(z, U); return (np.abs(u) ** (-1 / 3) * np.exp(-1j * np.unwrap(np.angle(u)) / 3))[-1]
            x2, _ = integrate(W1, U1, m, c, endroot(U1, c0, m)); y2, _ = integrate(W2, U2, m, c, endroot(U2, c0, m))
            x, y = x1 + x2, y1 + y2
        X.append(x); Y.append(y)
    if not ok: out['path blocked'] += 1; continue
    X = np.array(X); Y = np.array(Y)
    ex, ey = eis(X), eis(Y)
    lam = np.vdot(X, Y) / np.vdot(X, X); res = np.linalg.norm(Y - lam * X) / np.linalg.norm(Y)
    # agreement of lattice vectors between shared cones: X_c - X_c' = u (Y_c - Y_c') with |u| = 1 a sixth root times fixed rotations
    Xa = np.concatenate([[0], X]); Ya = np.concatenate([[0], Y]); agree = 0; tot = 0
    for i1 in range(len(Xa)):
        for i2 in range(i1 + 1, len(Xa)):
            dx, dy = Xa[i2] - Xa[i1], Ya[i2] - Ya[i1]; tot += 1
            if abs(abs(dx) - abs(dy)) < 1e-6 * ell: agree += 1
    # non-special coincidences F1 = F2 (roots of D = a0 b1 - a1 b0) and their distance to segments between shared cones
    import os
    if os.environ.get('SEG'):
        P1c, Q1c, P2c, Q2c = comp(p1, A1), comp(q1, A1), comp(p2, A2), comp(q2, A2)
        a0 = Pl.polyadd(Pl.polypow(P1c, 4), Pl.polypow(Q1c, 4)); a1 = Pl.polymul(Pl.polypow(P1c, 2), Pl.polypow(Q1c, 2))
        b0 = Pl.polyadd(Pl.polypow(P2c, 4), Pl.polypow(Q2c, 4)); b1 = Pl.polymul(Pl.polypow(P2c, 2), Pl.polypow(Q2c, 2))
        Dd = Pl.polysub(Pl.polymul(a0, b1), Pl.polymul(a1, b0))
        rD = np.array([complex(r) for r in mp.polyroots([complex(x) for x in Dd[::-1]], maxsteps=300, extraprec=300)])
        rD = rD[np.min(np.abs(rD[:, None] - allp[None, :]), 1) > 1e-4]
        cs = [c0] + [x[0] for x in shared[1:]]
        for i1 in range(len(cs)):
            for i2 in range(i1 + 1, len(cs)):
                a, b = cs[i1], cs[i2]; L = abs(b - a)
                tpar = np.clip(((rD - a) * np.conj(b - a)).real / L ** 2, 0, 1); dist = np.min(np.abs(rD - (a + tpar * (b - a)))) / L
                Xa_ = np.concatenate([[0], X]); Ya_ = np.concatenate([[0], Y])
                eq = abs(abs(Xa_[i2] - Xa_[i1]) - abs(Ya_[i2] - Ya_[i1])) < 1e-6 * ell
                SEGD.append((eq, dist))
    rows.append((om, len(shared), ex[0], ey[0], abs(lam), res, agree, tot, X, Y, list(zip(ex[2].astype(int), ex[3].astype(int))), list(zip(ey[2].astype(int), ey[3].astype(int)))))
print('ell =', ell)
print('pairs measured', len(rows), dict(out))
print('lattice residual (max dist to Eisenstein lattice, in edge units): X max %.2e, Y max %.2e' % (max(r[2] for r in rows), max(r[3] for r in rows)))
for r in rows[:15]:
    print('|Om|=%d shared=%d  |lam|=%.4f  rel.res=%.3f  equal-length pairs %d/%d  |X|^2=%s |Y|^2=%s' % (r[0], r[1], r[4], r[5], r[6], r[7], [round((a*a+b*b+a*b)) for a,b in r[10]], [round((a*a+b*b+a*b)) for a,b in r[11]]))
rs = np.array([r[5] for r in rows]); print('rel.res quantiles', np.quantile(rs, [0, .1, .5, .9, 1]))
good = [r for r in rows if r[2] < 1e-3 and r[3] < 1e-3]; print('pairs with both lattices clean (<1e-3):', len(good))
print('Y ~ lam X exactly (rel.res<1e-3):', sum(1 for r in good if r[5] < 1e-3))
import collections as C; print('equal-length pairs among shared cones (clean pairs): ', sorted(C.Counter((r[0], r[6], r[7]) for r in good).items()))
rg = np.random.default_rng(0); ctl = []
for r in good:
    Xa = np.concatenate([[0], r[8]]); Ya = np.concatenate([[0], r[9]]); k = len(Xa)
    for _ in range(50):
        pm = rg.permutation(k); Yp = Ya[pm]; a = 0
        for i1 in range(k):
            for i2 in range(i1 + 1, k):
                if abs(abs(Xa[i2] - Xa[i1]) - abs(Yp[i2] - Yp[i1])) < 1e-6 * ell: a += 1
        ctl.append(a / (k * (k - 1) / 2))
print('equal-length rate: candidates %.3f, control (same pair, vertices shuffled) %.3f' % (np.mean([r[6] / r[7] for r in good]), np.mean(ctl)))
for r in good:
    if r[5] < 1e-3: print('  SIMILAR', r[0], r[1], 'lam', r[4], [round(abs(x/ell)**2) for x in r[8]])
if SEGD:
    A_ = np.array([d for e, d in SEGD if e]); B_ = np.array([d for e, d in SEGD if not e])
    print('nearest non-special F1=F2 point to the segment / length: equal-length pairs n=%d median %.3f frac<0.05 %.3f ; others n=%d median %.3f frac<0.05 %.3f' % (len(A_), np.median(A_), np.mean(A_ < .05), len(B_), np.median(B_), np.mean(B_ < .05)))
import pickle as pk; pk.dump(rows, open('develop_rows.pkl', 'wb'))
