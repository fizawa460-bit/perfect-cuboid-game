"""E37 AI-check: label multiplicities of the matched set (e/b/a = axes {0,inf},{+-1},{+-i}) and how many matched
points per vertex of B, for near-candidates; spread vs clustered. usage: python3 -I label_hist.py all_n.pkl near.pkl..."""
import sys, pickle, collections, numpy as np
D = pickle.load(open(sys.argv[1], 'rb')); bir = []
for f in sys.argv[2:]: bir += pickle.load(open(f, 'rb'))
BL = [0, 0, 1, 1, 2, 2]
def odd(an):
    ys = []; P = []
    for y in range(6):
        for z in an[y][0]: ys.append(y)
        for k in (0, 1):
            for z in an[y][k]:
                w = np.array((1, 0) if z is None else (z, 1), complex); P.append(w / np.linalg.norm(w))
    P = np.array(P); d = np.abs(P[:, None, 0] * P[None, :, 1] - P[:, None, 1] * P[None, :, 0]) + 9 * np.eye(len(P))
    return ys, d.min()
c = collections.Counter(); cache = {}
for (fi, qi, M, om, j, h, ii, jj) in bir:
    if ('r', fi) not in cache: cache[('r', fi)] = odd(D['reps'][fi][2])
    if ('a', qi) not in cache: cache[('a', qi)] = odd(D['all'][qi][2])
    ys1, m1 = cache[('r', fi)]; ys2, m2 = cache[('a', qi)]
    keep = [(a, b) for a, b in zip(ii, jj) if BL[ys1[a]] == BL[ys2[b]]]
    lab = sorted(collections.Counter(BL[ys1[a]] for a, _ in keep).values(), reverse=True)
    vert = max(collections.Counter(ys1[a] for a, _ in keep).values())
    v1 = [ys1[a] for a, _ in keep]; v2 = [ys2[b] for _, b in keep]
    samev = sum(a == b for a, b in zip(v1, v2))
    c[('spread' if min(m1, m2) >= 1e-2 else 'clustered', 'j', len(keep), 'labels', tuple(lab), 'max/vertex', vert)] += 1
for k in sorted(c, key=str): print(k, c[k])
