"""Is the purely algebraic constraint set (Phi_sigma >= 0 for sigma not in Theta, sum_s W_s = n_x - n_inf) enough to
bound L'?  Test: can all Phi_sigma (sigma not in Theta) vanish simultaneously (real W)?  If yes, L' = Cred23(U) is
attainable algebraically and Theorem Z alone gives no loss bound beyond the trivial one."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import octa as g
XS = [x for x in range(26) if x != g.INF]
def system(Theta, N, ninf):
    n = len(Theta); nv = n * len(XS)
    col = {(si, x): si * len(XS) + j for si in range(n) for j, x in enumerate(XS)}
    rows, rhs = [], []
    for x in XS:                       # sum_s W_s(x) = N(x)
        r = np.zeros(nv); 
        for si in range(n): r[col[si, x]] = 1
        rows.append(r); rhs.append(N[x])
    for sg in range(24):
        if sg in Theta: continue
        r = np.zeros(nv)
        for si, s in enumerate(Theta):
            for x in g.FIX[g.mul(g.inv(sg), s)]:
                if x != g.INF: r[col[si, x]] += 1
        rows.append(r); rhs.append(-2 * ninf)       # Phi_sigma = 0
    return np.array(rows), np.array(rhs)
def classes(n):
    seen, reps = set(), []
    for rest in itertools.combinations([i for i in range(24) if i != g.ID], n - 1):
        T = (g.ID,) + rest
        canon = min(tuple(sorted(g.mul(h, g.mul(g.inv(a), g.mul(t, g.inv(h)))) for t in T)) for a in T for h in range(24))
        if canon in seen: continue
        seen.add(canon); reps.append(T)
    return reps
if __name__ == '__main__':
    random.seed(0)
    for n in range(2, 7):
        reps = classes(n); res = []
        for T in reps:
            ninf = 40; N = {x: random.randint(-10, 10) for x in XS}
            A, b = system(T, N, ninf)
            sol, *_ = np.linalg.lstsq(A, b, rcond=None)
            resid = np.abs(A @ sol - b).max()
            res.append((round(resid, 6), [g.order(t) for t in T]))
        ok = sum(1 for r, _ in res if r < 1e-7)
        print("n=%d: %d classes; all-Phi=0 solvable (generic N) in %d; residuals of the others: %s"
              % (n, len(reps), ok, sorted(set(r for r, _ in res if r >= 1e-7))[:6]))
