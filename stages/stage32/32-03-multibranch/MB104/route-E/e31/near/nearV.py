"""E31 section 25: near-shared double points. For each near-candidate (spread covers only) and each double point v of
p1, find the nearest double point v' of p2 with the same label; measure d = |v - v'| / (local spacing of special
points of p1 around v), and count zeros of D = a0 b1 - a1 b0 (F1 = F2) inside the disc of radius 0.4*spacing around v.
Robust-K claim to test: a near-shared pair (d small) carries >= 4 zeros of D in that disc.
usage: python3 nearV.py near.pkl all_n.pkl
"""
import sys, pickle, collections, numpy as np
from numpy.polynomial import polynomial as Pl
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
def comp(p, A):
    n = len(p) - 1; x = np.array([A[0, 1], A[0, 0]]); y = np.array([A[1, 1], A[1, 0]]); out = np.zeros(1, complex)
    for m in range(n + 1): out = Pl.polyadd(out, p[m] * Pl.polymul(Pl.polypow(x, m), Pl.polypow(y, n - m)))
    return out
th = np.exp(2j * np.pi * np.arange(1024) / 1024)
def wind(Fs, c, r):
    z = c + r * th; P1, Q1, P2, Q2 = [Pl.polyval(z, f) for f in Fs]
    v = (P1 ** 4 + Q1 ** 4) * (P2 * Q2) ** 2 - (P1 * Q1) ** 2 * (P2 ** 4 + Q2 ** 4); return int(np.round(np.sum(np.diff(np.unwrap(np.angle(np.append(v, v[0]))))) / (2 * np.pi)))
rows = []; skipped = 0; per = collections.Counter()
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): skipped += 1; continue
    raw = np.array([z for y in range(6) for k in (0, 1) for z in an1[y][k]])
    cen = raw.mean(); rad = np.sqrt(np.mean(np.abs(raw - cen) ** 2)) * 1.3
    A1 = np.array([[rad, cen], [0, 1]]); A2 = M @ A1
    def sp(an, A):
        Ai = np.linalg.inv(A); o = []
        for y in range(6):
            for k in (0, 1):
                for z in an[y][k]:
                    v = Ai @ (np.array([1, 0], complex) if z is None else np.array([z, 1], complex)); o.append((v[0] / v[1], y // 2, k))
        return o
    S1, S2 = sp(an1, A1), sp(an2, A2)
    P1 = np.array([x[0] for x in S1]); dd = np.abs(P1[:, None] - P1[None, :]) + 9 * np.eye(len(P1))
    if dd.min() < 1e-2: skipped += 1; continue
    P1c, Q1c, P2c, Q2c = comp(p1, A1), comp(q1, A1), comp(p2, A2), comp(q2, A2)
    a0 = Pl.polyadd(Pl.polypow(P1c, 4), Pl.polypow(Q1c, 4)); a1 = Pl.polymul(Pl.polypow(P1c, 2), Pl.polypow(Q1c, 2))
    b0 = Pl.polyadd(Pl.polypow(P2c, 4), Pl.polypow(Q2c, 4)); b1 = Pl.polymul(Pl.polypow(P2c, 2), Pl.polypow(Q2c, 2))
    Dd = Pl.polysub(Pl.polymul(a0, b1), Pl.polymul(a1, b0))
    allS = np.array([x[0] for x in S1 + S2])
    nn = 0
    for i, (v, l, k) in enumerate(S1):
        if k != 1: continue
        cand = [x[0] for x in S2 if x[2] == 1 and x[1] == l]
        if not cand: continue
        w = min(cand, key=lambda z: abs(z - v)); sp_ = dd[i].min(); d = abs(w - v) / sp_
        # disc around v of radius 0.4*spacing, but it must not contain other special points except v, w
        r = 0.4 * sp_; inside = np.sum(np.abs(allS - v) < r)
        wv = wind((P1c, Q1c, P2c, Q2c), v, r); rows.append((d, wv, inside))
        if d < 0.2 and wv >= 3: nn += 1
    per[(om, j, nn)] += 1
rows = np.array(rows)
n = len(bir[0][0:1]) and len(D['reps'][bir[0][0]][0]) - 1
print('per candidate (|Omega|, matched cones j, near-shared double pairs N_near [d<0.2, >=3 zeros]) : count ; robust-K: 2j + 3 N_near <= 8n = %d' % (8 * n))
for k_ in sorted(per): print('  ', k_, per[k_], '  2j+3N =', 2 * k_[1] + 3 * k_[2])
print('pairs (v in V1, nearest same-label v2 in V2):', len(rows), ' skipped covers', skipped)
for lo, hi in [(0, .05), (.05, .1), (.1, .2), (.2, .4), (.4, 10)]:
    sel = rows[(rows[:, 0] >= lo) & (rows[:, 0] < hi)]
    if len(sel): print('d in [%.2f,%.2f): n=%5d  zeros of F1-F2 in disc: mean %.2f  min %d  frac>=4 %.3f   (disc holds w: %.2f)' % (lo, hi, len(sel), sel[:, 1].mean(), sel[:, 1].min(), np.mean(sel[:, 1] >= 4), np.mean(sel[:, 2] >= 2)))
