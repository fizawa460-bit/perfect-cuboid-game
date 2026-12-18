r"""sub-collar2.md: chain_leaf.py (sub-leaf, audited 14.44) with the island forcing replaced by
   (a) the collar lemma with beta(v) (collar2.py):  m_I >= M(D) := max_t 2E_beta(D - t)/(2 - cosh t),
   (b) one-pass counting: an island with e_F = e <= 5 carries residual charge c(e) = 3 - e/2 and has
       m_I >= M(R - u*(e+1)) cone points; islands are disjoint, sum_I m_I <= 2a + 4, hence
       sum_I c(e_I) <= (2a + 4) * max_e c(e)/M(R - u*(e+1))     (instead of sum_k (1/2) #{e_F <= k}).
Everything else (renewal, weights K'', f_lay, start, final assembly) is imported unchanged from leaf-scripts/chain_leaf.py.
Usage: python3 chain_collar2.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); LEAF = os.path.join(HERE, '..', 'leaf-scripts')
sys.path.insert(0, HERE); sys.path.insert(0, LEAF)
import collar2 as C2
import chain_leaf as CL          # chdir's into tight-scripts and sets up S, X, Tt exactly as in sub-leaf
Cn = CL.Cn; S = CL.S; Tt = CL.Tt; log = math.log
DELTA = CL.DELTA
CE = {2: 2.0, 3: 1.5, 4: 1.0, 5: 0.5}                    # residual charge 3 - e/2
USTAR = {e: Cn.ustar(e + 1) for e in CE}                  # coast <= e edges  =>  u0 <= u*(e+1)
_M = {}
def logM(D, mode):
    """lower bound for log m_I given min depth D (floored to 0.01 -> conservative, M increasing in D)"""
    k = (math.floor(D * 100) / 100, mode)
    if k not in _M:
        x = k[0]
        _M[k] = C2.log_mlow(x) if mode == 'new' else C2.log_mlow_old(x)
    return _M[k]
def forcing(mode, count):
    def fz(r):                         # r = shell level; returns total island charge / ((2a+4)/2)
        R = r - DELTA
        if count == 'sum':             # sub-leaf counting: sum_k (1/2) #{e_F <= k}, #{e_F<=k} <= (2a+4)/M_k
            return sum(math.exp(-logM(R - USTAR[k], mode)) for k in CE)
        return 2 * max(c * math.exp(-logM(R - USTAR[e], mode)) for e, c in CE.items())
    return fz
FZ = None
_orig_pre = CL.pre
def pre(T, Estar, k=4):
    key = (round(T, 4), Estar, id(FZ))
    if key in _P: return _P[key]
    CL._PRE.clear()
    d = _orig_pre(T, Estar, k)
    if d is not None and FZ is not None:
        d = dict(d)
        Lam = T - S.kappaT(T); rho = (Lam - CL.L) / 2; rf = S.rho_f(T)
        N = int((Lam - CL.L - rho) / CL.DEL) + 2
        i1, i2 = int((rf - rho) / CL.DEL), int((Lam - CL.L - rho) / CL.DEL)
        gE = CL.lin(lambda s: FZ(rho + s), N)
        d['e1'] = log(gE[i1]); d['e2'] = log(gE[i2])
    _P[key] = d; return d
_P = {}
CL.pre = pre
CMAX = 3      # charge per non-clean leaf island (defect / layer); (c): max(0, 3 - e_F/2) <= 2 since e_F >= 2
def log_M(T, la, Estar=6, island=True, wC=2/11, wE=6/11, k=4):
    """= chain_leaf.log_M, except the defect/layer islands are charged CMAX each: CMAX*(k + f_lay) - 6"""
    d = pre(T, Estar)
    if d is None: return None
    lse = S.lse
    fw = lse(d['nv0'], log(max(.5, wE)) + d['lay'])
    area = log(2 * math.pi) + la - S.c_new * (d['r'] - S.r1)
    NV = lse(d['NVs'], lse(area, d['flo']) - log(2 * S.A_V))
    y0 = lse(log(1 + Tt.KF) + NV, d['Fold'])
    const = d['Fnew']
    if island: const = lse(const, log(CMAX) + lse(log(k - 6 / CMAX), d['ldelta']))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    if island:
        lsh = log(math.exp(la) + 2)
        y1 = lse(y1, lsh + d['e1']); y2 = lse(y2, lsh + d['e2'])
    Cc = lse(y2, log(2) + d['fL'])
    return lse(lse(fw, y1), log(1 + wC) + Cc)
CL.log_M = log_M
def run(mode, count, cmax=3):
    global FZ, CMAX
    CMAX = cmax
    FZ = forcing(mode, count) if mode else None; _P.clear()
    rows = [("C'' unconditional", 7, 5.5, 6/11, 2/11, 2), ("K_near", 1, 1.5, 2/3, 0.0, 2), ("C'", 11, 49/6, 26/49, 2/7, 0)]
    out = {}
    for lab, cst, tc, wa, wn, c2 in rows:
        b1 = CL.bound(cst + c2, tc, wC=wn, wE=wa); b2 = CL.bound(cst, tc, wC=wa, wE=wa)
        out[lab] = (b1, b2)
    return out
if __name__ == '__main__':
    CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
    for mode, count, lab in [(None, None, "sub-leaf as is (check: 14.44)"), ('old', 'sum', "re-implemented sub-leaf forcing"),
                             ('old', 'max', "(b) only: one-pass count"), ('new', 'sum', "(a) only: collar beta"),
                             ('new', 'max', "(a)+(b)"), ('new', 'max', "(a)+(b)+(c) [defect/layer charge 2]")]:
        o = run(mode, count, cmax=2 if '(c)' in lab else 3)
        print("%-34s " % lab + " | ".join("%s %.2f (T*=%.1f) [cone6 %.2f]" % (k, v[0][0], v[0][1], v[1][0]) for k, v in o.items()), flush=True)
    for r in (8, 10, 12, 14):
        R = r - DELTA
        print("  r=%2d: charge/(a+2): sub-leaf %.3e  new %.3e   (per e: %s)" % (r, forcing('old', 'sum')(r), forcing('new', 'max')(r),
              ", ".join("e=%d M=%.3g" % (e, math.exp(logM(R - USTAR[e], 'new'))) for e in CE)))
