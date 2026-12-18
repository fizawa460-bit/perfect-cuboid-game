# sensitivity only: 13.25 chain at k_eff = 8 (every defect paid at 2pi)
import chain1325_keff as C, bd
C.setk(8.0)
print("k_eff=8  C'' %.3f (T*=%.1f)" % bd.bound(start='face', cfl=1.0, kite=True))
