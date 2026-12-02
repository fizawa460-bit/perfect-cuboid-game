"""E31 section 22: contact budget of real near-candidates (birational pairs with small |Omega|).
F_i = R o p_i, R(w) = w^2 + w^-2. Total coincidences of F_1, F_2 = 8n. We measure the contact multiplicity at
matched cone points (j), shared double points (j_V), cone/double points (j_x), and the rest.
usage: python3 -I contacts.py near.pkl all_n.pkl [OMAXSHOW]
"""
import sys, pickle, collections, numpy as np
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
BLAB = [0, 0, 1, 1, 2, 2]
rng = np.random.default_rng(3)
G = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))          # source chart: t = G (s,1)
def ev(p, q, t):
    n = len(p) - 1; t0, t1 = t[..., 0], t[..., 1]
    P = sum(p[m] * t0 ** m * t1 ** (n - m) for m in range(n + 1)); Q = sum(q[m] * t0 ** m * t1 ** (n - m) for m in range(n + 1))
    return P, Q
def Rh(P, Q):   # R(P/Q) as homog pair: (P^4 + Q^4, P^2 Q^2)
    return P ** 4 + Q ** 4, P * P * Q * Q
def homog(z): return np.array([1, 0], complex) if z is None else np.array([z, 1], complex)
def to_s(v, Minv=None):
    w = v if Minv is None else Minv @ v
    x = np.linalg.solve(G, w); return x[0] / x[1]
def special(an, Minv=None):
    out = []
    for y in range(6):
        for z in an[y][0]: out.append((to_s(homog(z), Minv), BLAB[y], 'o'))
        for z in an[y][1]: out.append((to_s(homog(z), Minv), BLAB[y], 'v'))
    return out
import mpmath as mp
mp.mp.dps = 40
def mult_mp(p1, q1, p2, q2, M, c, r, N=256):
    Gm = mp.matrix([[complex(x) for x in row] for row in G]); Mm = mp.matrix([[complex(x) for x in row] for row in M])
    def ev1(p, q, t0, t1):
        n = len(p) - 1
        P = mp.fsum(mp.mpc(complex(p[m])) * t0 ** m * t1 ** (n - m) for m in range(n + 1))
        Q = mp.fsum(mp.mpc(complex(q[m])) * t0 ** m * t1 ** (n - m) for m in range(n + 1)); return P, Q
    tot = mp.mpf(0); prev = None; first = None
    for k in range(N + 1):
        s = mp.mpc(complex(c)) + r * mp.expjpi(2 * mp.mpf(k) / N)
        t0 = Gm[0, 0] * s + Gm[0, 1]; t1 = Gm[1, 0] * s + Gm[1, 1]
        P, Q = ev1(p1, q1, t0, t1); a0, a1 = P ** 4 + Q ** 4, P * P * Q * Q
        u0 = Mm[0, 0] * t0 + Mm[0, 1] * t1; u1 = Mm[1, 0] * t0 + Mm[1, 1] * t1
        P, Q = ev1(p2, q2, u0, u1); b0, b1 = P ** 4 + Q ** 4, P * P * Q * Q
        v = a0 * b1 - a1 * b0
        if prev is not None:
            d = mp.arg(v / prev); tot += d
        prev = v
    return int(mp.nint(tot / (2 * mp.pi)))
def contact(F1, F2, c, r, l, N=128, K=16, tol=1e-6):
    # contact order = vanishing order at c of the polynomial d = a0 b1 - a1 b0 (zero where F1 = F2),
    # read from its Taylor coefficients (FFT on |s-c|=r) against the size of the terms a0 b1 themselves
    om_ = np.exp(2j * np.pi * np.arange(N) / N); zz = c + r * om_
    a0, a1 = F1(zz); b0, b1 = F2(zz); d = a0 * b1 - a1 * b0
    scale = np.max(np.abs(a0 * b1)) + np.max(np.abs(a1 * b0))
    co = np.fft.fft(d) / N
    for k in range(K):
        if abs(co[k]) > tol * scale: return k
    return K
def mult(f, c, r):
    th = np.exp(2j * np.pi * np.arange(512) / 512); zz = c + r * th
    v = f(zz); return int(np.round(np.sum(np.diff(np.unwrap(np.angle(np.append(v, v[0]))))) / (2 * np.pi)))
res = collections.Counter(); rows = []
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]; n = len(p1) - 1
    Minv = np.linalg.inv(M)
    S1 = special(an1); S2 = special(an2, Minv)
    def F1(s):
        t = np.stack([G[0, 0] * s + G[0, 1], G[1, 0] * s + G[1, 1]], -1); return Rh(*ev(p1, q1, t))
    def F2(s):
        t = np.stack([G[0, 0] * s + G[0, 1], G[1, 0] * s + G[1, 1]], -1); t = t @ M.T; return Rh(*ev(p2, q2, t))
    def diff(s):
        a0, a1 = F1(s); b0, b1 = F2(s); return a0 * b1 - a1 * b0     # vanishes where F1 = F2
    allp = np.array([x[0] for x in S1]); dmin = np.min(np.abs(allp[:, None] - allp[None, :]) + 9 * np.eye(len(allp)))
    cnt = {'oo': 0, 'vv': 0, 'ov': 0, 'oo3': 0}; tot = 0
    for (c, l, t1) in S1:
        k = [x for x in S2 if abs(x[0] - c) < 1e-7]
        if not k or k[0][1] != l: continue
        t2 = k[0][2]
        others = [abs(x[0] - c) for x in S1 if abs(x[0] - c) > 1e-6]
        r = 0.3 * min(others)
        mu = contact(F1, F2, c, r, l)
        tot += mu
        if mu < 2: print('  LOWMU', fi, qi, om, mu, 'r=%.2e mismatch=%.2e' % (r, abs(k[0][0] - c)))
        key = 'oo' if t1 == t2 == 'o' else ('vv' if t1 == t2 == 'v' else 'ov')
        cnt[key] += 1
        if key == 'oo' and mu >= 3: cnt['oo3'] += 1
    # sanity: total degree of diff numerator in s = 8n + 8n (homog of degree 8n in each) -> zeros counted on big circle
    big = mult(diff, 0, 1e4); rows.append((n, om, cnt['oo'], cnt['vv'], cnt['ov'], cnt['oo3'], tot, 8 * n))
    clu = 'cluster' if dmin < 1e-2 else 'spread'
    res[(clu, om, cnt['oo'], cnt['vv'], cnt['ov'], cnt['oo3'], min(tot, 99))] += 1
print('n=%d  (cluster?, |Omega|, matched cone j, shared double j_V, cone/double j_x, cone with phase match, contacts used at special points; >=12 per point means F1~F2 on a whole cluster) : count ; budget 8n=%d' % (rows[0][0], 8 * rows[0][0]))
for k in sorted(res): print(k, res[k])
