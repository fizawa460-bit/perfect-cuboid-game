"""E40: where do the extra coincidences survive?  usage: python3 kernel.py jac*.pkl
For each pair: f = persistent count (generic finite move), rank = rank dr/ddelta, expected rank = min(m - f, 3),
deficiency = expected - rank (> 0: the coincidences survive along a bigger sub-family than a dimension count predicts).
For deficient pairs, the kernel of dr/ddelta is compared with the tangent spaces of the symmetric loci Z_pi (symdirs.py):
'sym' if the kernel lies inside some T_pi (angle < 1e-6), else 'nonsym'.
Also reports whether the persistent 4-set is a Klein-four relabelling of one cover's points (trivial: any 4 points
admit a Mobius map realising a double transposition)."""
import sys, pickle, collections
import numpy as np
from symdirs import SYMS

rows = []
for f in sys.argv[1:]:
    rows += [r for r in pickle.load(open(f, 'rb')) if 'err' not in r]


def persistent(r):
    (f1, S1), (f2, S2) = r['fam']
    return tuple(sorted(set(S1) & set(S2))) if len(set(S1) & set(S2)) >= 3 else S1


def inside(K, T):
    if T.shape[1] < K.shape[1]:
        return False
    # residual of projecting K onto span T
    Q, _ = np.linalg.qr(T)
    res = K - Q @ (Q.conj().T @ K)
    return np.linalg.norm(res) < 1e-5


tab = collections.Counter()
ex = collections.defaultdict(list)
for r in rows:
    m = r['j'] + r['h']
    S = persistent(r)
    f = len(S)
    J = r['J']
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max() if r['sv'].size else 1)).sum())
    exp = min(m - f, 3)
    defi = exp - rank
    kind = '-'
    if defi > 0:
        u, s, vh = np.linalg.svd(J)
        k = 3 - rank
        K = vh[3 - k:].conj().T
        hits = [(pi, o) for pi, o, T in SYMS if inside(K, T)]
        kind = 'sym:' + ','.join(f'o{o}' for _, o in hits[:3]) if hits else 'nonsym'
    spread = 'spread' if r['mind'] >= 1e-2 else 'clustered'
    key = (r['j'], r['h'], spread, 'same' if r['same_cover'] else 'diff', f, rank, exp, kind)
    tab[key] += 1
    ex[key].append(r['e'])
print('(j, h, spread, same cover?, persistent f, rank, expected rank, kernel kind): count')
for k in sorted(tab, key=str):
    print('  ', k, tab[k])
pickle.dump(dict(ex), open('/tmp/e40_kernel_examples.pkl', 'wb'))
