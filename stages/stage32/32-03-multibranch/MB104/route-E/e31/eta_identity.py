"""E31 section 18: check the exact identity
   Res_c eta = p'(c)^2 / f6'(p(c)) = kappa * prod_{beta in V} (c - beta) / prod_{c' in O, c' != c} (c - c')
for eta = p^* (dw^3 / (w^5 - w)), V = double points of p over B, O = cone points (t-chart, all finite).
usage: python3 -I eta_identity.py MAXCOV FILE...
"""
import sys, pickle, numpy as np
exec(open(__file__.replace('eta_identity.py', 'scale_gap.py')).read().split("if __name__")[0])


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





def res_eta(p, q, t, k):
    def f(tt):
        v = v_of_t(tt); num = np.polyval(p[::-1], v); den = np.polyval(q[::-1], v)
        return den / num if k == 1 else num / den
    h = 1e-4 * (1 + abs(t))
    d = (f(t - 2 * h) - 8 * f(t - h) + 8 * f(t + h) - f(t + 2 * h)) / (12 * h)
    b = [0, 0, 1, -1, 1j, -1j][k]
    return d * d / (5 * b ** 4 - 1)


worst = 0; ALL = []
for fn in sys.argv[2:]:
    d = pickle.load(open(fn, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n); V = branch(p, q, n)
        if len(O) != 2 * n + 4 or len(V) != 2 * n - 2:
            continue
        S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9)
        if S.min() < 1e-3:
            continue
        R = np.array([res_eta(p, q, t, k) for t, k in zip(O, K)])
        F = np.array([np.prod(c - V) / np.prod([c - c2 for c2 in O if c2 != c]) for c in O])
        kap = R / F
        spread = np.abs(kap / kap[0] - 1).max()
        worst = max(worst, spread); ALL.append(spread)
        if spread > 1e-4: print("BAD", fn, ci, "%.1e" % spread, "minsep %.1e" % S.min(), "min|O-V| %.1e" % np.abs(O[:, None] - V[None, :]).min())
    print(fn.split('/')[-1], 'max relative spread of kappa so far %.2e' % worst, flush=True)
A = np.array(ALL)
print('covers', len(A), 'median spread %.1e' % np.median(A), '90%% %.1e' % np.quantile(A, 0.9), 'max %.1e' % A.max(),
      'count >1e-6:', int((A > 1e-6).sum()))
