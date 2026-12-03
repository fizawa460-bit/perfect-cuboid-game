"""E32 §10: type of the common holomorphic symmetries tau of near-candidates.
For tau with tau(O1)=O1, tau(O2)=O2 (sets): order of tau; s_i = permutation of the 6 points of B induced by tau on the
fibres of p1 and of p2 o M (tau maps p_i^{-1}(b) to p_i^{-1}(s_i b)); whether s_i is an element of Aut(B) (octahedral);
order of s_i; whether s1 = s2; fixed points of tau on V0 and whether they are cone / double points.
usage: python3 -I s1_symtype.py near.pkl all_n.pkl"""
import sys, pickle, collections, itertools, numpy as np
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/slack0/numeric-upto5-20261118')
from common import AUT
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
AUTP = {perm: M for M, perm in AUT}
def chord(a, b): return np.abs(a - b) / np.sqrt((1 + np.abs(a) ** 2) * (1 + np.abs(b) ** 2))
def fibres(an, Minv=None):
    out = []
    for y in range(6):
        for k in (0, 1):
            for z in an[y][k]:
                v = np.array([1, 0], complex) if z is None else np.array([complex(z), 1])
                if Minv is not None: v = Minv @ v
                out.append((v[0] / v[1] if abs(v[1]) > 1e-14 else 1e14, y, k))
    return out
def T3(a): return np.array([[a[2] - a[1], -a[0] * (a[2] - a[1])], [a[2] - a[0], -a[1] * (a[2] - a[0])]])
def app(M, z): return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
tol = 1e-6
def induced(T, F):
    P = np.array([f[0] for f in F]); s = {}
    for z, y, k in F:
        w = app(T, z); d = chord(w, P); i = int(d.argmin())
        if d[i] > tol or F[i][2] != k: return None
        if s.setdefault(y, F[i][1]) != F[i][1]: return None
    return tuple(s[y] for y in range(6))
def order(T):
    A = T / np.sqrt(np.linalg.det(T)); X = A.copy()
    for m in range(1, 49):
        if abs(X[0, 1]) + abs(X[1, 0]) < 1e-6 * abs(X[0, 0]) and abs(X[0, 0] - X[1, 1]) < 1e-6 * abs(X[0, 0]): return m
        X = X @ A
    return 0
def porder(p):
    q = tuple(range(6)); m = 0
    while True:
        q = tuple(p[i] for i in q); m += 1
        if q == tuple(range(6)): return m
stat = collections.Counter()
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): stat['skip'] += 1; continue
    F1 = fibres(an1); F2 = fibres(an2, np.linalg.inv(M))
    if max(abs(f[0]) for f in F2) > 1e12: stat['skip'] += 1; continue
    O1 = np.array([f[0] for f in F1 if f[2] == 0])
    found = set()
    for tr in itertools.permutations(range(len(O1)), 3):
        if tr == (0, 1, 2): continue
        T = np.linalg.inv(T3(O1[list(tr)])) @ T3(O1[:3])
        s1 = induced(T, F1)
        if s1 is None: continue
        s2 = induced(T, F2)
        if s2 is None: continue
        found.add((order(T), s1 in AUTP, porder(s1), s2 in AUTP, porder(s2), s1 == s2))
    if not found: stat[(om, j, h, 'none')] += 1
    for f in found: stat[(om, j, h) + f] += 1
print('candidates', len(bir))
print('(|Om|, j, h, ord tau, s1 in Aut(B), ord s1, s2 in Aut(B), ord s2, s1==s2) : #(candidate, symmetry type)')
for k in sorted(stat, key=str): print('  ', k, stat[k])
