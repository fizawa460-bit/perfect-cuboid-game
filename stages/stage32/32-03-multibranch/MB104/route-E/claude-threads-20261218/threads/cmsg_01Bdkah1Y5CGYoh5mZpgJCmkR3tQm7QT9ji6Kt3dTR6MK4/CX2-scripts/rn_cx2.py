r"""[Lemma A drop-in; the E13-literal rows (DS = I0) also assume the separation (S)]
Copy of keff-scripts/rn_keff.py (+ the 'disk' start of label7-scripts/rn7.py), with the defect areas made
defect-wise and SHIFTED (sub-CX2.md).  Depth used by the chain:
    delta(x) = min( d1(x, D_s) - DS,  d1(x, D_c) - DC ),
DC = Delta (Lemma A: d2(x,D_c) >= d1(x,D_c) - Delta), DS = 0 (sheet-wise depth, E14 B'/E19 sec.16) or I0 (E13-literal).
Every band / level-set term   k pi (cosh hi - cosh lo)  becomes
    sum_q u_q pi (cosh(hi + D_q) - cosh(max(lo + D_q, 0))),   u_q = 1 (D_c: cone pi of X1), 2 (D_s: smooth point of X1),
L_F <= sigma pi sum_q u_q sinh(T0 + D_q).  Originals are imported read-only; nothing is written next to them."""
import sys, os, math
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, os.path.join(F, 'breakdown-scripts'))
import bd2, bd
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
CH2 = math.cosh(L / 2) - 1
DEF = [(1, 0.0)] * 2 + [(2, 0.0)] * 2       # (u_q, shift_q); set by run()
START = 'plain'; S0 = L / 2
def lcd(hi, lo):            # log(cosh hi - cosh lo), 0 <= lo < hi
    return hi - log(2) + log(1 + math.exp(-2 * hi) - math.exp(lo - hi) - math.exp(-lo - hi))
def band(s1, s2):
    """log #{v : s1 <= delta(v) < s2} by disc packing (radius l/2), defect-wise shifted"""
    out = -1e300
    for u, D in DEF:
        lo = max(s1 + D - L / 2, 0.0); hi = s2 + D + L / 2
        out = lse(out, log(u) + lcd(hi, lo))
    return out - log(CH2)
def lLF(T0):
    out = -1e300
    for u, D in DEF: out = lse(out, log(u) + S.g['lsinh'](T0 + D))
    return log(S.sig * math.pi) + out
def ynew(T, la, r, lC=None):
    T0 = T - RC; s = r - RC
    Lam = T - S.kappaT(T)
    assert S.r1 <= s and r <= Lam
    area = log(2 * math.pi) + la - S.c_new * (s - S.r1)
    if START == 'disk' and lC is not None:                 # sub-label7 sec.4
        assert S.r1 <= S0 <= s
        nP = 2 * math.exp(la) + 4 - math.exp(lC) - math.exp(band(-1e9, T))
        st = 2 * math.pi * math.exp(la) - math.pi * (math.cosh(S0) - 1) * max(nP, 0.0)
        area = min(area, log(st) - S.c_new * (s - S0))
    NL = band(T0, T)
    return log(3 / (2 * math.pi)) + lse(lse(area, lLF(T0)), log(math.pi) + NL)
def log_M(T, la, P):
    wE = P['wE']
    Lam = T - S.kappaT(T); rf = S.rho_f(T)
    if not (S.checkT(T) and rf + L < Lam and T < 400 and rf - RC >= S.r1): return None
    fw = lse(band(-1e9, L), log(max(.5, wE)) + band(L, T))
    fL = band(T - L, T)
    y1 = ynew(T, la, rf); y2 = ynew(T, la, Lam - L)
    if START == 'disk':
        lC = lse(y2, log(P.get('cfl', 1.0)) + fL)
        y1 = ynew(T, la, rf, lC=lC); y2 = ynew(T, la, Lam - L, lC=lC)
    Cc = lse(y2, log(P.get('cfl', 1.0)) + fL)
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
bd.log_M = log_M
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
def run(kc, ks, DC, DS, start='plain', rows=ROWS):
    global DEF, START
    DEF = [(1, DC)] * kc + [(2, DS)] * ks; START = start
    out = []
    for lab, kw in rows:
        b, Tb = bd.bound(cfl=1.0, **kw); out.append((lab, b, Tb))
    return out
if __name__ == '__main__':
    DELTA = 1.4537; I0 = 2.3194
    cases = [("check: (2,2) no shift = k_eff 6", 2, 2, 0.0, 0.0),
             ("check: k_eff 8 (D_c weight 2pi, no shift)", 4, 2, 0.0, 0.0)]
    for kc, ks in [(1, 1), (2, 2), (3, 1), (1, 3)]:
        cases.append(("type base (%d,%d), sheet-wise, DC=Delta" % (kc, ks), kc, ks, DELTA, 0.0))
    cases.append(("type base (2,2), E13-literal, DC=Delta, DS=I0", 2, 2, DELTA, I0))
    cases.append(("type base (1,3), E13-literal", 1, 3, DELTA, I0))
    cases.append(("type base (3,1), E13-literal", 3, 1, DELTA, I0))
    for start in (sys.argv[1:] or ['plain', 'disk']):
        print("=== start = %s" % start, flush=True)
        for lab, kc, ks, DC, DS in cases:
            res = run(kc, ks, DC, DS, start)
            print("%-48s " % lab + " | ".join("%s %.3f (T*=%.1f)" % r for r in res), flush=True)
