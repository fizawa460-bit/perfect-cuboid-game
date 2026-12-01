import sympy as sp
t, s, phi, psi, Y = sp.symbols('t s phi psi Y')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
f = A*(s**4+1) + B*s**2
D = t**4-1
rel = (phi**3*t**8 + 2*phi**3*t**6 - 2*phi**3*t**2 - phi**3 + 2*phi**2*t**8 + 4*phi**2*t**6 + 4*phi**2*t**4 + 4*phi**2*t**2 + 2*phi**2 + 4*phi*psi*t**8 - 8*phi*psi*t**4 + 4*phi*psi - 2*phi*t**8 + 2*phi - 4*psi**2*t**8 + 8*psi**2*t**4 - 4*psi**2 + 8*psi*t**8 - 8*psi - 4*t**8 - 8*t**4 - 4)
rel = sp.expand(rel / D**2)
# complete the square: rel = -4 psi^2 + (4 phi + 8 (t^4+1)/D) psi + R(phi)
a_psi = sp.expand(rel).coeff(psi,1)
shift = a_psi/(-8)   # psi = Y + shift  with -4 psi^2 + a psi -> -4(Y^2) + (a + 8 shift) Y ... choose to kill Y coeff: psi = Y - a/8? For -4psi^2 + a psi: psi = Y + a/8 gives -4Y^2 + const
relY = sp.expand(rel.subs(psi, Y + a_psi/8))
print("Y-coefficient (should be 0):", sp.expand(relY).coeff(Y,1))
g = sp.expand(-relY/4)   # Y^2 = g(phi) form: relY = -4 Y^2 + 4 g(phi)?? print structure
print("relY =", sp.factor(relY))
# extract cubic in phi: relY should be -4*Y^2 + cubic(phi)
cubic = sp.expand(relY + 4*Y**2)
print("cubic part in phi:", sp.factor(cubic))
roots = sp.solve(sp.Eq(cubic, 0), phi)
print("phi-values at 2-torsion (roots of cubic):", [sp.simplify(r) for r in roots])
# j-invariant check of this model: Y^2 = cubic(phi)/(-4)?? careful: relY=0 -> 4 Y^2 = cubic -> Y^2 = cubic/4
cub = sp.Poly(cubic/4, phi)
c3,c2,c1,c0 = cub.all_coeffs()
# for Y^2 = phi^3 + a phi^2 + b phi + c: depress and compute j
a,b,c = c2/c3, c1/c3, c0/c3
p_ = b - a**2/3; q_ = 2*a**3/27 - a*b/3 + c
j = sp.simplify(1728 * (4*p_**3)/(4*p_**3 + 27*q_**2))
jE3 = 64*(t**4 + 3)**3*(3*t**4 + 1)**3/((t - 1)**4*(t + 1)**4*(t**2 + 1)**4*(t**4 + 1)**2)
print("j matches E3:", sp.simplify(j - jE3) == 0)
import pickle
with open('/tmp/roots22.pkl','wb') as fh: pickle.dump([str(r) for r in roots], fh)
