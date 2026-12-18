import tr, numpy as np
from math import sinh, acosh, sqrt
ELL = acosh(1+sqrt(2))
viol = 0; n = 0; worst = 0
for T in [12.3086, 13.0, 13.658, 14.7, 16.0]:
    for d in [0.0, 1.02, 1.2]:
        Ls = np.linspace(0.3, T-6, 600)
        Es = [tr.E(T, L, d) for L in Ls]
        for a, b in zip(Es[:-1], Es[1:]):
            n += 1
            if b < a: viol += 1; worst = max(worst, (a-b)/a)
print("E2 monotone in L: pairs %d violations %d worst rel drop %.2e" % (n, viol, worst))
# ratio sinh(E/2)/sinh L on [ELL, top], d=0
viol=0; n=0; worst=0
for T in [12.3086, 13.0, 13.658, 14.7, 16.0]:
    for top in [4.8969, 8.0, 10.0, T-2.3]:
        Ls = np.linspace(ELL, top, 800); r = [sinh(tr.E(T, L, 0)/2)/sinh(L) for L in Ls]
        n += 1
        if max(r) > r[-1]*(1+1e-12): viol += 1; worst = max(worst, max(r)/r[-1]-1)
print("ratio max at top: cases %d violations %d" % (n, viol))
