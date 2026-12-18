"""13.25 chain (keff-scripts/chain1325_keff.py, imported read-only) at the k_eff-equivalent of the shifted depth:
(2,2): 4 + 2 e^Delta;  k_eff = 8 (area version).  Uniform k_eff scaling = approximation (exact for bands far from 0)."""
import sys, os, math
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, os.path.join(F, 'keff-scripts'))
import chain1325_keff as C
for ke in (4 + 2 * math.exp(1.4537), 8.0):
    C.setk(ke)
    b, Tb = C.bd.bound(start='face', cfl=1.0, kite=True); print("k_eff=%.3f  C'' %.3f (T*=%.1f)" % (ke, b, Tb), flush=True)
