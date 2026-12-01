import sympy as sp
t, s, Q, phi, psi = sp.symbols('t s Q phi psi')
gam = (t**2-1)/(t**2+1)          # sqrt(alpha) in Q(t)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
f = A*(s**4+1) + B*s**2           # quartic: Q^2 = f(s), from F (forget x), d=1 gauge
assert sp.expand(f - ((1-s**2)**2 + alpha*(1+s**2)**2)) == 0

# X-coordinate candidate: phi = (Q - 2*gam*s)/(s-1)^2  in L(2 O_F), O_F=(s,Q)=(1,2 gam)
# Y-coordinate candidate: psi = Q*s/(s-1)^3 in L(3 O_F)
Qexpr = phi*(s-1)**2 + 2*gam*s    # Q in terms of phi, s
eq1 = sp.expand(psi*(s-1)**3 - Qexpr*s)          # psi definition
eq2 = sp.expand(Qexpr**2 - f)                    # quartic equation
res = sp.resultant(eq1, eq2, s)
res = sp.factor(res)
print("resultant (Weierstrass relation, up to factor):")
print(res)
