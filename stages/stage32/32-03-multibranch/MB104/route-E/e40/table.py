"""E40: the summary table of the record.  usage: python3 table.py LABEL jac*.pkl
Rows: (pair kind, j) with pair kind = diff (two different covers) / same (p2 = p1 o mu), spread covers only
(clustered = some two special points closer than 1e-2 in chordal distance; reported separately, trap A).
Columns: f = points that stay matched under a generic finite base move (3 = only the Mobius freedom);
'isolated' = rank dr/ddelta equals the dimension count (coincidence holds only at B itself, nearby);
'sym' = survives along a bigger sub-family whose tangent lies in the tangent of a symmetric base locus Z_pi;
'nonsym' = survives along a bigger sub-family not inside any single Z_pi tangent."""
import sys, pickle, collections
import numpy as np
from symdirs import SYMS


def inside(K, T):
    if T.shape[1] < K.shape[1]:
        return False
    Q, _ = np.linalg.qr(T)
    return np.linalg.norm(K - Q @ (Q.conj().T @ K)) < 1e-5

label = sys.argv[1]
rows = [r for f in sys.argv[2:] for r in pickle.load(open(f, 'rb')) if 'err' not in r]
T = collections.defaultdict(collections.Counter)
for r in rows:
    m = r['j'] + r['h']
    (f1, S1), (f2, S2) = r['fam']
    f = min(f1, f2)
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max() if r['sv'].size else 1)).sum())
    exp = min(m - f, 3)
    if exp - rank > 0:
        u, s, vh = np.linalg.svd(r['J'])
        K = vh[rank:].conj().T
        kind = 'sym' if any(inside(K, Tt) for _, _, Tt in SYMS) else 'nonsym'
    else:
        kind = 'isolated'
    key = ('spread' if r['mind'] >= 1e-2 else 'clustered', 'same' if r['same_cover'] else 'diff', r['j'], r['h'])
    T[key]['n'] += 1
    T[key][f'f={f}'] += 1
    T[key][kind] += 1
print(label)
print('| covers | pair | j | h | pairs | f=3 | f=4 | f>=5 | isolated | sym | nonsym |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for k in sorted(T, key=lambda k: (k[0] != 'spread', k[1], k[2], k[3])):
    c = T[k]
    f5 = sum(v for kk, v in c.items() if kk.startswith('f=') and int(kk[2:]) >= 5)
    print(f'| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {c["n"]} | {c["f=3"]} | {c["f=4"]} | {f5} | {c["isolated"]} | {c["sym"]} | {c["nonsym"]} |')
