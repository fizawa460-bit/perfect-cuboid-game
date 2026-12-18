r"""The audited 13.25 chain (breakdown-scripts/bd2.py with start='face', cfl=1, kite=True) with the defect-area constant
k -> k_eff in every depth-band / floor term (read-only monkeypatch, originals untouched):
  Tt.llayer (f, lay, f_L, graded floor source F_old/F_new, NVs (kite band [T, T+R_c)), ldelta): k -> k_eff
  pre(): nv0 = log k + log N_v(l) and flo = log(sigma k pi) + log sinh T: + log(k_eff/k)
Kept at k = 4 (counts of defects, not areas): the face-start constant 2k - 6 and the island constant CMAX k - 6."""
import sys, os, math
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, os.path.join(F, 'breakdown-scripts'))
import bd2, bd
M, Tt = bd.M, bd.Tt
CLf = M.CL                                   # chain_leaf
KEFF = 4.0
_ll = Tt.llayer
def llayer(T, s1, s2, k=4, smooth=False): return _ll(T, s1, s2, k=k * KEFF / 4.0, smooth=smooth)
Tt.llayer = llayer
_pre = M.pre
def pre(T, Estar, k=4):
    d = _pre(T, Estar, k)
    if d is None: return None
    d = dict(d); sh = math.log(KEFF / 4.0)
    d['nv0'] += sh; d['flo'] += sh
    return d
M.pre = pre
def setk(ke):
    global KEFF
    KEFF = ke; M._P.clear(); CLf._PRE.clear(); bd._cur.clear()
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    for ke in (4.0, 5.0, 6.0, 7.0):
        setk(ke)
        out = []
        for lab, kw in ROWS:
            b, Tb = bd.bound(start='face', cfl=1.0, kite=True, **kw); out.append("%s %.3f (T*=%.1f)" % (lab, b, Tb))
        print("k_eff=%g  " % ke + " | ".join(out), flush=True)
    setk(6.0)
    print("k_eff=6, only L_F doubled-type change (flo only):", end=' ')
    Tt.llayer = _ll
    def pre2(T, Estar, k=4):
        d = _pre(T, Estar, k)
        if d is None: return None
        d = dict(d); d['flo'] += math.log(1.5); return d
    M.pre = pre2; M._P.clear(); CLf._PRE.clear(); bd._cur.clear()
    print("C'' %.3f (T*=%.1f)" % bd.bound(start='face', cfl=1.0, kite=True))
