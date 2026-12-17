r"""sub-leaf.md: sub-tight chain (final.py G, all switches) + sub-shell12 face-form weights K'' + island term with the
proved leaf bound.  For every shell level r (r >= rho >= 5):
   y(r) <= sum_b w''(b) + 3 (L'_r - 2),   w'' <= K''_n (shell/floor smooth, gap n), K''^c_n <= K''_n / 2 (cone floor),
   L'_r <= k + f_lay + N_short(r),  f_lay = #{T - delta <= depth < T} (islands with a shallow cone point but no defect),
   N_short(r) <= (2a + 4) / (2 E(r - delta - u* - t*))   [clean leaf islands with coast <= E*-1 edges; the others are
   absorbed at zero cost by eps = 1/2 per boundary edge, consts.py].
Renewal: (1 + A) y(s) <= C(s) + sum_m a_m y(s - tau'_m), y <= y0 on [0, l) -> y <= y0 u_lin + G[C] (linear, monotone).
Start y0 = (1 + 16/5) N_V + F_old (sub-tight C3, unchanged).  Final: non-good <= fw + y(rho_f) + (1 + w_C)(y(Lam-l) + 2 f_L).
Usage: python3 chain_leaf.py
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); TS = os.path.join(HERE, '..', 'tight-scripts')
sys.path.insert(0, HERE); sys.path.insert(0, TS); os.chdir(TS)
import consts as Cn
import shells as S, exactk as X, tight as Tt
S.kappaT = X.kappaT; S.rho_f = X.rho_f; S.checkT = X.checkT          # final.py G
from lpshell import taus, L
log = math.log; lse = S.lse
TAU = taus(5.0)
K2 = {2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5}
DEL = 0.01; n0 = int(math.ceil(L / DEL))
def steps_of(KN):
    th = [(TAU[n + 1], KN[n] - (KN[n + 1] if n < 7 else 0.0)) for n in range(2, 8)]
    return sum(a for _, a in th), [(math.ceil(t / DEL - 1e-9), a) for t, a in th if a > 0]
A2, ST2 = steps_of(K2)
def lin(force, N, A=None, steps=None):
    if A is None: A, steps = A2, ST2
    y = [0.0 if force else 1.0] * (N + 1)
    for i in range(n0, N + 1):
        y[i] = (sum(a * y[i - k] for k, a in steps) + (force(i * DEL) if force else 0.0)) / (1 + A)
    return y
def lF(T, KN):
    out = -1e300
    for n in range(2, 8):
        a = KN[n] - (KN[n + 1] if n < 7 else 0.0)
        if a > 0: out = lse(out, log(a) + Tt.llayer(T, T - TAU[n + 1], T))
    return out
DELTA = 0.27
_LE = {}
def logE_tab(x):
    k = round(x, 2)
    if k not in _LE: _LE[k] = Cn.logE(k, 400)
    return _LE[k]
_LIN = {}
def lin_c(N, kind):
    if (N, kind) not in _LIN: _LIN[(N, kind)] = lin(None, N) if kind == 'u' else lin(lambda s: 1.0, N)
    return _LIN[(N, kind)]
_PRE = {}
def pre(T, Estar, k=4):
    key = (round(T, 4), Estar)
    if key in _PRE: return _PRE[key]
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T)
    if rho < 5.0 or rf - rho <= L or not (rf + L < Lam and T < 400 and S.checkT(T)):
        _PRE[key] = None; return None
    N = int((Lam - L - rho) / DEL) + 2
    i1, i2 = int((rf - rho) / DEL), int((Lam - L - rho) / DEL)
    u = lin_c(N, 'u'); g1 = lin_c(N, 'g')
    # residual charge of a clean leaf island with e_F <= 5 coast edges: 3 - e_F/2 = sum_{k=e_F}^{5} 1/2  (eps = 1/2 is free);
    # #{e_F <= k} <= (2a+4) / (2 E(R - u*(k+1) - t*) / (2 - cosh t*)),  R = r - delta
    sh = [Cn.ustar(k + 1) + Cn.TSTAR + DELTA for k in range(2, 6)]
    q = 2 - math.cosh(Cn.TSTAR)
    fz = lambda s: sum(0.5 * q / math.exp(logE_tab(max(0.0, rho + s - h))) for h in sh)
    gE = lin(fz, N)
    r = (T - S.kappaT(T)) / 2 - L
    d = dict(fL=Tt.llayer(T, T - L, T), Fold=lF(T, Tt.KN) - log(2), Fnew=lF(T, K2) - log(2),
             lay=Tt.llayer(T, L, T), nv0=log(k) + S.logNv(L), ldelta=Tt.llayer(T, T - DELTA, T),
             r=r, flo=log(S.sig * k * math.pi) + S.g['lsinh'](T), NVs=Tt.llayer(T, T, T + L / 2, smooth=True),
             u1=log(u[i1]), u2=log(u[i2]), g11=log(g1[i1]), g12=log(g1[i2]), e1=log(gE[i1]), e2=log(gE[i2]))
    _PRE[key] = d; return d
def log_M(T, la, Estar=6, island=True, wC=2/11, wE=6/11, k=4):
    d = pre(T, Estar)
    if d is None: return None
    fw = lse(d['nv0'], log(max(.5, wE)) + d['lay'])
    area = log(2 * math.pi) + la - S.c_new * (d['r'] - S.r1)
    NV = lse(d['NVs'], lse(area, d['flo']) - log(2 * S.A_V))
    y0 = lse(log(1 + Tt.KF) + NV, d['Fold'])
    const = d['Fnew']
    if island: const = lse(const, log(3) + lse(log(k - 2), d['ldelta']))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    if island:
        lsh = log(math.exp(la) + 2)                  # (2a + 4)/2
        y1 = lse(y1, lsh + d['e1']); y2 = lse(y2, lsh + d['e2'])
    Cc = lse(y2, log(2) + d['fL'])
    return lse(lse(fw, y1), log(1 + wC) + Cc)
def bound(cst, tc, **kw):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        vals = []
        for i in range(int(40 / 0.1)):
            T = T0 + 0.1 * i
            v = log_M(T, la, **kw)
            if v is not None: vals.append((v, T))
        return min(vals)
    lo, hi = 1.0, 400.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
def use_weights(KN):
    global K2, A2, ST2
    K2 = dict(KN); A2, ST2 = steps_of(K2); _LIN.clear(); _PRE.clear()
if __name__ == '__main__':
    use_weights(Tt.KN)
    print("check: old weights, no island term (sub-tight final G: 14.88 / audited-cone 15.11):",
          "%.2f / %.2f" % (bound(9, 5.5, island=False)[0], bound(7, 5.5, island=False, wC=6/11)[0]))
    use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
    rows = [("C'' unconditional", 7, 5.5, 6/11, 2/11, 2), ("K_near", 1, 1.5, 2/3, 0.0, 2), ("C'", 11, 49/6, 26/49, 2/7, 0)]
    for lab, cst, tc, wa, wn, c2 in rows:
        out = []
        for name, kw, add in [("K'' no island term (hyp.)", dict(island=False, wC=wn, wE=wa), c2),
                              ("aud cone 6", dict(wC=wa, wE=wa), 0),
                              ("cone loss 2", dict(wC=wn, wE=wa), c2)]:
            b, Tb = bound(cst + add, tc, **kw); out.append("%s %.2f (T*=%.1f)" % (name, b, Tb))
        print("%-18s " % lab + " | ".join(out), flush=True)
    import consts
    print("t*=%.4f, u*(k+1) for coast <= k edges, k=2..5:" % Cn.TSTAR, [round(Cn.ustar(k + 1), 4) for k in range(2, 6)],
          " m >= %.4f E(.)" % (2 / (2 - math.cosh(Cn.TSTAR))))
