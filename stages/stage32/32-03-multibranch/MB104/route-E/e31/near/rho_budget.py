"""E31 section 23: second budget from the cubic differentials eta_i = p_i^*(dw^3/(w^5-w)) = W_i^3/U_i dz^3.
rho = eta_2/eta_1.  Numerator N = W2^3 U1 - W1^3 U2 (degree 12n-6) vanishes at rho=1 points and at forced points
(shared cone: order>=1, >=2 if residues agree; shared double: order>=3).  D = a0 b1 - a1 b0 (F_i = R o p_i, degree 8n)
vanishes where F1 = F2.  We count, for each near-candidate: roots of D and N away from special points, and how many
non-special roots of D are also roots of N (= contact of order >= 2 of F1, F2 at a non-special point).
usage: python3 rho_budget.py near.pkl all_n.pkl
"""
import sys, pickle, collections, numpy as np
from numpy.polynomial import polynomial as Pl
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
rng = np.random.default_rng(5); G = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
def comp(p, A):          # P(A00 s + A01, A10 s + A11) homogeneous of degree n -> poly in s (ascending)
    n = len(p) - 1; x = np.array([A[0, 1], A[0, 0]]); y = np.array([A[1, 1], A[1, 0]]); out = np.zeros(1, complex)
    for m in range(n + 1):
        out = Pl.polyadd(out, p[m] * Pl.polymul(Pl.polypow(x, m), Pl.polypow(y, n - m)))
    return out
def pts(an, A):          # special points (t-coordinates) -> s
    Ai = np.linalg.inv(A); out = []
    for y in range(6):
        for k in (0, 1):
            for z in an[y][k]:
                v = Ai @ (np.array([1, 0], complex) if z is None else np.array([z, 1], complex)); out.append((v[0] / v[1], y // 2, 'ov'[k]))
    return out
res = collections.Counter(); ex = []
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]; n = len(p1) - 1
    raw = np.array([z for y in range(6) for k in (0, 1) for z in an1[y][k] if z is not None])
    cen = raw.mean(); rad = np.sqrt(np.mean(np.abs(raw - cen) ** 2)) * 1.3
    A1 = np.array([[rad * np.exp(0.37j), cen], [0, 1]]); A2 = M @ A1
    P1, Q1, P2, Q2 = comp(p1, A1), comp(q1, A1), comp(p2, A2), comp(q2, A2)
    W = lambda P, Q: Pl.polysub(Pl.polymul(Pl.polyder(P), Q), Pl.polymul(P, Pl.polyder(Q)))
    U = lambda P, Q: Pl.polymul(Pl.polymul(P, Q), Pl.polysub(Pl.polypow(P, 4), Pl.polypow(Q, 4)))
    W1, W2, U1, U2 = W(P1, Q1), W(P2, Q2), U(P1, Q1), U(P2, Q2)
    N = Pl.polysub(Pl.polymul(Pl.polypow(W2, 3), U1), Pl.polymul(Pl.polypow(W1, 3), U2))
    a0 = Pl.polyadd(Pl.polypow(P1, 4), Pl.polypow(Q1, 4)); a1 = Pl.polymul(Pl.polypow(P1, 2), Pl.polypow(Q1, 2))
    b0 = Pl.polyadd(Pl.polypow(P2, 4), Pl.polypow(Q2, 4)); b1 = Pl.polymul(Pl.polypow(P2, 2), Pl.polypow(Q2, 2))
    Dd = Pl.polysub(Pl.polymul(a0, b1), Pl.polymul(a1, b0))
    S = pts(an1, A1) + pts(an2, A2); Sp = np.array([x[0] for x in S])
    sep = np.min(np.abs(Sp[:, None] - Sp[None, :]) + 9 * np.eye(len(Sp)) + 9 * (np.abs(Sp[:, None] - Sp[None, :]) < 1e-6))
    if sep < 1e-2 or any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): res[('cluster', om)] += 1; continue
    tol = 1e-3 * sep
    def nonspecial(r): return r[np.min(np.abs(r[:, None] - Sp[None, :]), 1) > tol]
    import mpmath as mp
    def roots(c):
        c = [complex(x) for x in c[::-1]]
        return np.array([complex(r) for r in mp.polyroots(c, maxsteps=200, extraprec=200)])
    rD = roots(Dd); rN = roots(N)
    nD, nN = nonspecial(rD), nonspecial(rN)
    both = int(np.sum(np.min(np.abs(nD[:, None] - nN[None, :]), 1) < 1e-4)) if len(nD) and len(nN) else 0
    # degree of rho = number of its zeros (as a function) = deg N - (common zeros of the two terms) ; report non-special N roots
    key = ('spread', om, len(rD), len(nD), len(rN), len(nN), both)
    res[key] += 1
print('n=%d  (spread, |Omega|, deg D=8n, D roots off special pts, deg N=12n-6, N roots off special pts, D&N common off special) : count' % n)
for k in sorted(res, key=str): print(k, res[k])
