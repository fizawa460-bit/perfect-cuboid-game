"""Best algebraic loss certificate from Theorem Z for a net with type set Theta (|Theta| = n).
For lambda_sigma <= 1 (sigma not in Theta) with  sum_{sigma notin Theta, sigma^-1 s in Stab(x)\1} lambda_sigma = kappa_x
independent of s in Theta (x != inf), Phi_sigma >= 0 gives
    sum_{sigma notin Theta} Phi_sigma >= sum_sigma lambda_sigma Phi_sigma = sum_x kappa_x n_x(U)   (kappa_inf := 2 sum lambda - sum_{x!=inf} kappa_x)
hence  L'_U <= sum_x d_x n_x(U),  d_x = c_x - kappa_x,  and the loss of a bad vertex over b is <= 1 + m * D,
    D := max_b sum_{x in Nbar(b)} d_x^+     (Nbar(b) = b, its 4 edge midpoints, its 4 face centres; mixed simplices charged in full).
We minimise D by LP.  n = 2 must give D = 1 (sub-label4)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import octa as g
from lp import lp_max
from consist import classes
P = g.pts
def nbar(b):
    vb = np.array(P[b])
    return [x for x in range(26) if (x == b) or (g.KIND[P[x]] in 'ef' and np.dot(vb, np.array(P[x])) > 0)]
VERTS = [x for x in range(26) if g.KIND[P[x]] == 'v']
assert all(len(nbar(b)) == 9 for b in VERTS)
def solve(Theta, impose_inf=False):
    sig = [s for s in range(24) if s not in Theta]
    nl, nk = len(sig), 26
    # variables: lambda (nl), kappa (26), p (26), D (1)
    NV = nl + 2 * nk + 1
    iL = lambda i: i; iK = lambda x: nl + x; iP = lambda x: nl + nk + x; iD = NV - 1
    Aeq, beq, Aub, bub = [], [], [], []
    for s in Theta:
        for x in range(26):
            if x == g.INF and not impose_inf: continue
            r = np.zeros(NV)
            for i, sg in enumerate(sig):
                if x in g.FIX[g.mul(g.inv(sg), s)]: r[iL(i)] += 1
            r[iK(x)] -= 1; Aeq.append(r); beq.append(0)
    # kappa_inf = 2 sum lambda - sum_{x != inf} kappa_x
    r = np.zeros(NV); r[iK(g.INF)] = 1
    for i in range(nl): r[iL(i)] -= 2
    for x in range(26):
        if x != g.INF: r[iK(x)] += 1
    Aeq.append(r); beq.append(0)
    for i in range(nl):
        r = np.zeros(NV); r[iL(i)] = 1; Aub.append(r); bub.append(1)
    for x in range(26):                  # p_x >= c_x - kappa_x, p_x >= 0
        r = np.zeros(NV); r[iP(x)] = -1; r[iK(x)] = -1; Aub.append(r); bub.append(-g.CX[x])
        r = np.zeros(NV); r[iP(x)] = -1; Aub.append(r); bub.append(0)
    for b in VERTS:
        r = np.zeros(NV)
        for x in nbar(b): r[iP(x)] = 1
        r[iD] = -1; Aub.append(r); bub.append(0)
    c = np.zeros(NV); c[iD] = -1
    st, val, sol = lp_max(c, Aub, bub, Aeq, beq)
    if st != 'opt': return st, None, None
    return st, -val, {'lam': dict(zip(sig, sol[:nl])), 'd': [g.CX[x] - sol[iK(x)] for x in range(26)]}
if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in range(2, nmax + 1):
        reps = classes(n); vals = []
        for T in reps:
            st, D, info = solve(T)
            vals.append((round(D, 4) if D is not None else st, tuple(sorted(g.order(t) for t in T))))
        Ds = [v for v, _ in vals if not isinstance(v, str)]
        print("n=%d: %d classes; D per class: %s" % (n, len(reps), sorted(vals)), flush=True)
        print("   max D = %s  (trivial D = 15: 3 + 4*1 + 4*2)" % max(Ds), flush=True)
