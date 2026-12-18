"""Refine: uniform twist near l0/4, and alternating twists (adversary varies tau by generation)."""
import math, numpy as np
import tree_erosion as M
N, C, l0 = M.N, M.C, M.l0
def speed_seq(taus, flips, n=200):
    f = np.zeros(N); vals = []
    for it in range(n):
        ti = taus[it % len(taus)]; fl = flips[it % len(flips)]
        g = np.roll(f, ti)
        if fl: g = g[(-np.arange(N)) % N]
        cand = (C + g[None, :]).min(axis=1)
        f = np.minimum(cand, np.roll(cand, N // 2)); vals.append(f.min())
    return (vals[-1] - vals[-61]) / 60
best = (0, None)
for ti in range(40, 81):
    D = speed_seq([ti], [0])
    if D > best[0]: best = (D, ti)
print("uniform: max D=%.4f at tau=%.4f -> rate %.4f" % (best[0], best[1] * l0 / N, math.log(2) / best[0]))
best2 = (0, None)
for a in range(0, N // 2 + 1, 10):
    for b in range(0, N // 2 + 1, 10):
        for fa in (0, 1):
            for fb in (0, 1):
                D = speed_seq([a, b], [fa, fb])
                if D > best2[0]: best2 = (D, (a, b, fa, fb))
print("period-2 twists: max D=%.4f at %s -> rate %.4f" % (best2[0], best2[1], math.log(2) / best2[0]))
