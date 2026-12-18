r"""sub-layer.md: chain_collar2.py (audited 13.88) with two changes to the island term.
 (L) star lemma: every vertex c with depth(c) < T lies in a region of S \ U G_H that contains a defect.
     (minimizing path to the nearest defect: for s < h = 1.2242 it stays in the open star of c, which meets no edge
      not incident to c, hence no H-H edge (c not in H); for s >= h its depth <= depth(c) - s < T - h < T - l/2 <= depth
      on every G_H edge (1-Lipschitz).)  => no 'layer islands': non-clean leaf islands <= k, f_lay -> 0.
     The defect/layer constant 2(k + f_lay) - 6 becomes 2k - 6 = 2.
 (N) neck lemma with the full circle: the coast w is a degree-1 closed curve in the annular cover of gamma, avoiding the
     bulge {cosh dt cosh u < cosh u0}; Banach indicatrix over all of S^1 gives
         |w| >= (l_gamma - 2u0) + 2 gd(u0) cosh u0      (u0 <= l_gamma/2),   l_gamma >= l0 = 2l,
     i.e. coast_min(u0) = l0 - 2u0 + 2gd(u0)cosh u0 (u0 <= l),  2gd(l)cosh u0 (u0 >= l)   [old: 2gd(min(u0,l))cosh u0].
     e_F = 2 (coast = l0) forces u0 <= 0;  u* for e = 3 drops 1.385 -> 1.31; e = 4, 5 unchanged.
Usage: python3 chain_layer.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); C2D = os.path.join(HERE, '..', 'collar2-scripts')
sys.path.insert(0, HERE); sys.path.insert(0, C2D)
import chain_collar2 as M          # imports chain_leaf (chdir into tight-scripts), collar2, consts
CL = M.CL; Cn = M.Cn; S = M.S; Tt = M.Tt; log = math.log
L = Cn.L; L0 = Cn.L0; gd = Cn.gd
def coast_min_new(u0):
    if u0 <= 0: return L0
    if u0 <= L: return L0 - 2 * u0 + 2 * gd(u0) * math.cosh(u0)
    return 2 * gd(L) * math.cosh(u0)
def ustar_new(e):
    """coast <= e edges of length l  =>  u0 <= ustar_new(e)   (0 if even u0 -> 0+ is excluded)"""
    Lmax = e * L
    if coast_min_new(1e-12) >= Lmax - 1e-12: return 0.0
    return Cn.bisect(lambda u: coast_min_new(u) - Lmax, 1e-12, 20)
USTAR_OLD = dict(M.USTAR)
USTAR_NEW = {e: ustar_new(e) for e in M.CE}
LAYER = True      # True: defect/layer constant CMAX*(k + f_lay) - 6 (collar2);  False: (L), CMAX*k - 6
def log_M(T, la, Estar=6, island=True, wC=2/11, wE=6/11, k=4):
    d = M.pre(T, Estar)
    if d is None: return None
    lse = S.lse
    fw = lse(d['nv0'], log(max(.5, wE)) + d['lay'])
    area = log(2 * math.pi) + la - S.c_new * (d['r'] - S.r1)
    NV = lse(d['NVs'], lse(area, d['flo']) - log(2 * S.A_V))
    y0 = lse(log(1 + Tt.KF) + NV, d['Fold'])
    const = d['Fnew']
    if island:
        if LAYER: const = lse(const, log(M.CMAX) + lse(log(k - 6 / M.CMAX), d['ldelta']))
        elif M.CMAX * k - 6 > 0: const = lse(const, log(M.CMAX * k - 6))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    if island:
        lsh = log(math.exp(la) + 2)
        y1 = lse(y1, lsh + d['e1']); y2 = lse(y2, lsh + d['e2'])
    Cc = lse(y2, log(2) + d['fL'])
    return lse(lse(fw, y1), log(1 + wC) + Cc)
CL.log_M = log_M
def run(layer, neck, zero_forcing=False):
    global LAYER
    LAYER = layer; M.CMAX = 2
    M.USTAR.clear(); M.USTAR.update(USTAR_NEW if neck else USTAR_OLD)
    M.FZ = (lambda r: 1e-300) if zero_forcing else M.forcing('new', 'max'); M._P.clear()
    rows = [("C'' unconditional", 7, 5.5, 6/11, 2/11, 2), ("K_near", 1, 1.5, 2/3, 0.0, 2), ("C'", 11, 49/6, 26/49, 2/7, 0)]
    out = {}
    for lab, cst, tc, wa, wn, c2 in rows:
        out[lab] = (CL.bound(cst + c2, tc, wC=wn, wE=wa), CL.bound(cst, tc, wC=wa, wE=wa))
    return out
if __name__ == '__main__':
    CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
    print("u*(e) old:", {e: round(v, 4) for e, v in USTAR_OLD.items()}, " new:", {e: round(v, 4) for e, v in USTAR_NEW.items()})
    for lab, kw in [("collar2 as is (check: 13.88)", dict(layer=True, neck=False)),
                    ("(L) only: f_lay -> 0", dict(layer=False, neck=False)),
                    ("(N) only: full-circle neck", dict(layer=True, neck=True)),
                    ("(L)+(N)", dict(layer=False, neck=True)),
                    ("ceiling-type: (L), forcing 0", dict(layer=False, neck=True, zero_forcing=True))]:
        o = run(**kw)
        print("%-30s " % lab + " | ".join("%s %.2f (T*=%.1f) [cone6 %.2f]" % (k, v[0][0], v[0][1], v[1][0]) for k, v in o.items()), flush=True)
    for r in (8, 10, 12, 14):
        R = r - M.DELTA
        def ch(us): return 2 * max(c * math.exp(-M.logM(R - us[e], 'new')) for e, c in M.CE.items())
        print("  r=%2d: forcing charge/(a+2): collar2 %.3e  (N) %.3e" % (r, ch(USTAR_OLD), ch(USTAR_NEW)))
