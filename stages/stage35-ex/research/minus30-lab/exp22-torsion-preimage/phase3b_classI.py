import sympy as sp
t, s, phi, psi, Y = sp.symbols('t s phi psi Y')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
bp = 2*t/(t**2+1)   # beta' = sqrt(beta)
A = gam*(alpha + 2*beta)/alpha
f = alpha*s**4 + (2*alpha + 4*beta)*s**2 + alpha
# model: Q = phi s^2 - gam ; psi s = phi + A ; substitute s = (phi+A)/psi into Q^2 = f(s)
ss = (phi + A)/psi
rel = sp.together((phi*ss**2 - gam)**2 - (alpha*ss**4 + (2*alpha+4*beta)*ss**2 + alpha))
num = sp.factor(sp.fraction(rel)[0])
print("relation factors:")
fac = None
for fac_, e in sp.factor_list(num)[1]:
    P = sp.Poly(fac_, phi, psi)
    print("   deg_phi", P.degree(phi), "deg_psi", P.degree(psi), "exp", e)
    if P.degree(psi) == 2 and P.degree(phi) == 3: fac = fac_
print("genuine factor:", sp.factor(fac))
# complete the square in psi
A2 = sp.expand(fac).coeff(psi, 2); B1 = sp.expand(fac).coeff(psi, 1)
relY = sp.expand(fac.subs(psi, Y - B1/(2*A2)))
print("Y coeff (want 0):", sp.simplify(sp.expand(relY).coeff(Y, 1)))
cubic = sp.expand(relY - relY.coeff(Y, 2)*Y**2)
lc = cubic.coeff(phi, 3)
monic = sp.expand(cubic/lc)
d = sp.simplify(-lc/relY.coeff(Y, 2))
print("model: Y^2 = d * monic(phi), d =", sp.simplify(d))
print("monic cubic:", sp.factor(monic))
roots = sp.solve(monic, phi)
print("2-torsion phi-values:", [sp.simplify(r) for r in roots])
# j check vs E4: j = 256 (a^2+ab+b^2)^3 / (a^2 b^2 (a+b)^2) for Y^2 = X(X-a)(X-b)... E4 roots {0, alpha, -beta}
jE4 = 256*(alpha**2 + alpha*beta + beta**2)**3/(alpha**2 * beta**2)   # (a+b)^2 = 1 used: roots 0,a=alpha,b=-beta: a^2-ab+b^2 = alpha^2+alpha beta+beta^2; (a-b)^2=(alpha+beta)^2=1
r = roots
a_, b_ = sp.simplify(r[0]-r[2]), sp.simplify(r[1]-r[2])
jMine = sp.simplify(256*(a_**2 - a_*b_ + b_**2)**3/(a_**2 * b_**2 * (a_-b_)**2))
print("j matches E4:", sp.simplify(jMine - jE4) == 0)
import pickle
pickle.dump({'roots': [str(x) for x in roots], 'A': str(A), 'd': str(d), 'monic': str(monic)}, open('/tmp/classI_pts.pkl','wb'))
