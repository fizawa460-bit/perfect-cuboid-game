"""E34 R18: monodromy groups of degree-7 covers (profile 222222) - all spread covers vs those in near-candidates (table side).
A congruence subgroup of Gamma_B has monodromy group a quotient of a finite PSL2-type group; full S_7 / A_7 is not
(A_7 is not PSL2(q), and composition factors of quotients of PSL2(O/n) are PSL2(q) or abelian).
usage: python3 -I r18_monogroup.py"""
import pickle, glob, collections, numpy as np
d = pickle.load(open('/mnt/project-files/fastmono/all_7_exact.pkl', 'rb'))
def ok(an):
    P = []
    for y in range(6):
        for k in (0, 1):
            for z in an[y][k]: P.append(np.array([1, 0], complex) if z is None else np.array([complex(z), 1]))
    P = np.array([v / np.linalg.norm(v) for v in P])
    G = np.abs(P[:, None, 0] * P[None, :, 1] - P[:, None, 1] * P[None, :, 0]) + 9 * np.eye(len(P))
    return G.min() > 1e-2
spread = [i for i, x in enumerate(d['all']) if ok(x[2])]
assert len(spread) == 9742
B = []
for f in sorted(glob.glob('e31/near/res2_7_7_[0-3]of4.pkl')): B += pickle.load(open(f, 'rb'))['bir']
nearq = set(spread[x[1]] for x in B)
cache = {}
def order(i):
    t = d['class'][i]
    if t not in cache:
        gens = [tuple(p) for p in t]; seen = {tuple(range(7))}; fr = [tuple(range(7))]
        while fr:
            g = fr.pop(); 
            for h in gens:
                k = tuple(h[g[i]] for i in range(7))
                if k not in seen: seen.add(k); fr.append(k)
        cache[t] = len(seen)
    return cache[t]
allc = collections.Counter(order(i) for i in spread); nc = collections.Counter(order(i) for i in nearq)
print('group order : #spread covers (9,742) ; #covers on the table side of near-candidates (%d)' % len(nearq))
for o in sorted(set(allc) | set(nc)): print('  ', o, allc[o], nc[o])
