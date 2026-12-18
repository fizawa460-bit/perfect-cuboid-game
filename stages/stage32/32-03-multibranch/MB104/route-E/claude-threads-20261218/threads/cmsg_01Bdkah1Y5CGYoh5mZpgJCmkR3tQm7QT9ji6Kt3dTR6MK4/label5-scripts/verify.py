"""Exact (Fraction) re-verification of the LP certificates of dualS.py, and a description of each class.
For each class Theta (n = 2, 3, 4): take the LP's lambda, round to small-denominator fractions, check
 (i) lambda_sigma <= 1;  (ii) kappa_x := sum_{sigma notin Theta, sigma^-1 s in Stab(x)\1} lambda_sigma is the same for all s in Theta (x != inf);
 (iii) D' recomputed exactly;  (iv) random-W identity  sum lambda Phi = sum_x kappa_x n_x  (Phi without delta).
Also: rank test for 'free' classes (the map W -> (Phi_sigma)_{sigma notin Theta} on {sum_s W_s = N} is onto)."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import octa as g
from consist import classes, system, XS
from dualS import solve, W8
from dualD import nbar, VERTS
P = g.pts
def describe(T):
    """invariants: for the pairwise quotients s^-1 t: (order, kind of fixed points)"""
    out = []
    for i in range(len(T)):
        for j in range(i + 1, len(T)):
            q = g.mul(g.inv(T[i]), T[j]); out.append("%d%s" % (g.order(q), g.KIND[P[g.FIX[q][0]]]))
    return ",".join(sorted(out))
def exact_check(T, lam):
    lamF = {s: Fr(float(v)).limit_denominator(240) for s, v in lam.items()}
    assert all(v <= 1 for v in lamF.values())
    kap = {}
    for x in range(26):
        if x == g.INF: continue
        vals = set()
        for s in T:
            vals.add(sum((lamF[sg] for sg in lamF if x in g.FIX[g.mul(g.inv(sg), s)]), Fr(0)))
        if len(vals) != 1: return None
        kap[x] = vals.pop()
    kap[g.INF] = 2 * sum(lamF.values()) - sum(kap.values())
    d = {x: g.CX[x] - kap[x] for x in range(26)}
    Dp = max(sum((W8[g.KIND[P[x]]] if g.KIND[P[x]] != 'e' else Fr(1, 2)) * max(Fr(0), d[x]) if g.KIND[P[x]] == 'e'
                 else (Fr(1, 3) if g.KIND[P[x]] == 'f' else Fr(1)) * max(Fr(0), d[x]) for x in nbar(b)) for b in VERTS)
    # random identity
    for _ in range(5):
        W = {(s, x): random.randint(-9, 9) for s in T for x in range(26)}
        for s in T: W[s, g.INF] = 0
        ninf = random.randint(20, 60)
        nx = {x: ninf + sum(W[s, x] for s in T) for x in range(26)}
        lhs = sum(lamF[sg] * (2 * ninf + sum(W[s, x] for s in T for x in g.FIX[g.mul(g.inv(sg), s)])) for sg in lamF)
        rhs = sum(kap[x] * nx[x] for x in range(26))
        assert lhs == rhs, (lhs, rhs)
    return Dp, d
def free(T):
    N = {x: 0 for x in XS}; A, b = system(T, N, 0)
    return np.linalg.matrix_rank(A) == A.shape[0]
if __name__ == '__main__':
    random.seed(3)
    for n in (2, 3, 4):
        print("n = %d" % n)
        rows = []
        for T in classes(n):
            st, D, info = solve(T)
            ex = exact_check(T, info['lam'])
            rows.append((ex[0] if ex else None, D, describe(T), free(T)))
        rows.sort(key=lambda r: (r[1], r[2]))
        for Dp, D, desc, fr in rows:
            print("   D'=%-8s (LP %.4f)  free=%-5s  pairs s^-1t: %s" % (Dp, D, fr, desc))
