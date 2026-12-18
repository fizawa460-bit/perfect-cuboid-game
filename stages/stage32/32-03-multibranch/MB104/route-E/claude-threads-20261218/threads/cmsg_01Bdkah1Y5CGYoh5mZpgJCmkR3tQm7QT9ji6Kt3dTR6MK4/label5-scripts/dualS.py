"""Theorem Z certificate with the C'-local credits of MIXED simplices (Lambda) included.
For lambda_sigma <= 1 (sigma notin Theta), kappa as in dualD.py:
  sum_sigma Z_U(f_sigma) >= sum_{sigma notin Theta}[lambda Phi + (1-lambda) Lambda_sigma] + sum_{t in Theta} Lambda_t
  and at a mixed simplex (one good corner, type u in Theta) the three pieces add up to exactly c_x (deficit 0).
Hence  L(U) <= V(U) + sum_{pure-bad x} d_x n_x^pure(U),  d = c - kappa, and per bad vertex over b (pure edges shared by 2,
pure faces by 3 bad vertices):   loss <= 1 + m * D',  D' = max_b ( d_b^+ + 1/2 sum_{e>b} d_e^+ + 1/3 sum_{f>b} d_f^+ ).
kappa = 0 (lambda = 0) gives D' = 3 + 2 + 8/3 = 23/3 (C').  We minimise D' by LP for each class of Theta."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import octa as g
from lp import lp_max
from consist import classes
from dualD import nbar, VERTS
P = g.pts
W8 = {'v': 1.0, 'e': 0.5, 'f': 1/3}
def solve(Theta, sigset=None):
    """sigset: the functions actually used (default all 24).  lambda_sigma <= 1 for used sigma notin Theta, = 0 for unused."""
    used = set(range(24)) if sigset is None else set(sigset)
    sig = [s for s in range(24) if s not in Theta and s in used]
    nl, nk = len(sig), 26
    NV = nl + 2 * nk + 1
    iL = lambda i: i; iK = lambda x: nl + x; iP = lambda x: nl + nk + x; iD = NV - 1
    Aeq, beq, Aub, bub = [], [], [], []
    for s in Theta:
        for x in range(26):
            if x == g.INF: continue
            r = np.zeros(NV)
            for i, sg in enumerate(sig):
                if x in g.FIX[g.mul(g.inv(sg), s)]: r[iL(i)] += 1
            r[iK(x)] -= 1; Aeq.append(r); beq.append(0)
    r = np.zeros(NV); r[iK(g.INF)] = 1
    for i in range(nl): r[iL(i)] -= 2
    for x in range(26):
        if x != g.INF: r[iK(x)] += 1
    Aeq.append(r); beq.append(0)
    for i in range(nl):
        r = np.zeros(NV); r[iL(i)] = 1; Aub.append(r); bub.append(1)
    cx = credit_vector(Theta, used)
    for x in range(26):
        r = np.zeros(NV); r[iP(x)] = -1; r[iK(x)] = -1; Aub.append(r); bub.append(-cx[x])
        r = np.zeros(NV); r[iP(x)] = -1; Aub.append(r); bub.append(0)
    for b in VERTS:
        r = np.zeros(NV)
        for x in nbar(b): r[iP(x)] = W8[g.KIND[P[x]]]
        r[iD] = -1; Aub.append(r); bub.append(0)
    c = np.zeros(NV); c[iD] = -1
    st, val, sol = lp_max(c, Aub, bub, Aeq, beq)
    if st != 'opt': return st, None, None
    return st, -val, {'lam': dict(zip(sig, np.round(sol[:nl], 4))), 'd': np.round([cx[x] - sol[iK(x)] for x in range(26)], 4)}
def credit_vector(Theta, used):
    """baseline c_x for the used function set (all 24: c_x = 3,1,2).  For a subset the baseline is type dependent;
    only the full S24 is treated here (assert)."""
    assert len(used) == 24
    return list(g.CX)
if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in range(2, nmax + 1):
        reps = classes(n); vals = []
        for T in reps:
            st, D, info = solve(T)
            vals.append((round(D, 4), tuple(sorted(g.order(t) for t in T))))
        vals.sort()
        hist = {}
        for v, _ in vals: hist[v] = hist.get(v, 0) + 1
        print("n=%d: %d classes; D' histogram %s ; max %.4f" % (n, len(reps), dict(sorted(hist.items())), vals[-1][0]), flush=True)
