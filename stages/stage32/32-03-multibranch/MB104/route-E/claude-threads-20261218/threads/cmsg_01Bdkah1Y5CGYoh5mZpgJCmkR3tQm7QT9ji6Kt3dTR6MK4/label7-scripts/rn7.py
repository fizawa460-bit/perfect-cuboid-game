r"""sub-renewal.md: replace the shell renewal (weights K'', rate lambda = 0.2497) by the y-version of the floor P''.
Lemma Y (continuous):  U_s := {x : depth(x) >= T0, d_P(x) >= s},  T0 = T - R_c,  s in [r1, Lambda].
  Cone points in U_s: all non-P deep cones C (d_P >= Lambda >= s) + cone vertices of depth in [T0, T) (<= N_L).
  P'' per component (A - pi n <= sigma L) + coarea A' = -L_P  =>
      A(U_s) - pi|C| <= pi N_L + sigma L_F + 2 pi a e^{-(s - r1)/sigma},   L_F = H^1{depth = T0} <= k pi sinh T0.
Discrete:  (2pi/3) y(Omega_r) = A(cells of Omega_r) - pi|C| <= A(U_{r - R_c}) - pi|C|   (kite cells, radius R_c).
=>  y(r) <= (3/2pi) [2 pi a e^{-c(r - R_c - r1)} + sigma k pi sinh(T - R_c) + pi N_L].
Chain: bd2 (face-form start, |C| <= y + f_L, kites) with y(rho_f), y(Lambda - l) := min(old, new).
mode: 'old' (bd2 as is), 'new' (min), 'newonly' (new y only; old pre() T-range kept), 'free' (new y only, T-range from
checkT and rho_f + l < Lambda only -- the gap-lemma restriction rho >= 5 is not needed by Lemma Y)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); BD = os.path.join(HERE, '..', 'breakdown-scripts')
sys.path.insert(0, BD)
import bd2, bd
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))     # circumradius of the pi/4 equilateral triangle
MODE = 'new'
START = 'plain'      # 'disk': sub-label7 sec.4 -- start the Groenwall at s0 = l/2 with the disjoint cone-pi discs
S0 = L / 2           # of radius s0 around the P-anchors removed:  E(s0) <= 2 pi a - pi (cosh s0 - 1) |P|
def ynew(T, la, r, k=4, lC=None):
    T0 = T - RC; s = r - RC
    Lam = T - S.kappaT(T)
    assert S.r1 <= s and r <= Lam
    area = log(2 * math.pi) + la - S.c_new * (s - S.r1)
    if START == 'disk' and lC is not None:
        assert S.r1 <= S0 <= s
        nP = 2 * math.exp(la) + 4 - math.exp(lC) - math.exp(Tt.llayer(T, 0.0, T))   # |P| >= #cones - |C| - #(depth<T)
        st = 2 * math.pi * math.exp(la) - math.pi * (math.cosh(S0) - 1) * max(nP, 0.0)
        area = min(area, log(st) - S.c_new * (s - S0))
    flo = log(S.sig * k * math.pi) + S.g['lsinh'](T0)
    NL = Tt.llayer(T, T0, T)                      # all vertices of depth in [T0, T) (cone-disc count, upper bound)
    return log(3 / (2 * math.pi)) + lse(lse(area, flo), log(math.pi) + NL)
def log_M(T, la, P):
    k = P['k']; wE = P['wE']
    if MODE == 'free':
        Lam = T - S.kappaT(T); rf = S.rho_f(T)
        if not (S.checkT(T) and rf + L < Lam and T < 400 and rf - RC >= S.r1): return None
        fw = lse(log(k) + S.logNv(L), log(max(.5, wE)) + Tt.llayer(T, L, T))
        fL = Tt.llayer(T, T - L, T)
        y1 = ynew(T, la, rf); y2 = ynew(T, la, Lam - L)
        if START == 'disk':                       # conservative |C| from the plain start, then the disc start
            lC = lse(y2, log(P.get('cfl', 1.0)) + fL)
            y1 = ynew(T, la, rf, lC=lC); y2 = ynew(T, la, Lam - L, lC=lC)
    else:
        d = M.pre(T, 6)
        if d is None: return None
        fw = lse(d['nv0'], log(max(.5, wE)) + d['lay']); fL = d['fL']
        Lam = T - S.kappaT(T); rf = S.rho_f(T)
        y1n = ynew(T, la, rf); y2n = ynew(T, la, Lam - L)
        if MODE == 'newonly': y1, y2 = y1n, y2n
        else:
            y1o, y2o = old_y(T, la, P, d)
            y1, y2 = (y1o, y2o) if MODE == 'old' else (min(y1o, y1n), min(y2o, y2n))
    Cc = lse(y2, log(P.get('cfl', 1.0)) + fL)
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
def old_y(T, la, P, d):
    """y(rho_f), y(Lambda - l) exactly as in bd2.log_M (face-form start, kites)"""
    k = P['k']
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2
    sh, cell = bd2.RC, 2 * math.pi / 3
    NVs = Tt.llayer(T, T, T + bd2.RC, smooth=True)
    area = log(2 * math.pi) + la - S.c_new * (rho - sh - S.r1)
    NV = lse(NVs, lse(area, d['flo']) - log(cell))
    y0 = lse(lse(log(1 + bd2.KFF) + NV, d['Fnew']), log(2 * k - 6))
    y0 = lse(y0, log(math.exp(la) + 2) + log(M.FZ(rho + L)))
    const = lse(d['Fnew'], log(M.CMAX * k - 6))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    lsh = log(math.exp(la) + 2)
    return lse(y1, lsh + d['e1']), lse(y2, lsh + d['e2'])
bd.log_M = log_M
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    print("R_c = %.4f" % RC)
    modes = sys.argv[1:] or ['old', 'new', 'newonly', 'free']
    for MODE in modes:
        START = 'disk' if MODE == 'free-disk' else 'plain'
        if MODE == 'free-disk': MODE = 'free'
        globals()['START'] = START
        out = []
        for lab, kw in ROWS:
            b, Tb = bd.bound(cfl=1.0, **kw); out.append("%s %.3f (T*=%.1f)" % (lab, b, Tb))
        print("%-8s " % MODE + " | ".join(out), flush=True)
