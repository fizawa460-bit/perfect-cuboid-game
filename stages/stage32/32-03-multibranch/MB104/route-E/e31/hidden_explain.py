"""E31 section 15: explain every hidden map (s = 1 at all hit cone points, not a symmetry) by true isometries of X.
At each hit c, test: is there a holomorphic symmetry or an anti-holomorphic symmetry sigma of O with
sigma(c) = mu(c) and |sigma'(c)| = |mu'(c)|  ('copied 1-jet modulus')?
usage: python3 -I hidden_explain.py MAXCOV FILE...
"""
import sys, pickle, itertools, numpy as np
exec(open(__file__.replace('hidden_explain.py', 'scale_gap.py')).read().split("if __name__")[0])


def m3(a, b):
    def mm(z1, z2, z3): return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
    M = np.linalg.inv(mm(*b)) @ mm(*a); return M / np.sqrt(np.linalg.det(M))


ap = lambda M, z: (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
der = lambda M, z: 1 / (M[1, 0] * z + M[1, 1]) ** 2
stat = {}
for f in sys.argv[2:]:
    d = pickle.load(open(f, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n)
        if len(O) != 2 * n + 4:
            continue
        Nn = np.array([normder(p, q, t, k) for t, k in zip(O, K)])
        m = len(O)
        syms = []   # (M, conj)
        for tg in itertools.permutations(range(m), 3):
            for cj in (False, True):
                s0 = O[[0, 1, 2]]
                M = m3(np.conj(s0) if cj else s0, O[list(tg)])
                if (np.abs(ap(M, np.conj(O) if cj else O)[:, None] - O[None, :]).min(1) < 1e-7).all():
                    syms.append((M, cj))
        seen = set()
        for src in itertools.combinations(range(5), 3):
            for tg in itertools.permutations(range(m), 3):
                if tg == src:
                    continue
                M = m3(O[list(src)], O[list(tg)]); img = ap(M, O)
                D = np.abs(img[:, None] - O[None, :]); hit = D.min(1) < 1e-7; j = D.argmin(1)
                key = tuple(np.round(img, 6))
                if key in seen or hit.all():
                    seen.add(key); continue
                ls = np.abs(np.log(Nn[j] * np.abs(der(M, O)) / Nn))
                if ls[hit].max() > 1e-8:
                    continue
                seen.add(key)
                allexp = True
                for h in np.where(hit)[0]:
                    ok = False
                    for S, cj in syms:
                        z = np.conj(O[h]) if cj else O[h]
                        if abs(ap(S, z) - img[h]) < 1e-7 and abs(abs(der(S, z)) / abs(der(M, O[h])) - 1) < 1e-6:
                            ok = True; break
                    allexp &= ok
                if not allexp:
                    Ssep = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(Ssep, 9)
                    print('EXCEPTION', f, ci, 'src', src, 'tg', tg, 'hits', np.where(hit)[0].tolist(), 'labels', K[hit].tolist(), '->', K[j[hit]].tolist(),
                          'max|log s| %.2e' % ls[hit].max(), 'nsyms', len(syms), 'minsep %.2e' % Ssep.min(), flush=True)
                k2 = (n, int(hit.sum()), allexp)
                stat[k2] = stat.get(k2, 0) + 1
for k in sorted(stat):
    print('n=%d hits=%d  every hit copies the 1-jet modulus of a true (anti)symmetry: %s : %d maps' % (k + (stat[k],)))
