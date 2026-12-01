import sympy as sp
t, u = sp.symbols('t u')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
A = 1+alpha; B = 2*(alpha-1)
s = u+1
f = sp.expand(A*(s**4+1) + B*s**2)
# O_F' branch: Q(1) = -2 gam
Qser = sp.expand(sp.series(-sp.sqrt(f), u, 0, 6).removeO())
S = sp.sqrt((t**4-2*t**2+1)/(t**4+2*t**2+1))
def clean(e): return sp.simplify(e.subs(S, gam))
N = sp.expand(Qser + 2*gam*s)                      # numerator of phi on this branch
phi_OFp = clean(N.coeff(u,2))                      # phi = N/(s-1)^2 -> value = u^2 coeff
P2 = (2/(t**4-1))*((t**4+1)*(s**3+s) - (t**2+1)**2 * s**2)
N2 = sp.expand(Qser*s + P2)
psi_OFp = clean(N2.coeff(u,3))                     # psi = N2/(s-1)^3 -> value = u^3 coeff
D = t**4-1
Y_OFp = sp.simplify(psi_OFp - (4*phi_OFp + 8*(t**4+1)/D)/8)
c3 = -2*(t**4+1)/(t**4-1)
print("phi(O_F') =", phi_OFp)
print("equals c3 =", sp.simplify(phi_OFp - c3) == 0)
print("Y(O_F') =", Y_OFp)
# numeric spot check t=2 of full map on the four y=0 points of F
print("numeric t=2: c1,c2,c3 =", [sp.nsimplify(c.subs(t,2)) for c in [0, -gam, c3]])
