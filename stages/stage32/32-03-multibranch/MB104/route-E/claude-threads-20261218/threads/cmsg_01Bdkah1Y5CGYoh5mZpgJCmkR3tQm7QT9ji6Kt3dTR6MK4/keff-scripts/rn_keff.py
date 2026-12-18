r"""Copy of renewal-scripts/rn.py ('free' mode = Lemma Y chain) with the defect-area constant made explicit.
Every term that measures area/length of a depth band or depth level set around the defects is
    sum_q theta_q * (...),  theta_q = pi (defect in O1\O2: cone point of X1),  2 pi (defect in O2\O1: smooth point of X1)
i.e.  k pi (...)  ->  k_eff pi (...),  k_eff = k_c + 2 k_s.   Terms:  nv0 = #{depth < l},  lay = #{l <= depth < T}  (fw),
f_L = #{T-l <= depth < T},  N_L = #{T0 <= depth < T},  L_F = H^1{depth = T0} <= k_eff pi sinh T0.
Originals are imported read-only (bd, shells, tight); nothing is written next to them."""
import sys, os, math
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, os.path.join(F, 'breakdown-scripts'))
import bd2, bd                      # (chdir into tight-scripts happens inside)
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
KEFF = 4.0
def ynew(T, la, r, ke):
    T0 = T - RC; s = r - RC
    Lam = T - S.kappaT(T)
    assert S.r1 <= s and r <= Lam
    area = log(2 * math.pi) + la - S.c_new * (s - S.r1)
    flo = log(S.sig * ke * math.pi) + S.g['lsinh'](T0)             # L_F <= k_eff pi sinh T0
    NL = Tt.llayer(T, T0, T, k=ke)                                 # band [T0, T): area k_eff pi (cosh - cosh)
    return log(3 / (2 * math.pi)) + lse(lse(area, flo), log(math.pi) + NL)
def log_M(T, la, P):
    ke = KEFF; wE = P['wE']
    Lam = T - S.kappaT(T); rf = S.rho_f(T)
    if not (S.checkT(T) and rf + L < Lam and T < 400 and rf - RC >= S.r1): return None
    fw = lse(log(ke) + S.logNv(L), log(max(.5, wE)) + Tt.llayer(T, L, T, k=ke))
    fL = Tt.llayer(T, T - L, T, k=ke)
    y1 = ynew(T, la, rf, ke); y2 = ynew(T, la, Lam - L, ke)
    Cc = lse(y2, log(P.get('cfl', 1.0)) + fL)
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
bd.log_M = log_M
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    for ke in [float(x) for x in (sys.argv[1:] or ['4', '5', '6', '7', '8'])]:
        KEFF = ke
        out = []
        for lab, kw in ROWS:
            b, Tb = bd.bound(cfl=1.0, **kw); out.append("%s %.3f (T*=%.1f)" % (lab, b, Tb))
        print("k_eff=%g  " % ke + " | ".join(out), flush=True)
