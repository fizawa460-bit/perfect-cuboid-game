"""Size of each term of the new chain at the fixed point (C'' row, 'free' mode)."""
import math, sys
import rn
S, Tt, L, lse, log = rn.S, rn.Tt, rn.L, rn.lse, rn.log
L10 = math.log(10)
rn.MODE = 'free'
P = dict(rn.bd.DEF); P.update(cfl=1.0)
b, Tb = rn.bd.bound(cfl=1.0)
la = b * L10
for T in (Tb - 1, Tb, Tb + 1):
    k = 4; Lam = T - S.kappaT(T); rf = S.rho_f(T); T0 = T - rn.RC
    fw = lse(log(k) + S.logNv(L), log(6/11) + Tt.llayer(T, L, T))
    area = lambda r: log(3) + la - S.c_new * (r - rn.RC - S.r1)
    flo = log(3 / (2 * math.pi)) + log(S.sig * k * math.pi) + S.g['lsinh'](T0)
    NL = log(1.5) + Tt.llayer(T, T0, T)
    fL = Tt.llayer(T, T - L, T)
    print("T=%.1f Lam=%.2f rho_f=%.2f | log10: fw %.2f  area(rho_f) %.2f  area(Lam-l) %.2f  floorL %.2f  N_L %.2f  f_L %.2f  M %.2f"
          % (T, Lam, rf, fw / L10, area(rf) / L10, area(Lam - L) / L10, flo / L10, NL / L10, fL / L10, rn.log_M(T, la, P) / L10))
print("bound %.3f T*=%.1f" % (b, Tb))
