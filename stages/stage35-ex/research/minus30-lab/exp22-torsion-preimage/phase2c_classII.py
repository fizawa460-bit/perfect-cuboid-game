import sympy as sp
t, s = sp.symbols('t s')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
f = A*(s**4+1) + B*s**2

# Branch of Q at O_F' (s=1, Q=-2 gam): Taylor series in (s-1)
Qser = sp.series(-sp.sqrt(f), s, 1, 5).removeO()
def vanish_coeffs(N, order):
    """coefficients of (s-1)^0..(s-1)^(order-1) in N with Q replaced by branch series"""
    expr = sp.expand(N.subs(sp.Symbol('Q'), Qser))
    return [sp.expand(expr).coeff(s-1, k) for k in range(order)]

Q = sp.Symbol('Q')
# ---- phi in L(2 O_F): numerator P(s) + Q*r0, deg P<=2, denominator (s-1)^2; kill order-2 pole at O_F'
p2,p1,p0,r0 = sp.symbols('p2 p1 p0 r0')
Nphi = p2*s**2 + p1*s + p0 + Q*r0
conds = vanish_coeffs(Nphi, 2)
sol = sp.linsolve(conds, (p2,p1,p0,r0))
print("phi nullspace (params):", sol)
