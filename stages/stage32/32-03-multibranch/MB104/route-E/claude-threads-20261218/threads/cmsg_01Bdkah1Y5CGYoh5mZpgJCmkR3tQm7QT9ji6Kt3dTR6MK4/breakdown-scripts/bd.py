r"""sub-breakdown.md: the audited chain (layer-scripts/chain_layer.py, (L)+(N), C'' row: a <= 9 + 5.5 M) with every
ingredient behind a switch.  log_M below is chain_layer.log_M with parameters made explicit; P = dict of switches.
  tc, cst      label coefficient / constant (5.5, 9);  K_near row: 1.5, 3, wC=0, wE=2/3
  wC, wE       cone-loss ratio of deep cones (2/11) and area-density weight of depth<T vertices (6/11)
  c            area decay rate of A(V_r) (Lemma P'': 1/sigma = 0.4375); 'inf' -> area term 0
  pref, r1     prefactor / start of the P'' bound  A(V_r) <= pref*2pi a e^{-c(r-r1)}
  KF           start factor y(Omega_rho) <= (1+KF) N_V + F  (16/5)
  cellA, shift area per smooth vertex in the start count (2A_V) and the radius shift (l/2)
  Kscale       renewal weights K'' multiplied by Kscale (Kscale=0: no seedless shell beyond rho)
  dkap, drf    kappa_T -> kappa_T - dkap ; rho_f -> rho_f + drf (capped at Lambda - l - 1e-6)
  island       island term on/off ; Fsrc: floor source F (Fold, Fnew) multiplier ; fL: 2 f_L term multiplier
  floorL       L_F term sigma k pi sinh T multiplier
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); LS = os.path.join(HERE, '..', 'layer-scripts')
sys.path.insert(0, LS)
import chain_layer as CLY                      # chdir's into tight-scripts
M = CLY.M; CL = CLY.CL; S = CLY.S; Tt = CLY.Tt; X = CL.X
log = math.log; lse = S.lse
K2BASE = {2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5}
DEF = dict(tc=5.5, cst=9, wC=2/11, wE=6/11, c=S.c_new, pref=1.0, r1=S.r1, KF=16/5, cellA=2 * S.A_V, shift=CL.L / 2,
           Kscale=1.0, dkap=0.0, drf=0.0, island=True, Fsrc=1.0, fL=1.0, floorL=1.0, k=4, Tmin=None, Pmin=None)
_cur = {}
def setup(P):
    key = (P['Kscale'], P['dkap'], P['drf'])
    if _cur.get('key') == key: return
    _cur['key'] = key
    CL.use_weights({n: P['Kscale'] * v for n, v in K2BASE.items()})
    dk, dr = P['dkap'], P['drf']
    S.kappaT = lambda T: X.kappaT(T) - dk
    S.rho_f = lambda T: min(X.rho_f(T) + dr, T - S.kappaT(T) - CL.L - 1e-6) if dr else X.rho_f(T)
    S.checkT = X.checkT
    CLY.LAYER = False; M.CMAX = 2; M.USTAR.clear(); M.USTAR.update(CLY.USTAR_NEW)
    M.FZ = M.forcing('new', 'max'); M._P.clear(); CL._PRE.clear()
def log_M(T, la, P):
    d = M.pre(T, 6)
    if d is None: return None
    k = P['k']; wE = P['wE']
    fw = lse(d['nv0'], log(max(.5, wE)) + d['lay'])
    lF = log(P['Fsrc']) if P['Fsrc'] > 0 else -1e300
    Lam = T - S.kappaT(T); r = Lam / 2 - CL.L                       # rho - l/2  (start area at radius r + l/2 - shift)
    if P['c'] == 'inf': area = -1e300
    else: area = log(2 * math.pi * P['pref']) + la - P['c'] * (r + CL.L / 2 - P['shift'] - P['r1'])
    if P.get('P3'):                                                  # P''' (sub-decay-c2): also <= 1.24*2pi a e^{-0.4471(r-0.590)}
        area = min(area, log(2 * math.pi * 1.24) + la - 0.4471 * (r + CL.L / 2 - P['shift'] - 0.590))
    flo = (log(P['floorL']) if P['floorL'] > 0 else -1e300) + d['flo']
    NV = lse(d['NVs'] + log(2 * S.A_V / P['cellA']), lse(area, flo) - log(P['cellA']))
    y0 = lse(log(1 + P['KF']) + NV, d['Fold'] + lF)
    const = d['Fnew'] + lF
    if P['island']: const = lse(const, log(M.CMAX * k - 6))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    if P['island']:
        lsh = log(math.exp(la) + 2)
        y1 = lse(y1, lsh + d['e1']); y2 = lse(y2, lsh + d['e2'])
    Cc = lse(y2, log(2 * P['fL']) + d['fL']) if P['fL'] > 0 else y2
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
def bound(**kw):
    P = dict(DEF); P.update(kw); setup(P)
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    if P['Tmin']: T0 = max(T0, P['Tmin'])
    def best(la):
        vals = []
        for i in range(int(40 / 0.1)):
            T = T0 + 0.1 * i
            v = log_M(T, la, P)
            if v is not None: vals.append((v, T))
        return min(vals)
    lo, hi = 1.0, 400.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if lse(log(P['cst']), log(P['tc']) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    print("check C'' (13.65):", "%.3f T*=%.1f" % bound())
    print("check K_near (11.58):", "%.3f T*=%.1f" % bound(tc=1.5, cst=3, wC=0.0, wE=2/3))
