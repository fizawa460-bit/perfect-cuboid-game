"""E31 section 13: the 'hidden' Mobius maps of section 12 (s = 1 at three cone points, not a symmetry).
For each, count: cone points hit (mu(c) in O), branch points hit (mu(beta) in Br, Br = double points of p over B),
and the complex 1-jet ratio at the matched cone points (phase included, up to the octahedral stabilizer).
usage: python3 -I hidden_maps.py MAXCOV FILE...
"""
import sys, pickle, itertools, numpy as np
exec(open(__file__.replace('hidden_maps.py', 'scale_gap.py')).read().split("if __name__")[0])


def branch(p, q, n):
    out = []
    for k, (bn, bd) in enumerate(BP):
        c = np.trim_zeros(bd * p - bn * q, 'b'); deg = len(c) - 1
        roots = list(np.roots(c[::-1])) if deg > 0 else []
        used = [False] * len(roots)
        for i, r in enumerate(roots):
            if used[i]:
                continue
            grp = [r]
            for j in range(i + 1, len(roots)):
                if not used[j] and abs(roots[j] - r) < 1e-4 * (1 + abs(r)):
                    used[j] = True; grp.append(roots[j])
            if len(grp) == 2:
                rr = np.mean(grp); out.append((rr - R1) / (rr - R2))
        if n - deg == 2:
            out.append(1 + 0j)
    return np.array(out)


stats = {}
for f in sys.argv[2:]:
    d = pickle.load(open(f, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n); Br = branch(p, q, n)
        if len(O) != 2 * n + 4 or len(Br) != 2 * n - 2:
            continue
        Nn = np.array([normder(p, q, t, k) for t, k in zip(O, K)])
        m = len(O); tg = np.array(list(itertools.permutations(range(m), 3)))
        seen = set()
        for src in itertools.combinations(range(5), 3):
            M = mob_many(O[list(src)], O[tg])
            for i in range(len(tg)):
                if (tg[i] == np.array(src)).all():
                    continue
                Mi = M[i]; Mi = Mi / np.sqrt(np.linalg.det(Mi))
                ap = lambda z: (Mi[0, 0] * z + Mi[0, 1]) / (Mi[1, 0] * z + Mi[1, 1])
                img = ap(O); D = np.abs(img[:, None] - O[None, :]).min(1)
                hit = D < 1e-7
                if hit.all():
                    continue
                dmu = np.abs(1 / (Mi[1, 0] * O + Mi[1, 1]) ** 2)
                j = np.abs(img[:, None] - O[None, :]).argmin(1)
                ls = np.abs(np.log(Nn[j] * dmu / Nn))
                if ls[hit].max() > 1e-8:
                    continue
                key = tuple(np.round(img, 6))
                if key in seen:
                    continue
                seen.add(key)
                bh = (np.abs(ap(Br)[:, None] - Br[None, :]).min(1) < 1e-6).sum() if len(Br) else 0
                st = (n, int(hit.sum()), int(bh))
                stats[st] = stats.get(st, 0) + 1
for k in sorted(stats):
    print('n=%d cone_hits=%d (of %d) branch_hits=%d (of %d): %d maps' % (k[0], k[1], 2 * k[0] + 4, k[2], 2 * k[0] - 2, stats[k]))
