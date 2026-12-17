# independent plain-arithmetic check of the final C'' row (all switches + G) at the reported T*, a = 10^{14.88}:
# the chain inequality a <= 9 + 5.5 * M_w(a, T) must hold with (near) equality at the fixed point.
import math, shells as S, exactk as X
from renewal import make_u
KN = {2: 14/5, 3: 12/5, 4: 2.0, 5: 8/5, 6: 6/5, 7: 4/5}; U = make_u(KN)
L = S.L; k = 4; CH2 = math.cosh(L/2) - 1; AV = S.A_V; sig = S.sig; c = S.c_new; r1 = S.r1
tau = __import__('lpshell').taus(5.0)
lay = lambda s1, s2: k * (math.cosh(s2 + L/2) - math.cosh(max(s1 - L/2, 0))) / CH2     # vertex count bound (A_V units)
def Mw(a, T, wC=2/11, E=6/11):
    Lam = X.Lam_cf(T); rho = (Lam - L)/2; rf = X.rho_f(T)
    f_w = k * (math.cosh(L + L/2) - 1)/CH2 + E * lay(L, T)
    F = 0.5 * sum((KN[n] - KN.get(n+1, 0)) * lay(T - tau[n+1], T) for n in range(2, 8))
    r = rho - L/2
    NV = lay(T, T + L/2)/2 + (2*math.pi*a*math.exp(-c*(r - r1)) + sig*k*math.pi*math.sinh(T))/(2*AV)
    y0 = (1 + 16/5)*NV + F
    yrf = F + y0*U(rf - rho); ylam = F + y0*U(Lam - L - rho)
    C = ylam + 2*lay(T - L, T)
    return f_w + yrf + (1 + wC)*C
for la10, T in ((14.88, 26.4), (14.89, 26.4), (14.87, 26.4)):
    a = 10**la10; rhs = 9 + 5.5*Mw(a, T)
    print("log10 a=%.2f T=%.1f  log10 rhs=%.4f  -> %s" % (la10, T, math.log10(rhs), "a >= rhs (no contradiction)" if a >= rhs else "a < rhs"))
