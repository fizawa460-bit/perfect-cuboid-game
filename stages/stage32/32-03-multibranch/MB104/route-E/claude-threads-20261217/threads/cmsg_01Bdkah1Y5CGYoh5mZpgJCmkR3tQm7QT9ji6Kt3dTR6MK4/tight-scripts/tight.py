r"""sub-tight.md: tightening the constant-type losses of the shellK chain.  Needs /home/user/work/chain22.py (via shells.py).
Base (shellK (iv), audited 16.81):  M = (5+3K_f) f + [U1 + 2 U2] (1+K_f)(lnear + M_bad),  a <= 7 + 5.5 M.
Switches:
 A  cone weight: |Omega_rf| = y(rf) + 2|C| enters the loss as S + w_C C = y + (1+w_C)|C|.
      w_C = 1 (base, every not-good vertex costs 11), 6/11 (audited C'': cone loss <= 6), 2/11 (new: an anchor that is
      not good is still a coincidence point of q' and sigma p for the 4 sigma in S16 with sigma p(v) = q'(v): loss <= 2;
      the <= h = 2 mismatched anchors keep 2 coincidences, loss <= 4 -> constant 7 + 2 = 9).
 B  floor source graded by the depth-gap lemma (weights K_n over ALL configurations, floorw.py) on the layer
      {T - tau_{n+1} <= depth < T}, instead of K_f * #{depth < T};  C's floor neighbours only in the layer [T-l, T).
 C  start:  y(Omega_rho) <= (1 + 16/5) N_V + F,  N_V = #{depth >= T, g >= rho} (smooth vertices, disc area 2 A_V),
      layer [T, T+l/2) + A(V_{rho-l/2})/(2A_V),  L_F <= k pi sinh T;  no separate lnear (already in f).
"""
import math, sys
sys.path.insert(0, '.')
import shells as S
from lpshell import taus, L
from renewal import make_u
log = math.log; lse = S.lse; L10 = S.L10
KN = {2: 14/5, 3: 12/5, 4: 2.0, 5: 8/5, 6: 6/5, 7: 4/5}     # shell weights (verify_y.py); floor weights identical (floorw.py)
KF = 16/5
U = make_u(KN)
TAU = taus(5.0)
CH2 = math.cosh(L / 2) - 1
def llayer(T, s1, s2, k=4, smooth=False):
    """log #{v: s1 <= depth(v) < s2}: discs of radius l/2 lie in the annulus [s1 - l/2, s2 + l/2) of the k defects
    (same area model as logNv: per defect cosh(R + l/2) - 1 over cosh(l/2) - 1); smooth vertices have disc area 2 A_V."""
    lo = max(s1 - L / 2, 0.0); hi = s2 + L / 2
    # cosh(hi) - cosh(lo), stable
    v = hi - log(2) + log(1 + math.exp(-2 * hi) - math.exp(lo - hi) - math.exp(-lo - hi))
    return log(k) + v - log(CH2) - (log(2) if smooth else 0.0)
def lF(T):
    """log of the graded floor source  F = sum_{n=2..7} a_n #{T - tau_{n+1} <= depth < T},  a_n = K_n - K_{n+1}"""
    out = -1e300
    for n in range(2, 8):
        a = KN[n] - (KN[n + 1] if n < 7 else 0.0)
        out = lse(out, log(a) + llayer(T, T - TAU[n + 1], T))
    return out
def log_M(T, la, A=1.0, B=False, C=0, E=None, k=4):
    """A: relative loss of a deep (anchor) cone; B: graded floor source + layer counts; C: start count
    (1 = drop lnear only, 2 = + L_F <= k pi sinh T, 3 = + smooth discs 2A_V and layer [T,T+l/2)); E: None or the relative
    loss density of floor vertices per A_V of area (max(1/2, w_cone_floor)); with E the floor source F is halved too
    (cone floor b weights K^c_n <= K^s_n / 2, floorw.py)."""
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T)
    if rho < 5.0 or rf - rho <= L: return None
    if not (rf + L < Lam and T < 400 and S.checkT(T)): return None   # grid points outside the validated range are skipped
    f = log(k) + S.logNv(T)                                   # #{depth < T}  (not good)
    if E is not None:                                         # weighted: depth < l unweighted, [l, T) by area density
        fw = lse(log(k) + S.logNv(L), log(E) + llayer(T, L, T))
    else: fw = f
    fL = llayer(T, T - L, T) if B else f                      # floor neighbours of C (incidence weight 2 per A_V)
    F = lF(T) if B else log(KF) + f                           # floor source of the y-recursion
    if E is not None: F -= log(2)
    if C:
        r = (T - S.kappaT(T)) / 2 - L                         # rho - l/2
        area = log(2 * math.pi) + la - S.c_new * (r - S.r1)
        flo = log(S.sig * k * (math.pi if C >= 2 else 2 * math.pi)) + S.g['lsinh'](T)
        if C >= 3:
            NV = lse(llayer(T, T, T + L / 2, smooth=True), lse(area, flo) - log(2 * S.A_V))
            y0 = lse(log(1 + KF) + NV, F)
        else:
            near = log(k) + S.logNv(T + L / 2)
            y0 = log(1 + KF) + lse(near, lse(area, flo) - log(S.A_V))
    else:
        core = lse(log(k) + S.logNv(S.ch['R0']), S.log_old_bad(T, la, k))
        y0 = log(1 + KF) + core
    U1, U2 = log(U(rf - rho)), log(U(Lam - L - rho))
    yrf = lse(F, y0 + U1)
    ylam = lse(F, y0 + U2)
    Cc = lse(ylam, log(2) + fL)                               # |C| <= y(Lambda - l) + 2 f_L
    return lse(lse(fw, yrf), log(1 + A) + Cc)
def bound(const, thm_c, **kw):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.05 * i for i in range(int(min(3 * la + 200, 300) / 0.05))]
        vals = [(log_M(T, la, **kw), T) for T in grid]
        return min((v, T) for v, T in vals if v is not None)
    rhs = lambda la: lse(log(const), log(thm_c) + best(la)[0])
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if rhs(mid) >= mid: lo = mid
        else: hi = mid
    return lo / L10, best(lo)[1]
# (label, const, coef, audited cone loss ratio, new cone loss ratio, extra const for the <= 2 mismatched anchors)
ROWS = [("C'' unconditional", 7, 5.5, 6/11, 2/11, 2), ("K_near", 1, 1.5, 2/3, 0.0, 2), ("C'", 11, 49/6, 26/49, 2/7, 0)]
STEPS = lambda wa, wn: [("base", {}, 0), ("C1 lnear", dict(C=1), 0), ("C2 +L_F", dict(C=2), 0), ("C3 +2A_V", dict(C=3), 0),
    ("+B floor", dict(C=3, B=True), 0), ("+A aud", dict(C=3, B=True, A=wa), 0), ("+E aud", dict(C=3, B=True, A=wa, E=max(.5, wa)), 0),
    ("+A new", dict(C=3, B=True, A=wn, E=max(.5, wa)), 1)]
if __name__ == '__main__':
    import shellsK
    print("check base vs shellsK (iv):", "%.3f" % bound(7, 5.5)[0], "%.3f" % shellsK.bound(7, 5.5, SDY=1 + KF, refined=True, useU=True)[0])
    for lab, cst, tc, wa, wn, c2 in ROWS:
        res = []
        for name, kw, use in STEPS(wa, wn):
            b, T = bound(cst + use * c2, tc, **kw); res.append("%s %.2f(T*%.1f)" % (name, b, T))
        print(lab, " | ".join(res), flush=True)
