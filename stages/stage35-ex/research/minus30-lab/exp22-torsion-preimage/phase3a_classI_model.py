import sympy as sp
t, s, phi, psi, Y = sp.symbols('t s phi psi Y')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
# F_I (forget p), gauge d=1: x^2+y^2=beta, y^2+alpha=q^2 ; s=y/(x+beta'), Q=q(1+s^2)
# Q^2 = alpha s^4 + (2 alpha + 4 beta) s^2 + alpha ; origin (0, gam), conjugate (0,-gam)
f = alpha*s**4 + (2*alpha + 4*beta)*s**2 + alpha
u = sp.Symbol('u')
Qser = sp.expand(sp.series(-sp.sqrt(f.subs(s, u)), u, 0, 7).removeO())  # conjugate branch at s=0
Q = sp.Symbol('Q')
def conds(N, order):
    e = sp.expand(N.subs(Q, Qser))
    return [sp.simplify(e.coeff(s, k)) for k in range(order)]
# phi in L(2O)
p2,p1,p0,r0 = sp.symbols('p2 p1 p0 r0')
Np = p2*s**2+p1*s+p0 + Q*r0
M,_ = sp.linear_eq_to_matrix(conds(Np,2), [p2,p1,p0,r0])
ns = M.nullspace(); print("phi nullspace dim:", len(ns))
Nphi = None
for v in ns:
    cand = sum(v[i]*[s**2,s,1,Q][i] for i in range(4))
    if sp.expand(cand - s**2) != 0 and cand != 0: Nphi = sp.expand(cand)
print("Nphi =", Nphi)
r_phi = Nphi.coeff(Q)
phi_of = Nphi/s**2
# psi in L(3O)
p3,p2_,p1_,p0_,r1,r_0 = sp.symbols('p3 p2_ p1_ p0_ r1 r_0')
Ns = p3*s**3+p2_*s**2+p1_*s+p0_ + Q*(r1*s+r_0)
M2,_ = sp.linear_eq_to_matrix(conds(Ns,3), [p3,p2_,p1_,p0_,r1,r_0])
ns2 = M2.nullspace(); print("psi nullspace dim:", len(ns2))
Npsi = None
for v in ns2:
    cand = sum(sp.expand(v[i]*[s**3,s**2,s,1,Q*s,Q][i]) for i in range(6))
    if cand == 0: continue
    if sp.simplify(cand.subs({s:0, Q:gam})) == 0: continue   # pole order < 3 at origin
    Npsi = cand; break
print("Npsi =", Npsi)
psi_of = Npsi/s**3
# eliminate
Qexpr = (phi*s**2 - (Nphi - r_phi*Q))/r_phi
eq1 = sp.expand(psi*s**3 - Npsi.subs(Q, Qexpr))
eq2 = sp.expand(Qexpr**2 - f)
g = sp.gcd(eq1, eq2, s)
eq1q,_ = sp.div(eq1, g, s); eq2q,_ = sp.div(eq2, g, s)
print("degrees after gcd:", sp.Poly(eq1q,s).degree(), sp.Poly(eq2q,s).degree())
if sp.Poly(eq1q, s).degree() > sp.Poly(eq2q, s).degree(): eq1q, eq2q = eq2q, eq1q
a1 = sp.expand(eq1q).coeff(s,1); a0 = sp.expand(eq1q).coeff(s,0)
s_sol = sp.simplify(-a0/a1)
rel = sp.together(eq2q.subs(s, s_sol))
num = sp.factor(sp.fraction(rel)[0])
print("relation numerator factors:")
for fac_, e in sp.factor_list(num)[1]:
    print("   deg_phi", sp.Poly(fac_, phi, psi).degree(phi) if fac_.has(phi) else 0,
          "deg_psi", sp.Poly(fac_, phi, psi).degree(psi) if fac_.has(psi) else 0, ":", sp.factor(fac_))
import pickle
pickle.dump({'Nphi': str(Nphi), 'Npsi': str(Npsi), 'r_phi': str(r_phi), 'num': str(num)}, open('/tmp/classI_model.pkl','wb'))
