import sys, math; sys.path.insert(0, sys.argv[1])
from chain2 import *
# a_s closed form vs midpoint quadrature
def a_s_q(r, N=200000):
    h = (pi/8)/N; s = 0.0
    for i in range(N):
        th = (i+0.5)*h; s += cosh(min(r, atanh(tanh(HL)/cos(th)))) - 1
    return 16*s*h
for r in (HL, 0.78, 0.79, 0.80, RC-0.015, RC):
    print("a_s(%.6f) closed %.9f quad %.9f" % (r, a_s(r), a_s_q(r)))
print("a_s(Rc) vs 2pi/3:", a_s(RC), 2*pi/3, " 2pi q0:", 2*pi*Q0, a_s(HL))
print("W(0.015) = %.10f" % W(0.015))
# J_R
def JRq(R, n=200000):
    r = tanh(R/2); h = r/n; s = 0.0
    for k in range(n):
        p = (k+0.5)*h; s += (1-p*p/(r*r))*4/(1-p*p)**2
    return s*h
for R in (1.0, 2.0): print("R", R, "J closed %.10f quad %.10f G1 %.5f G2 %.5f" % (JR(R), JRq(R), G1(R), G2(R)))
for tm in (7.93, 6.93):
    print("tm", tm, "K1 old %.4f K*R1 %.4f K*R2 %.4f K*R1 no-pt %.4f" % (K1_old(tm), K1_star(tm, 1.0), K1_star(tm, 2.0), K1_star(tm, 1.0, False)))
# Iint vs quadrature
def Iq(L, d, n=200000):
    h = L/n; s = 0.0
    for i in range(n):
        u = (i+0.5)*h; s += min(exp(u), exp(d+L-u))*cosh(L-u)
    return s*h
for L, d in ((11.2, 0), (10.2, 1.2), (6.4, 1.02), (3.0, 5.0)):
    print("I(%.2f,%.2f) closed %.8e quad %.8e" % (L, d, Iint(L, d), Iq(L, d)))
print("seedT", seedT(), "Rc", RC, "R1", R1, "ell", ELL)
for row in ROWS: print(row, "eps0", eps0(ROWS[row][4], row))
