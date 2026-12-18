"""sub-label6: chain values for the capacity bound  loss(U) <= sum_v (1 + m_v*D) + cross,
   D(K, eps) = (K-1)/3 + (16-K)*min(1/3, 2*eps/lam),  K = |Theta_U cap S16|, eps = P(U)/sum_v m_v, lam = 0.4402 (winding.py).
Worst case over K is K = 16 -> D = 5 (= C'') for every eps: no unconditional gain.  Rows below are conditional.
Same row format and chain setup as label5-scripts/chain5.py (smooth loss 1+2D, cone loss 1+D, cst 23)."""
import sys, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(ROOT, 'layer-scripts')); sys.path.insert(0, os.path.join(ROOT, 'collar2-scripts'))
import chain_layer as LY
CC = LY.M; CL = LY.CL
CL.use_weights({2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5})
LAM = 0.4402
def Dfun(K, eps): return Fr(K - 1, 3) + (16 - K) * min(Fr(1, 3), Fr(2 * eps / LAM).limit_denominator(10**6))
def row(lab, D, cst=23):
    D = Fr(D); ls, lc = 1 + 2 * D, 1 + D
    return (lab, cst, float(ls / 2), float(lc / ls), float(lc / ls))
rows = [("check C'' (7+2, 5.5, 6/11, 2/11)", 9, 5.5, 6/11, 2/11),
        row("any K, any eps (worst K=16): D=5", Dfun(16, 0.0))]
for K in (4, 8, 12, 13, 15):
    rows.append(row("fat (eps=0), K<=%d: D=%s" % (K, Dfun(K, 0)), Dfun(K, 0)))
for eps in (0.01, 0.03, 0.073):
    rows.append(row("K<=12, eps=%.3f: D=%.3f" % (eps, float(Dfun(12, eps))), Dfun(12, eps)))
def show(title):
    print(title, flush=True)
    for lab, cst, tc, wE, wC in rows:
        b, T = CL.bound(cst, tc, wC=wC, wE=wE)
        print("  %-40s a <= %3d + %.3f M : %.2f (T*=%.1f)" % (lab, cst, tc, b, T), flush=True)
CC.run('new', 'max', cmax=2); show("collar2 chain (13.88 basis, audited)")
LY.run(layer=False, neck=True); show("layer chain (13.65 basis, unaudited)")
