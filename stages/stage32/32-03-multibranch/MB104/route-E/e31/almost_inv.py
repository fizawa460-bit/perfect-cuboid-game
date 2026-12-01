"""For each slack-0 cover p (cov_n_*.pkl), find Mobius maps mu != id with large |mu(O) cap O|,
O = cone set (simple preimages of B, 2n+4 points). Records max overlap among mu with mu(O) != O,
and the symmetric covers (mu(O) = O, mu != id). Labels are kept to check label-compatibility.
"""
import sys, pickle, glob, itertools, numpy as np

BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
LAB = [0, 0, 1, 1, 2, 2]   # e, e, b, b, a, a
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j


def mob(v):
    return (v - R1) / (v - R2)


def cone_set(p, q, n):
    pts, labs = [], []
    for k, (bn, bd) in enumerate(BP):
        poly = bd * p - bn * q          # ascending coefficients
        c = np.trim_zeros(poly, 'b')
        deg = len(c) - 1
        roots = list(np.roots(c[::-1])) if deg > 0 else []
        # cluster
        used = [False] * len(roots)
        for i, r in enumerate(roots):
            if used[i]:
                continue
            m = 1
            for j in range(i + 1, len(roots)):
                if not used[j] and abs(roots[j] - r) < 1e-4 * (1 + abs(r)):
                    used[j] = True; m += 1
            if m == 1:
                pts.append(mob(r)); labs.append(LAB[k])
        if n - deg == 1:
            pts.append(1 + 0j); labs.append(LAB[k])   # mob(inf) = 1
    return np.array(pts), np.array(labs)


def cr(a, b, c, d):
    return ((a - c) * (b - d)) / ((a - d) * (b - c))


def mob_from(s, t):
    """matrix of Mobius sending s1,s2,s3 -> t1,t2,t3"""
    def to01inf(z):
        z1, z2, z3 = z
        return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
    S = to01inf(s); T = to01inf(t)
    return np.linalg.inv(T) @ S


def apply(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def analyse(O, L, tol=1e-6):
    m = len(O)
    idx = np.array(list(itertools.permutations(range(m), 4)))
    CR = cr(O[idx[:, 0]], O[idx[:, 1]], O[idx[:, 2]], O[idx[:, 3]])
    order = np.argsort(CR.real)
    CRs = CR[order]
    best = (0, None); sym = 0; seen = set()
    for src in itertools.combinations(range(min(6, m)), 4):
        c0 = cr(*O[list(src)])
        lo = np.searchsorted(CRs.real, c0.real - tol * (1 + abs(c0)))
        hi = np.searchsorted(CRs.real, c0.real + tol * (1 + abs(c0)))
        for kk in range(lo, hi):
            if abs(CRs[kk] - c0) > tol * (1 + abs(c0)):
                continue
            tgt = idx[order[kk]]
            M = mob_from(O[list(src[:3])], O[list(tgt[:3])])
            M = M / np.sqrt(np.linalg.det(M))
            img = apply(M, O)
            D = np.abs(img[:, None] - O[None, :])
            hit = D.min(1) < 1e-5
            nh = int(hit.sum())
            if np.max(np.abs(img - O)) < 1e-7:
                continue
            labok = min(sum(1 for i in range(m) if hit[i] and L[i] != pi[L[D[i].argmin()]]) for pi in itertools.permutations(range(3)))
            if nh == m:
                sym += 1
                continue
            if m - nh <= 3:
                PAIRS.add((m - nh, labok))
            if (nh, -labok) > (best[0], -(best[1] if best[1] is not None else 99)):
                best = (nh, labok)
    return best, sym


if __name__ == '__main__':
    files = sys.argv[1:]
    hist = {}
    ALLP = {}; EX = {}
    worst = []
    for f in files:
        d = pickle.load(open(f, 'rb')); n = d['n']
        for ci, (x, aut) in enumerate(d['covers']):
            p, q = np.array(x[:n + 1]), np.array(x[n + 1:])
            O, L = cone_set(p, q, n)
            if len(O) != 2 * n + 4:
                print('BAD cone count', f, ci, len(O)); continue
            global PAIRS
            PAIRS = set()
            (nh, labok), sym = analyse(O, L)
            for pr in PAIRS:
                ALLP[pr] = ALLP.get(pr, 0) + 1
                if pr in ((1, 2), (2, 0), (1, 0), (2, 1), (1, 1)):
                    EX.setdefault(pr, []).append((f, ci))
            key = (2 * n + 4 - nh, labok, sym > 0)
            hist[key] = hist.get(key, 0) + 1
            if 2 * n + 4 - nh <= 3:
                worst.append((f, ci, nh, labok, sym))
        print(f, 'done', flush=True)
    print('histogram (missing points = |O| - max overlap, label-ok, has symmetry): count')
    for k in sorted(hist):
        print(k, hist[k])
    print('covers having some mu with (missing, mismatches):')
    for k in sorted(ALLP): print(k, ALLP[k])
    for k in EX: print('examples', k, EX[k][:5])
    print('covers with <= 3 missing:', len(worst))
    for w in worst[:50]:
        print(w)
