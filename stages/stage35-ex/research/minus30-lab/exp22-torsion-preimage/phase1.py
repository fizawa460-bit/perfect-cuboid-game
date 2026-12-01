import sympy as sp
t = sp.symbols('t')
alpha = ((t**2-1)/(t**2+1))**2   # = (e/d)^2
beta  = 4*t**2/(t**2+1)**2       # = (z/d)^2 ; alpha+beta=1

def j_roots(a,b):  # Y^2 = X(X-a)(X-b)
    return sp.simplify(256*(a**2-a*b+b**2)**3/(a**2*b**2*(a-b)**2))

def j_cross(lam):  # j from a cross-ratio of the 4 pencil roots
    return sp.simplify(256*(1-lam+lam**2)**3/(lam**2*(1-lam)**2))

# forgetful quotients: pencil det gives binary quartic; cross-ratios derived by hand:
# forget d : roots {0, oo, -alpha, -1/alpha} -> lam = alpha^2
j_fd = j_cross(alpha**2)
# forget x : roots {0, oo, -1, alpha} -> lam = -1/alpha
j_fx = j_cross(-1/alpha)
# forget p : roots {0, oo, -1, alpha/beta} -> lam = -beta/alpha
j_fp = j_cross(-beta/alpha)

classes = {'I {E4,E2}': j_roots(alpha, -beta), 'II {E3,E1}': j_roots(alpha, -1), 'III {E0}': j_roots(1-alpha**2, 1)}
for name, jf in [('forget d', j_fd), ('forget x', j_fx), ('forget p', j_fp)]:
    for cname, jc in classes.items():
        if sp.simplify(jf - jc) == 0:
            print(f"{name}  ==  class {cname}")
