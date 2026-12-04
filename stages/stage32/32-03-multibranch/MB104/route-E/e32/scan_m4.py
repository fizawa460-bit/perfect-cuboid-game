"""E32 §10: scan_v3.py (E31) with up to KMAX=4 missed points (|mu(O)\\O| <= 4). Source 4-tuples from the first 2*KMAX+2 points.

For each slack-0 cover, O = cone set (2n+4 points with labels). Find Mobius mu != id with
|mu(O) \\ O| <= 2 that are *genuine*: the points counted as hits match to within HT, and every
point counted as a miss is at least GEN * (worst hit residual) away from O. Candidates failing
this test are approximations of exact symmetries near almost-colliding cone points (see E31 6.2).

usage: python3 -I scan_v3.py deg7 FILE...   (cov_7_*.pkl: rational-function coefficients)
       python3 -I scan_v3.py deg8 FILE...   (L5_8_*.pkl: 'odd' homogeneous points, 'oddy' B-index)
"""
import sys, pickle, itertools, numpy as np
from multiprocessing import Pool

BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
LAB = np.array([0, 0, 1, 1, 2, 2])
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j
GEN = 1e3
KMAX = 4   # E32 §10: misses allowed (scan_v3 had 2)


def mobh(x, y):
    return (x - R1 * y) / (x - R2 * y)


def cone_set_coeffs(p, q, n):
    pts, labs = [], []
    for k, (bn, bd) in enumerate(BP):
        c = np.trim_zeros(bd * p - bn * q, 'b')
        deg = len(c) - 1
        roots = list(np.roots(c[::-1])) if deg > 0 else []
        used = [False] * len(roots)
        for i, r in enumerate(roots):
            if used[i]:
                continue
            mult = 1
            for j in range(i + 1, len(roots)):
                if not used[j] and abs(roots[j] - r) < 1e-4 * (1 + abs(r)):
                    used[j] = True; mult += 1
            if mult == 1:
                pts.append(mobh(r, 1)); labs.append(LAB[k])
        if n - deg == 1:
            pts.append(mobh(1, 0)); labs.append(LAB[k])
    return np.array(pts), np.array(labs)


def cr(a, b, c, d):
    return ((a - c) * (b - d)) / ((a - d) * (b - c))


def mob_from(s, t):
    def m(z):
        z1, z2, z3 = z
        return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
    return np.linalg.inv(m(t)) @ m(s)


def apply(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


IDX = {}


def scan(O, L):
    m = len(O)
    if m not in IDX:
        IDX[m] = np.array(list(itertools.permutations(range(m), 4)))
    idx = IDX[m]
    S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9); sep = S.min()
    HT = min(1e-5, 1e-3 * sep)
    CR = cr(O[idx[:, 0]], O[idx[:, 1]], O[idx[:, 2]], O[idx[:, 3]])
    order = np.argsort(CR.real); CRs = CR[order]
    found = []
    for src in itertools.combinations(range(2 * KMAX + 2), 4):
        c0 = cr(*O[list(src)]); tol = 1e-6 * (1 + abs(c0))
        lo = np.searchsorted(CRs.real, c0.real - tol); hi = np.searchsorted(CRs.real, c0.real + tol)
        for kk in range(lo, hi):
            if abs(CRs[kk] - c0) > tol:
                continue
            tgt = idx[order[kk]]
            M = mob_from(O[list(src[:3])], O[list(tgt[:3])])
            img = apply(M, O)
            if np.max(np.abs(img - O)) < 1e-3:
                continue
            D = np.abs(img[:, None] - O[None, :]); dm = D.min(1); hit = dm < HT
            k = m - int(hit.sum())
            if k == 0 or k > KMAX:
                continue
            tg = D.argmin(1)[hit]
            if len(set(tg)) != len(tg):
                continue
            if dm[~hit].min() < GEN * dm[hit].max():
                continue          # approximation of an exact symmetry
            mm = min(sum(1 for i in range(m) if hit[i] and L[i] != pi[L[D[i].argmin()]])
                     for pi in itertools.permutations(range(3)))
            found.append((k, mm, float(dm[hit].max()), float(dm[~hit].min()), float(sep)))
    return found, sep


def work(args):
    mode, f = args
    d = pickle.load(open(f, 'rb'))
    out = []; ncov = 0
    if mode == 'deg7':
        n = d['n']
        for ci, (x, aut) in enumerate(d['covers']):
            O, L = cone_set_coeffs(np.array(x[:n + 1]), np.array(x[n + 1:]), n)
            if len(O) != 2 * n + 4:
                out.append(('BADCOUNT', f, ci, len(O))); continue
            ncov += 1
            fnd, sep = scan(O, L)
            for r in fnd:
                out.append(('GENUINE', f, ci) + r)
    else:
        L = LAB[np.array(d['oddy'])]
        for ci in range(d['odd'].shape[0]):
            O = mobh(d['odd'][ci, :, 0], d['odd'][ci, :, 1])
            ncov += 1
            fnd, sep = scan(O, L)
            for r in fnd:
                out.append(('GENUINE', f, ci) + r)
    return f, ncov, out


if __name__ == '__main__':
    mode = sys.argv[1]; files = sys.argv[2:]
    tot = 0; gen = 0
    with Pool(4) as pool:
        for f, ncov, out in pool.imap_unordered(work, [(mode, f) for f in files]):
            tot += ncov
            for o in out:
                print(*o, flush=True)
                gen += o[0] == 'GENUINE'
            print('done', f, ncov, flush=True)
    print('TOTAL covers', tot, 'genuine k<=2 near-symmetries', gen)
