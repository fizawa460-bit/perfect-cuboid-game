r"""sub-breakdown.md part 2: three new rigorous changes on top of the audited chain (bd.py / chain_layer (L)+(N)).
 start='face' : y(Omega_rho) <= (1 + K''_f) N_V + F_new + (2k-6) + (a+2) FZ(rho + l)       (K''_f = 2, was 1 + 16/5, F_old)
                [face-form GB + tree lemma + coast charge for the seedless candidate components; small leaf islands
                 contain a defect or only P-cones at distance >= Lambda - rho - delta from the coast graph]
 cfl          : |C| <= y(Lambda - l) + cfl * f_L       (chain: 2; audit-shellK: 1; cone floor star <= 1 deep cone: 1/2)
 kite         : N_V counted with the 8 kites of a smooth vertex (area 2pi/3, radius R_c = 0.8654) instead of the
                disc of radius l/2 (area 2A_V):  N_V <= #[T, T+R_c) + A(V_{rho - R_c}) / (2pi/3)
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bd
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
KFF = 2.0
def log_M(T, la, P):
    d = M.pre(T, 6)
    if d is None: return None
    k = P['k']; wE = P['wE']
    fw = lse(d['nv0'], log(max(.5, wE)) + d['lay'])
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2
    if P.get('kite'):
        sh, cell = RC, 2 * math.pi / 3
        NVs = Tt.llayer(T, T, T + RC, smooth=True)
    else:
        sh, cell = L / 2, 2 * S.A_V
        NVs = d['NVs']
    area = log(2 * math.pi) + la - S.c_new * (rho - sh - S.r1)
    NV = lse(NVs, lse(area, d['flo']) - log(cell))
    if P.get('start', 'y') == 'face':
        y0 = lse(lse(log(1 + KFF) + NV, d['Fnew']), log(2 * k - 6))
        fz = M.FZ(rho + L)
        y0 = lse(y0, log(math.exp(la) + 2) + log(fz))
    else:
        y0 = lse(log(1 + Tt.KF) + NV, d['Fold'])
    const = lse(d['Fnew'], log(M.CMAX * k - 6))
    y1 = lse(y0 + d['u1'], const + d['g11']); y2 = lse(y0 + d['u2'], const + d['g12'])
    lsh = log(math.exp(la) + 2)
    y1 = lse(y1, lsh + d['e1']); y2 = lse(y2, lsh + d['e2'])
    Cc = lse(y2, log(P.get('cfl', 2.0)) + d['fL'])
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
bd.log_M = log_M
if __name__ == '__main__':
    rows = [("check: audited chain", {}),
            ("(i) start face-form", dict(start='face')),
            ("(ii) |C| <= y + f_L (audit-shellK)", dict(cfl=1.0)),
            ("(ii') |C| <= y + f_L/2 (cone floor <= 1)", dict(cfl=0.5)),
            ("(iii) kites for N_V", dict(kite=True)),
            ("(i)+(ii)+(iii)", dict(start='face', cfl=1.0, kite=True)),
            ("(i)+(ii')+(iii)", dict(start='face', cfl=0.5, kite=True)),
            ("K_near (i)+(ii)+(iii)", dict(start='face', cfl=1.0, kite=True, tc=1.5, cst=3, wC=0.0, wE=2/3)),
            ("C' (i)+(ii)+(iii)", dict(start='face', cfl=1.0, kite=True, tc=49/6, cst=11, wC=2/7, wE=26/49)),
            ("C'' cone6 (i)+(ii)+(iii)", dict(start='face', cfl=1.0, kite=True, cst=7, wC=6/11)),
            ]
    for lab, kw in rows:
        print("%-42s %.3f (T*=%.1f)" % ((lab,) + bd.bound(**kw)), flush=True)
