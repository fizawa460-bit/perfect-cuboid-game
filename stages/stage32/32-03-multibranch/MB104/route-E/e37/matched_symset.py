"""E37 M15: is the matched set S1 (subset of O1) preserved by a nontrivial (anti)symmetry of O1 (and S2 by one of O2)?
Also: is there a common (anti)symmetry of O1 and O2 (E32 S1 'explained')? Baseline: random subsets of the same size.
usage: python3 -I matched_symset.py near.pkl all_n.pkl [max] [seed]"""
import sys, pickle, collections, random, numpy as np
src = open(__file__.replace('e37/matched_symset.py', 'e32/s1_structure.py')).read().split('stat = collections.Counter()')[0]
exec(src)
N = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9; random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
stat = collections.Counter(); base = collections.Counter()
for (fi, qi, M, om, j, h, ii, jj) in bir[:N]:
    an1 = D['reps'][fi][2]; an2 = D['all'][qi][2]
    O1, _ = pts(an1); O2, _ = pts(an2, np.linalg.inv(M))
    if np.abs(O1).max() > 1e13 or np.abs(O2).max() > 1e13: stat['skip(inf)'] += 1; continue
    S1 = O1[ii]; S2 = O2[jj]
    a = len(syms([O1, S1], O1)) > 0; b = len(syms([O2, S2], O2)) > 0
    c = len(syms([O1, O2], O1)) > 0 if all(chord(x, O2).min() < 1 for x in O1[:3]) else None
    stat[('j', j, 'S1 sym-invariant', a, 'S2 sym-invariant', b)] += 1
    R = O1[random.sample(range(len(O1)), len(ii))]
    base[('j', j, 'random subset invariant', len(syms([O1, R], O1)) > 0, 'O1 has a symmetry', len(syms([O1], O1)) > 0)] += 1
for k in sorted(stat, key=str): print(' ', k, stat[k])
print('baseline:'); [print(' ', k, base[k]) for k in sorted(base, key=str)]
