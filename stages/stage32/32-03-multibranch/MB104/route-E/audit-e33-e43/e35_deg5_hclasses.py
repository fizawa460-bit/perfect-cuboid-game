"""Audit: own computation of H = number of orientation-preserving Mobius maps that preserve the cone-point set (E35's Galois-invariant
refinement), at double precision (tolerance 1e-7 relative), for every cover of all_5.pkl.  Output: (type, H) -> class size.
usage: python3 -I e35_deg5_hclasses.py all_5.pkl out.pkl"""
import sys, pickle, itertools, collections
import numpy as np
D = pickle.load(open(sys.argv[1], 'rb'))['all']
def cone(e):
    an = e[2]; pts = []
    for y in range(6):
        for z in an[y][0]:
            pts.append(None if z is None else complex(z))
    return pts
def tr(z):   # move infinity away: z -> 1/(z - c)
    return z
def H(e):
    pts = cone(e)
    if any(z is None for z in pts):
        c = 0.37 + 0.21j; pts = [1e9 if z is None else z for z in pts]
    # apply random Mobius to avoid infinity issues
    m = np.array([[0.7 + 0.2j, 0.3 - 0.1j], [0.2 + 0.5j, 1.1 - 0.4j]])
    P = np.array([(m[0, 0] * z + m[0, 1]) / (m[1, 0] * z + m[1, 1]) for z in pts])
    n = len(P); cnt = 0
    def cr_map(a, b, c):   # Mobius sending a,b,c -> 0,1,inf as matrix
        return np.array([[b - c, -a * (b - c)], [b - a, -c * (b - a)]])
    base = (0, 1, 2); A = cr_map(*P[list(base)])
    for t in itertools.permutations(range(n), 3):
        Bm = cr_map(*P[list(t)])
        M = np.linalg.inv(Bm) @ A     # sends P[base] -> P[t]
        img = (M[0, 0] * P + M[0, 1]) / (M[1, 0] * P + M[1, 1])
        d = np.abs(img[:, None] - P[None, :]); ok = (d.min(axis=1) < 1e-7 * (1 + np.abs(P))).all()
        if ok: cnt += 1
    return cnt
res = {}
for i, e in enumerate(D): res[i] = (tuple(len(e[2][y][1]) for y in range(6)), H(e))
pickle.dump(res, open(sys.argv[2], 'wb'))
c = collections.Counter((t, h) for t, h in res.values())
print(sorted(collections.Counter((h, n) for (t, h), n in c.items()).items()))
