import lpy, math, sys
from lpshell import L
# minimal K_f alone
for lam in (0.20,0.23,0.2497):
    for fl in (0.3,3.0):
        phi,K,p,tau=lpy.solve(lam,ret=True,fl=fl)
        print("lam=%.4f fl=%.1f phi=%.4f K_f=%.4f K_n=%s"%(lam,fl,phi,K[1],{n:round(K[n],3) for n in range(2,8)}),flush=True)
