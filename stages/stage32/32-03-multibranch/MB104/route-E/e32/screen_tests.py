"""E32 screening tests on near-candidates (birational pairs with small |Omega|).
usage: python3 -I screen_tests.py near.pkl all_n.pkl
For each candidate (fi, qi, M, om, j, h, ii, jj):
 (e) octahedral non-B special points: common points of p1^{-1}(C) and (p2 o M)^{-1}(C), C = 8 face centres (C3)
     or 12 edge midpoints (C2); same-point and any-point counts.
 (d) common symmetry: Mobius maps tau != id of V0 with tau(O1)=O1 and tau(O2)=O2 (as point sets).
"""
import sys, pickle, collections, itertools, numpy as np
from numpy.polynomial import polynomial as Pl
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
def comp(p, A):
    n = len(p) - 1; x = np.array([A[0, 1], A[0, 0]]); y = np.array([A[1, 1], A[1, 0]]); out = np.zeros(1, complex)
    for m in range(n + 1): out = Pl.polyadd(out, p[m] * Pl.polymul(Pl.polypow(x, m), Pl.polypow(y, n - m)))
    return out
C3 = np.roots([1, 0, 0, 0, 14, 0, 0, 0, 1]); C2 = np.roots([1, 0, 0, 0, -33, 0, 0, 0, -33, 0, 0, 0, 1])
def pre(P, Q, cs):
    out = []
    for k, c in enumerate(cs):
        for r in np.roots(Pl.polysub(P, c * Q)[::-1]): out.append((r, k))
    return out
def chord(a, b): return abs(a - b) / np.sqrt((1 + abs(a) ** 2) * (1 + abs(b) ** 2))
def odd_pts(an, Minv=None):
    o = []
    for y in range(6):
        for z in an[y][0]:
            v = np.array([1, 0], complex) if z is None else np.array([z, 1], complex)
            if Minv is not None: v = Minv @ v
            o.append(v[0] / v[1] if abs(v[1]) > 1e-14 else 1e14)
    return np.array(o)
def mob3(z, w):  # Mobius sending z0,z1,z2 -> w0,w1,w2 (finite)
    def T(a):  # sends a0->0, a1->inf, a2->1
        return np.array([[a[2] - a[1], -a[0] * (a[2] - a[1])], [a[2] - a[0], -a[1] * (a[2] - a[0])]])
    return np.linalg.inv(T(w)) @ T(z)
def app(M, z): return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
def setmatch(A, B, tol):
    return all(min(chord(a, b) for b in B) < tol for a in A)
res = collections.Counter(); sym = collections.Counter(); tol = 1e-6; done = 0
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): res['skip_inf'] += 1; continue
    I = np.eye(2, dtype=complex)
    P1, Q1 = comp(p1, I), comp(q1, I); P2, Q2 = comp(p2, M), comp(q2, M)
    out = []
    for name, C in (('C3', C3), ('C2', C2)):
        A = pre(P1, Q1, C); B = pre(P2, Q2, C)
        same = sum(1 for (a, k) in A for (b, l) in B if k == l and chord(a, b) < tol)
        anyc = sum(1 for (a, k) in A for (b, l) in B if chord(a, b) < tol)
        out.append((name, same, anyc))
    res[(om, j, h) + tuple(x for t in out for x in t[1:])] += 1
    O1 = odd_pts(an1); O2 = odd_pts(an2, np.linalg.inv(M))
    if np.max(np.abs(O2)) > 1e12: sym['skip'] += 1; continue
    ns = 0
    for tr in itertools.permutations(range(len(O1)), 3):
        if tr == (0, 1, 2): continue
        T = mob3(O1[:3], O1[list(tr)])
        if setmatch(app(T, O1), O1, tol) and setmatch(app(T, O2), O2, tol): ns += 1
    sym[(om, j, h, ns)] += 1
    done += 1
print('candidates', len(bir), 'done', done)
print('(e) (|Omega|, j, h, C3 same, C3 any, C2 same, C2 any) : count')
for k in sorted(res, key=str): print('  ', k, res[k])
print('(d) (|Omega|, j, h, #nontrivial common Mobius symmetries of (O1,O2)) : count')
for k in sorted(sym, key=str): print('  ', k, sym[k])
