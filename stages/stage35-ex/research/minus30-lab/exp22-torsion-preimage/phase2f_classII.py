import sympy as sp
t, s, phi, psi = sp.symbols('t s phi psi')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
A = 1+alpha; B = 2*(alpha-1)
f = A*(s**4+1) + B*s**2
P2 = (2/(t**4-1))*((t**4+1)*(s**3+s) - (t**2+1)**2 * s**2)
Qexpr = phi*(s-1)**2 - 2*gam*s
eq1 = sp.expand(psi*(s-1)**3 - (Qexpr*s + P2))
eq2 = sp.expand(Qexpr**2 - f)
res = sp.resultant(eq1, eq2, s)
num, den = sp.fraction(sp.together(res))
fl = sp.factor_list(num)
print("denominator:", sp.factor(den))
for fac, e in fl[1]:
    P = sp.Poly(fac, phi, psi)
    print("factor total deg:", P.total_degree(), "exp:", e, "| deg psi:", P.degree(psi), "deg phi:", P.degree(phi))
import pickle
with open('/tmp/res22.pkl','wb') as fh: pickle.dump(str(num), fh)
