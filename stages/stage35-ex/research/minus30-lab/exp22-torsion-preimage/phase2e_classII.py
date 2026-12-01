import sympy as sp
t, u = sp.symbols('t u')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
s = u + 1
f = sp.expand(A*(s**4+1) + B*s**2)
S = sp.sqrt((t**4-2*t**2+1)/(t**4+2*t**2+1))
def clean(e): return sp.simplify(e.subs(S, gam))
Qser = sp.expand(sp.series(-sp.sqrt(f), u, 0, 6).removeO())
Q = sp.Symbol('Q')
# psi numerator: P(s) deg<=3 + Q*R(s), deg R<=1 ; kill coeffs u^0,u^1,u^2 on O_F' branch
p3,p2,p1,p0,r1,r0 = sp.symbols('p3 p2 p1 p0 r1 r0')
Npsi = p3*s**3+p2*s**2+p1*s+p0 + Q*(r1*s+r0)
expr = sp.expand(Npsi.subs(Q, Qser))
conds = [clean(expr.coeff(u,k)) for k in range(3)]
M,b = sp.linear_eq_to_matrix(conds, [p3,p2,p1,p0,r1,r0])
ns = M.nullspace()
print("psi nullspace dim:", len(ns))
for v in ns: print([clean(x) for x in v])
