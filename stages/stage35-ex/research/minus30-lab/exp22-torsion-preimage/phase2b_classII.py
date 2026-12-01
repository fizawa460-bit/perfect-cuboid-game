import sympy as sp
t, w, eta, X, Y = sp.symbols('t w eta X Y')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
# w-chart: s = 1 + 1/w, eta = Q w^2 ; F(w) = w^4 f(1+1/w)
s_expr = 1 + 1/w
f_s = A*(s_expr**4+1) + B*s_expr**2
F = sp.expand(w**4 * f_s)
print("F(w) coeffs ok:", sp.expand(F - ((2*A+B)*w**4 + (4*A+2*B)*w**3 + (6*A+B)*w**2 + 4*A*w + A))==0)
# u = (eta - 2 gam (w^2+w))/w^2 ; X = 1/u ; eta = w^2/X + 2 gam (w^2+w)
eta_expr = w**2/X + 2*gam*(w**2+w)
# Y = X^2 * w * v, v = u + 4 gam (w+1)/w  ->  Y = X w + 4 gam X^2 (w+1)
# => w = (Y - 4 gam X^2) / (X (1 + 4 gam X))
w_expr = (Y - 4*gam*X**2)/(X*(1+4*gam*X))
eq = sp.together(eta_expr.subs(w, w_expr)**2 - F.subs(w, w_expr))
num = sp.factor(sp.fraction(eq)[0])
print("numerator factors:")
for fac, exp in sp.factor_list(sp.fraction(eq)[0])[1]:
    print("  deg X,Y:", sp.Poly(fac, X, Y).total_degree(), " exp:", exp)
sp.save = None
import pickle
with open('/tmp/phase2b_num.pkl','wb') as fh: pickle.dump(str(sp.fraction(eq)[0]), fh)
