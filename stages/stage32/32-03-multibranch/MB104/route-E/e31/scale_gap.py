"""Part-2 test (E31 section 12): is the 1-jet scale ratio at matched cone points forced into a discrete set?

For a slack-0 cover p and a Mobius mu sending 3 cone points c_j to 3 cone points, put
  s_j = N(mu c_j) * |mu'(c_j)| / N(c_j),
N(c) = |dp/dt(c)| in the octahedral-normalized chart at p(c) (|.|/2 at +-1, +-i; 1/p at infinity), t = source chart.
s_j = 1 for every cone point when mu is a true symmetry (p o mu = g o p, g octahedral).
We record, per cover, min over non-symmetric mu of max_j |log s_j|. If this stays bounded away from 0 as the degree
grows, a 'scale gap' exists (part 2 candidate); if it drifts to 0, there is none.

usage: python3 -I scale_gap.py MAXCOV FILE...   (cov_n_*.pkl with rational-function coefficients)
"""
import sys, pickle, itertools, numpy as np

BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j


def v_of_t(t):
    return (R2 * t - R1) / (t - 1)


def cone(p, q, n):
    pts, bidx = [], []
    for k, (bn, bd) in enumerate(BP):
        c = np.trim_zeros(bd * p - bn * q, 'b'); deg = len(c) - 1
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
                pts.append((r - R1) / (r - R2)); bidx.append(k)
        if n - deg == 1:
            pts.append(1 + 0j); bidx.append(k)
    return np.array(pts), np.array(bidx)


def normder(p, q, t, k):
    def f(tt):
        v = v_of_t(tt)
        num = np.polyval(p[::-1], v); den = np.polyval(q[::-1], v)
        return den / num if k == 1 else num / den
    h = 1e-4 * (1 + abs(t))
    d = (f(t - 2 * h) - 8 * f(t - h) + 8 * f(t + h) - f(t + 2 * h)) / (12 * h)
    return abs(d) / (1.0 if k in (0, 1) else 2.0)


def mob_many(s, T):
    """matrices sending s (3 pts) to each row of T (N x 3)"""
    def m(z1, z2, z3):
        return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
    S = m(*s)
    a, b, c = T[:, 0], T[:, 1], T[:, 2]
    # inverse of m(t) up to scale: [[d,-b],[-c,a]]
    A = np.stack([np.stack([-c * (b - a), a * (b - c)], -1), np.stack([-(b - a), (b - c)], -1)], -2)
    return A @ S


def analyse(O, N):
    m = len(O)
    S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9); sep = S.min()
    HT = min(1e-6, 1e-3 * sep)
    tg = np.array(list(itertools.permutations(range(m), 3)))
    best = np.inf; best1 = np.inf
    for src in itertools.combinations(range(5), 3):
        M = mob_many(O[list(src)], O[tg])
        den = M[:, 1, 0][:, None] * O[None, :] + M[:, 1, 1][:, None]
        img = (M[:, 0, 0][:, None] * O[None, :] + M[:, 0, 1][:, None]) / den
        D = np.abs(img[:, :, None] - O[None, None, :]).min(2)
        sym = (D < HT).all(1)
        ident = (tg == np.array(src)).all(1)
        keep = ~sym & ~ident
        det = M[:, 0, 0] * M[:, 1, 1] - M[:, 0, 1] * M[:, 1, 0]
        ls = []
        for j, sj in enumerate(src):
            dmu = np.abs(det / den[:, sj] ** 2)
            ls.append(np.abs(np.log(N[tg[:, j]] * dmu / N[sj])))
        ls = np.array(ls)
        if keep.any():
            best = min(best, ls.max(0)[keep].min())
            best1 = min(best1, ls[:, keep].min())
    return best, best1, sep


if __name__ == '__main__':
    maxcov = int(sys.argv[1])
    for f in sys.argv[2:]:
        d = pickle.load(open(f, 'rb')); n = d['n']
        res = []
        for ci, (x, aut) in enumerate(d['covers'][:maxcov]):
            p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
            O, K = cone(p, q, n)
            if len(O) != 2 * n + 4:
                continue
            N = np.array([normder(p, q, t, k) for t, k in zip(O, K)])
            b3, b1, sep = analyse(O, N)
            if sep < 1e-3:
                continue
            res.append((b3, b1))
        if res:
            r = np.array(res)
            nz = r[:, 0][r[:, 0] > 1e-8]
            print(f.split('/')[-1], n, len(r), 'exact0 %d' % (r[:, 0] <= 1e-8).sum(), 'min3(nonexact) %.3e' % (nz.min() if len(nz) else np.nan), 'median3 %.3e' % np.median(r[:, 0]), flush=True)
