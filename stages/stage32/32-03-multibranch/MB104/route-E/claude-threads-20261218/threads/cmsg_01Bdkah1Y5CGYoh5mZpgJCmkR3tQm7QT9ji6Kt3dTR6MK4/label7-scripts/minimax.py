"""sub-label7 sec.3: (i) the per-label curvature identity 2Z_k - P_k = -4 on actual covers (Z_k = # smooth vertices
of label k, P_k = # cone vertices of the other labels); (ii) minimax over type-area fractions of
min_H d_H / (1 - f_out(H)), d_H = (beta_H(smooth) + kappa_H)/2 from mix.out / fit.out."""
import itertools
from covers_lib import found
bad = 0
for (n, lab, val, tris, edges) in found:
    for k in range(3):
        Z = sum(1 for v in lab if lab[v][0] == k and val[v] == 8); P = sum(1 for v in lab if lab[v][0] != k and val[v] == 4)
        bad += (2 * Z - P != -4)
print("covers", len(found), "violations of 2Z_k - P_k = -4:", bad)
d = {('id',): (3 + 1) / 2, ('t0',): (3 + 1) / 2, ('id', 't0'): 7 / 2, ('t0', 't1'): (17 / 3) / 2,
     ('id', 't0', 't1'): (29 / 3) / 2, ('t0', 't1', 't2'): (25 / 3) / 2, ('id', 't0', 't1', 't2'): 5.5}
T = ['id', 't0', 't1', 't2']
# close under relabelling t_i <-> t_j
Hs = {}
for H, v in d.items():
    for p in itertools.permutations(['t0', 't1', 't2']):
        mp = dict(zip(['t0', 't1', 't2'], p)); mp['id'] = 'id'
        Hs[tuple(sorted(mp[t] for t in H))] = v
best = (0, None); N = 40
for i in range(N + 1):
    for j in range(N + 1 - i):
        for k in range(N + 1 - i - j):
            f = dict(zip(T, (i / N, j / N, k / N, (N - i - j - k) / N)))
            val = min(v / max(1e-12, 1 - sum(f[t] for t in T if t not in H)) for H, v in Hs.items())
            if val > best[0] + 1e-12: best = (val, f)
print("minimax coefficient %.4f at fractions %s" % best)
