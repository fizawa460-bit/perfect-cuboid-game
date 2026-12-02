"""E31 section 17b: same as multi_hit_gap.py but with the complex 1-jet (phase included).
D(c) = d/dt (sigma_b^{-1} o p)(c), sigma_b octahedral with sigma_b(0) = b = p(c). A true symmetry gives
D(mu c) mu'(c) = i^k D(c), so r_c = (D(mu c) mu'(c) / D(c))^4 = 1. We record max over hits of |log r_c| / 4.
usage: python3 -I multi_hit_gap_phase.py MAXCOV FILE...
"""
import sys, pickle, itertools, numpy as np
exec(open(__file__.replace('multi_hit_gap_phase.py', 'scale_gap.py')).read().split("if __name__")[0])
SIG = {0: np.array([[1, 0], [0, 1]]), 1: np.array([[0, 1], [1, 0]]), 2: np.array([[1, 1], [-1, 1]]),
       3: np.array([[1, -1], [1, 1]]), 4: np.array([[1, 1j], [1j, 1]]), 5: np.array([[1, -1j], [-1j, 1]])}


def cder(p, q, t, k):
    S = np.linalg.inv(SIG[k].astype(complex))
    def f(tt):
        v = v_of_t(tt); num = np.polyval(p[::-1], v); den = np.polyval(q[::-1], v)
        return (S[0, 0] * num + S[0, 1] * den) / (S[1, 0] * num + S[1, 1] * den)
    h = 1e-4 * (1 + abs(t))
    return (f(t - 2 * h) - 8 * f(t - h) + 8 * f(t + h) - f(t + 2 * h)) / (12 * h)


res = {}
for fn in sys.argv[2:]:
    d = pickle.load(open(fn, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n)
        if len(O) != 2 * n + 4:
            continue
        S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9)
        if S.min() < 1e-3:
            continue
        Dc = np.array([cder(p, q, t, k) for t, k in zip(O, K)])
        m = len(O); tg = np.array(list(itertools.permutations(range(m), 3)))
        for src in itertools.combinations(range(5), 3):
            M = mob_many(O[list(src)], O[tg])
            den = M[:, 1, 0][:, None] * O[None, :] + M[:, 1, 1][:, None]
            img = (M[:, 0, 0][:, None] * O[None, :] + M[:, 0, 1][:, None]) / den
            D = np.abs(img[:, :, None] - O[None, None, :]); dm = D.min(2); j = D.argmin(2)
            hit = dm < 1e-7; k = hit.sum(1)
            det = M[:, 0, 0] * M[:, 1, 1] - M[:, 0, 1] * M[:, 1, 0]
            r = (Dc[j] * (det[:, None] / den ** 2) / Dc[None, :]) ** 4
            lr = np.abs(np.log(r)) / 4
            for i in np.where((k >= 3) & (k < m))[0]:
                res.setdefault((n, int(k[i])), []).append(lr[i][hit[i]].max())
for key in sorted(res):
    v = np.array(res[key]); ex = (v < 1e-8).sum(); nz = v[v >= 1e-8]
    print('n=%d hits=%d: maps %d, exact (phase incl.) %d, smallest non-exact %s' % (key + (len(v), ex, '%.3e' % nz.min() if len(nz) else '-')))
