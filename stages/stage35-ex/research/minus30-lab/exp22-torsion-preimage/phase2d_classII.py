import sympy as sp
t, u = sp.symbols('t u')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
A = 1+alpha; B = 2*(alpha-1)
s = u + 1
f = A*(s**4+1) + B*s**2
# branch series at O_F' : Q(0) = -2 gam
Qser = sp.series(-sp.sqrt(sp.expand(f)), u, 0, 5).removeO()
Qser = sp.expand(Qser)
print("Qser coeffs:", [sp.simplify(Qser.coeff(u,k)) for k in range(4)])

Q = sp.Symbol('Q')
p2,p1,p0,r0 = sp.symbols('p2 p1 p0 r0')
Nphi = p2*s**2 + p1*s + p0 + Q*r0
expr = sp.expand(Nphi.subs(Q, Qser))
conds = [sp.simplify(expr.coeff(u,k)) for k in range(2)]
print("conds:", conds)
M, b = sp.linear_eq_to_matrix(conds, [p2,p1,p0,r0])
print("nullspace:", M.nullspace())
