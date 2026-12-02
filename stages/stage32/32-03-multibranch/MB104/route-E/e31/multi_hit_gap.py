"""E31 section 17: near misses with many hits. For every non-symmetric Mobius mu built from 3 cone points that hits
k >= 4 cone points, record max over hits of |log s|. Question: do 'near misses' (small but nonzero) disappear as k grows?
usage: python3 -I multi_hit_gap.py MAXCOV FILE...
"""
import sys, pickle, itertools, numpy as np
exec(open(__file__.replace('multi_hit_gap.py', 'scale_gap.py')).read().split("if __name__")[0])
res = {}
for f in sys.argv[2:]:
    d = pickle.load(open(f, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n)
        if len(O) != 2 * n + 4:
            continue
        S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9)
        if S.min() < 1e-3:
            continue
        Nn = np.array([normder(p, q, t, k) for t, k in zip(O, K)])
        m = len(O); tg = np.array(list(itertools.permutations(range(m), 3)))
        for src in itertools.combinations(range(5), 3):
            M = mob_many(O[list(src)], O[tg])
            den = M[:, 1, 0][:, None] * O[None, :] + M[:, 1, 1][:, None]
            img = (M[:, 0, 0][:, None] * O[None, :] + M[:, 0, 1][:, None]) / den
            D = np.abs(img[:, :, None] - O[None, None, :]); dm = D.min(2); j = D.argmin(2)
            hit = dm < 1e-7
            k = hit.sum(1)
            det = M[:, 0, 0] * M[:, 1, 1] - M[:, 0, 1] * M[:, 1, 0]
            ls = np.abs(np.log(Nn[j] * np.abs(det[:, None] / den ** 2) / Nn[None, :]))
            for i in np.where((k >= 4) & (k < m))[0]:
                v = ls[i][hit[i]].max()
                key = (n, int(k[i]))
                res.setdefault(key, []).append(v)
for key in sorted(res):
    v = np.array(res[key]); ex = (v < 1e-8).sum(); nz = v[v >= 1e-8]
    print('n=%d hits=%d: maps %d, exact(s=1) %d, smallest non-exact max|log s| %s' % (key + (len(v), ex, '%.3e' % nz.min() if len(nz) else '-')))
