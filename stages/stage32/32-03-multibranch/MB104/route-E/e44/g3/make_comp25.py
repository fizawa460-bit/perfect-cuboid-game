"""Composite seeds f = g o h of degree 10 with g of degree 2 (branched over B[y1], B[y2], the two entries 5 of the
profile) and h of degree 5 with 8 simple critical points over g^-1(other four points of B).
usage: python3 make_comp25.py prof outfile nseeds"""
import sys, itertools, pickle, numpy as np
S = '/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0'
sys.path.insert(0, S + '/speedup-20261118'); sys.path.insert(0, S + '/fastmono-20261119'); sys.path.insert(0, S + '/degree8-20261120')
sys.argv, _a = sys.argv[:1] + ['5', '1,1,1,1,1,1'], sys.argv
from mono import System, track, homB
import track_nb; track_nb.install()
sys.argv = _a
from seed import moebius_poly
B6 = homB()
prof = tuple(int(x) for x in sys.argv[1].split(',')); out = sys.argv[2]; NS = int(sys.argv[3])
y1, y2 = [y for y in range(6) if prof[y] == 5]
oth = [y for y in range(6) if y not in (y1, y2)]
def hom2c(b): return None if b[1] == 0 else b[0] / b[1]
v1, v2 = hom2c(B6[y1]), hom2c(B6[y2])
# g(z) = mu(z^2), mu(0) = v1, mu(inf) = v2 ; mu(w) = (v2 w + v1)/(w + 1) (finite v's) -- handle inf by homogeneous
def mu_mat():
    a = np.array([v2, 1]) if v2 is not None else np.array([1, 0])
    b = np.array([v1, 1]) if v1 is not None else np.array([1, 0])
    return np.array([[a[0], b[0]], [a[1], b[1]]], complex)   # w=inf -> a, w=0 -> b
Mu = mu_mat()
def g_pre(y):
    # solve mu(w) = B[y] -> w, then z = +-sqrt(w)
    Bi = np.linalg.inv(Mu) @ B6[y]
    if abs(Bi[1]) < 1e-14: return [None, None]
    w = Bi[0] / Bi[1]; r = np.sqrt(w + 0j); return [r, -r]
pts = []; lab = []
for y in oth:
    for z in g_pre(y): pts.append(z); lab.append(y)
assert all(z is not None and abs(z) > 1e-9 for z in pts), pts
B8 = np.array([[z, 1] for z in pts], complex)
def seq8(n, need, fixed, L, rng, starts=20):
    K = 2 * n - 2
    Sg = System(n, (1,) * 6, fixed, L); Sg.ys = np.arange(K); Sg.K = K; Sg.m = 2 * (n + 1) + K - 3
    for st in range(starts):
        while True:
            p = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1); q = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
            W = np.polysub(np.polymul(np.polyder(p[::-1]), q[::-1]), np.polymul(p[::-1], np.polyder(q[::-1])))
            cr = np.roots(W)
            if len(cr) == K: break
        def frame(z):
            Mt = np.array([[z[0], z[1]], [1, 1]], complex); lm = np.linalg.solve(Mt, np.array([z[2], 1])); return Mt * lm
        T = frame(cr[:3]) @ np.linalg.inv(frame(fixed))
        P2, Q2 = moebius_poly(p, T, n), moebius_poly(q, T, n); x = np.concatenate([P2, Q2]); x = x / (x @ L)
        Ti = np.linalg.inv(T); cn = (Ti[0, 0] * cr + Ti[0, 1]) / (Ti[1, 0] * cr + Ti[1, 1])
        Wc = np.stack([np.polyval(P2[::-1], cn), np.polyval(Q2[::-1], cn)], -1); Wc /= np.linalg.norm(Wc, axis=1)[:, None]
        u = np.concatenate([x, cn[3:]]); assign = -np.ones(K, int); left = dict(need)
        order = sorted([y for y in left if left[y] > 0], key=lambda y: -left[y]); ok_all = True
        while (assign < 0).any():
            y = next((y for y in order if left[y] > 0), None); free = np.nonzero(assign < 0)[0]
            if y is None: ok_all = False; break
            cand = []
            for k in free:
                Wb = Wc.copy(); Wb[k] = B8[y] * np.exp(2j * np.pi * rng.random()); cand.append((k, Wb))
            Uend, ok, _ = track(Sg, np.repeat(u[None], len(cand), 0), np.repeat(Wc[None], len(cand), 0), np.array([c[1] for c in cand]), h0=0.05, hmin=1e-9)
            good = []
            for i in np.nonzero(ok)[0]:
                _, _, cc = Sg.unpack(Uend[i][None]); cc = cc[0]
                same = [cc[l] for l in np.nonzero(assign == y)[0]] + [cc[cand[i][0]]]
                dmin = min([abs(a - b) for a in same for b in same if a is not b] + [9])
                F, J, _ = Sg.FJ(Uend[i][None], cand[i][1][None])
                if dmin > 1e-4 and np.linalg.cond(J[0]) < 1e10: good.append(i)
            if not good: ok_all = False; break
            i = good[rng.integers(len(good))]; k = cand[i][0]; u = Uend[i]; Wc = cand[i][1]; assign[k] = y; left[y] -= 1
        if ok_all:
            P, Q, cc = Sg.unpack(u[None]); return P[0], Q[0], cc[0], assign
    return None
def compose(P, Q, num, den, m):
    out = []
    for Cf in (P, Q):
        acc = np.zeros(1, complex)
        for k in range(m + 1):
            t = np.array([Cf[k]], complex)
            for _ in range(k): t = np.polymul(t, num[::-1])
            for _ in range(m - k): t = np.polymul(t, den[::-1])
            acc = np.polyadd(acc, t)
        out.append(acc[::-1])
    Lm = max(len(o) for o in out)
    return [np.concatenate([o, np.zeros(Lm - len(o))]) for o in out]
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
fixed = np.array([0.31 + 0.17j, -0.52 + 0.44j, 0.13 - 0.61j])
dists = []
for d in itertools.product(range(3), repeat=8):
    if all(d[2 * k] + d[2 * k + 1] == prof[oth[k]] for k in range(4)) and sum(d) == 8: dists.append(d)
print('distributions', len(dists), flush=True)
seeds = []
for d in dists:
    for s in range(NS):
        L = rng.normal(size=12) + 1j * rng.normal(size=12)
        r = seq8(5, {i: d[i] for i in range(8)}, fixed, L, rng)
        if r is None: continue
        P, Q, cc, assign = r
        # f = mu((P/Q)^2): numerator/denominator of degree 10
        P2 = np.polymul(P[::-1], P[::-1])[::-1]; Q2 = np.polymul(Q[::-1], Q[::-1])[::-1]
        Pf = Mu[0, 0] * P2 + Mu[0, 1] * Q2; Qf = Mu[1, 0] * P2 + Mu[1, 1] * Q2
        crit = list(cc) + list(np.roots(P[::-1])) + list(np.roots(Q[::-1]))
        ys = [lab[a] for a in assign] + [y2] * 5 + [y1] * 5     # h = 0 -> w = 0 -> g = mu(0) = v1 ; careful below
        # recompute branch index of every critical point numerically (robust)
        ys = []
        for z in crit:
            v = np.array([np.polyval(Pf[::-1], z), np.polyval(Qf[::-1], z)]); v /= np.linalg.norm(v)
            dd = [abs(v[0] * b[1] - v[1] * b[0]) / np.linalg.norm(b) for b in B6]; ys.append(int(np.argmin(dd)))
        if tuple(ys.count(y) for y in range(6)) != prof: print('profile mismatch', tuple(ys.count(y) for y in range(6))); continue
        a_, b_, c_, d_ = np.array([1, 0, 0, 1]) + 0.3 * (rng.normal(size=4) + 1j * rng.normal(size=4))
        Pf, Qf = compose(Pf, Qf, np.array([b_, a_]), np.array([d_, c_]), m=10)
        sc = np.abs(np.concatenate([Pf, Qf])).max(); Pf, Qf = Pf / sc, Qf / sc
        crit = (d_ * np.array(crit) - b_) / (-c_ * np.array(crit) + a_)
        order = np.argsort(ys, kind='stable')
        seeds.append((Pf, Qf, crit[order], [ys[k] for k in order]))
    print(d, len(seeds), flush=True)
pickle.dump(seeds, open(out, 'wb')); print('seeds', len(seeds))
