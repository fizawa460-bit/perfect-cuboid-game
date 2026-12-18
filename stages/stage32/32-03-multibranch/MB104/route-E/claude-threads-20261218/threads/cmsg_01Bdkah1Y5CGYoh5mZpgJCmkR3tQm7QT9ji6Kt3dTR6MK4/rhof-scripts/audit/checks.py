import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indepR import *
h = lambda L: math.exp(2*L) - 2*L - 1 - 2*(L*math.cosh(L) - math.sinh(L))
print("min h on (0,40]:", min(h(0.001*i) for i in range(1, 40001)) > 0)
print("I closed vs Simpson (d=0,1):", max(abs(Icl(L, d)/Iquad(L, d) - 1) for L in (0.7, 2, 4.9, 9.9, 12.3) for d in (0, 1)))
print("I(12.3,0)/old:", Iquad(12.3, 0)/((12.3*math.exp(12.3) + math.sinh(12.3))/2))
bad = n = 0
for T in [12.3 + 0.25*i for i in range(120)]:
    prev = 0; L = 0.2
    while L < T:
        E = D2(T, L, 0)
        if E == math.inf or E > ELL: break
        g = math.sinh(E/2)/math.sinh(L); n += 1; bad += g < prev - 1e-15; prev = g; L += 0.002
print("sinh(E/2)/sinh L violations:", bad, "of", n)
for T, L, d in [(17.48, 12.28, 0), (17.48, 9.86, 1)]:
    b, K1 = betaK(taumin(T, L, d)); print("lemma/exact-profile", T, L, d, D2(T, L, d)/(K1*J_exact(T, L, d)), "tau_min", taumin(T, L, d), "beta,K1", b, K1)
for T in (17.475, 18.24):
    La, rf, ok = transport(T, True); print(T, "La rf ok", La, rf, ok, "T-rf-2", T-rf-2, "rf+l", rf+ELL)
