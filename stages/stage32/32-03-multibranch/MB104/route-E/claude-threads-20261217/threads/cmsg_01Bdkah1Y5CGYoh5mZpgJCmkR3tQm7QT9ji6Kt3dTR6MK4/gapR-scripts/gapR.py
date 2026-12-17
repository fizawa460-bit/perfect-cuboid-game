r"""sub-gapR.md: R-dependent gap thresholds.  Run from anywhere:  python3 gapR.py   (needs ../tight-scripts, /home/user/work/chain22.py)
Gap lemma (sub-shellK 3): b at distance R from an anchor p of P, t = r - R in (0, l]:
   cos psi*(t,R) = [coth R (cosh l - cosh t) - sinh t] / sinh l ;  tau_n(R) = inf{t : psi* > 22.5 n deg}.
Horocyclic limit R -> oo:  cos psi* = (cosh l - e^t)/sinh l,  tau_n(oo) = log(cosh l - sinh l cos(22.5 n deg)).
Lemma (proved): 0 <= tau_n(R) - tau_n(oo) <= (coth R - 1)(cosh l - 1)    [difference of cos psi* <= (coth R - 1) tanh(l/2),
   |d cos psi*/dt| >= cosh t/sinh l >= 1/sinh l for every R].
Sections: (1) thresholds, (2) renewal roots, (3) exact renewal worst case u(s) on a fine grid (shell kernel tau(R0) for any
R0 <= rho(T), valid because every shell vertex has R = d_P(b) >= r - l >= rho), (4) chain rerun (final.py G, last column).
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TS = os.path.join(HERE, '..', 'tight-scripts')
sys.path.insert(0, TS); os.chdir(TS)
from lpshell import taus, cospsi, L
KN = {2: 14/5, 3: 12/5, 4: 2.0, 5: 8/5, 6: 6/5, 7: 4/5}
CH, SH = math.cosh(L), math.sinh(L)
def tau_inf():
    t = {2: 0.0, 8: L}
    for n in range(3, 8): t[n] = math.log(CH - SH * math.cos(math.radians(22.5 * n)))
    return t
def tau_of(R): return tau_inf() if R == math.inf else taus(R)
def lam_root(tau):
    Phi = lambda l: sum(KN[n] * (math.exp(l * tau[n + 1]) - math.exp(l * tau[n])) for n in range(2, 8))
    lo, hi = 0.0, 5.0
    for _ in range(200):
        m = (lo + hi) / 2
        if Phi(m) <= 1: lo = m
        else: hi = m
    return lo
def make_u(tau, delta, smax):
    """exact worst case of (1+A)u(s) <= sum a_n u(s - tau_{n+1}), u nonincreasing, u <= 1 on [0,l); thresholds rounded up."""
    th = [(math.ceil(tau[n + 1] / delta - 1e-9), KN[n] - (KN[n + 1] if n < 7 else 0.0)) for n in range(2, 8)]
    A = sum(a for _, a in th); N = int(smax / delta); n0 = int(math.ceil(L / delta))
    u = [1.0] * (N + 1)
    for i in range(n0, N + 1):
        v = sum(a * u[i - k] for k, a in th) / (1 + A)
        u[i] = v if v < u[i - 1] else u[i - 1]
    return lambda s: u[min(N, max(0, int(math.floor(s / delta))))] if s >= L else 1.0
if __name__ == '__main__':
    print("(1) thresholds tau_3..tau_7 and lemma check")
    ti = tau_inf()
    for R in (5, 9.26, 24.9, math.inf):
        t = tau_of(R); bnd = (1 / math.tanh(R) - 1) * (CH - 1) if R != math.inf else 0.0
        if R != math.inf: assert all(-1e-12 <= t[n] - ti[n] <= bnd + 1e-12 for n in range(3, 8))
        print("  R=%-6s" % R, " ".join("%.8f" % t[n] for n in range(3, 8)), " max shift %.2e (lemma bound %.2e)" % (
            max(t[n] - ti[n] for n in range(3, 8)), bnd))
    # monotonicity of psi* in R on a grid (cos psi* decreasing in R)
    cs = lambda t, R: ((CH - math.cosh(t)) / math.tanh(R) - math.sinh(t)) / SH      # stable form of cospsi
    assert all(abs(cs(0.3, R) - cospsi(0.3, R)) < 1e-9 for R in (5, 8, 12))
    assert all(cs(0.01 * j, 5 + 0.5 * i) >= cs(0.01 * j, 5.5 + 0.5 * i) for i in range(60) for j in range(1, 153))
    print("(2) renewal root lambda:", ", ".join("R=%s %.8f" % (R, lam_root(tau_of(R))) for R in (5, 9.26, math.inf)))
    print("(3) exact worst case u(s), delta = 1e-5")
    D = 1e-5; us = {R: make_u(tau_of(R), D, 12.0) for R in (5, 9.26, math.inf)}
    for s in (6.25, 7.385, 9.262, 11.0):
        print("  s=%6.3f " % s + " ".join("R=%s: log10 u=%.7f" % (R, math.log10(us[R](s))) for R in us))
    import renewal
    u0 = renewal.make_u(KN)
    print("  audited grid (delta=0.002, R=5): s=7.385 %.7f  s=9.262 %.7f" % (math.log10(u0(7.385)), math.log10(u0(9.262))))
    print("(4) chain (final.py G, C'' / K_near / C', last column = +cone loss 2)")
    import shells as S, exactk as X, tight as Tt
    S.kappaT = X.kappaT; S.rho_f = X.rho_f; S.checkT = X.checkT
    def run(tag):
        for lab, cst, tc, wa, wn, c2 in Tt.ROWS:
            b = Tt.bound(cst + c2, tc, C=3, B=True, A=wn, E=max(.5, wa))
            print("  %-26s %-18s %.4f (T*=%.2f)" % (tag, lab, b[0], b[1]), flush=True)
    run("audited (R=5, delta .002)")
    Tt.U = make_u(tau_of(5), 2e-5, 40.0)
    run("R=5, delta 2e-5 [proved]")
    Tt.U = make_u(tau_of(math.inf), 2e-5, 40.0); Tt.TAU = tau_inf()
    run("R=oo shell+floor [ceiling]")
