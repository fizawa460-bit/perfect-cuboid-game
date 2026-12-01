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
eq1q, _ = sp.div(eq1, (s-1)**2, s)
eq2q, _ = sp.div(eq2, (s-1)**2, s)
print("deg eq1q:", sp.Poly(eq1q, s).degree(), "deg eq2q:", sp.Poly(eq2q, s).degree())
# eq1q is linear in s: solve
a1 = sp.expand(eq1q).coeff(s,1); a0 = sp.expand(eq1q).coeff(s,0)
s_sol = sp.simplify(-a0/a1)
rel = sp.together(eq2q.subs(s, s_sol))
num = sp.factor(sp.fraction(rel)[0])
print("relation numerator:")
print(num)
import pickle
with open('/tmp/rel22.pkl','wb') as fh: pickle.dump(str(sp.fraction(rel)[0]), fh)
