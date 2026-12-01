import sympy as sp

t = sp.symbols('t')
alpha = ((t**2-1)/(t**2+1))**2
beta  = 4*t**2/(t**2+1)**2
assert sp.simplify(alpha+beta-1)==0

# Repo 35-08 models: Y^2 = X(X-a)(X-b), roots {0,a,b}
models = {
 'E4': (alpha, -beta),
 'E3': (alpha, -1),
 'E2': (beta,  1),
 'E1': (alpha+1, 1),
 'E0': (1-alpha**2, 1),
}

def j_of(a,b):
    return sp.simplify(256*(a**2-a*b+b**2)**3/(a**2*b**2*(a-b)**2))

def disc_of(a,b):  # disc_X of cubic RHS
    return sp.simplify(a**2*b**2*(a-b)**2/1)  # disc = a^2 b^2 (a-b)^2 for roots 0,a,b times leading^... monic cubic: prod_{i<j}(ri-rj)^2
    # monic cubic with roots 0,a,b: disc = (0-a)^2(0-b)^2(a-b)^2 = a^2 b^2 (a-b)^2

J = {}
print("=== j-invariants ===")
for k,(a,b) in models.items():
    J[k] = sp.factor(j_of(a,b))
    print(k, "j =", J[k])

print()
print("=== discriminant self-check vs 35-08 JSON (Delta = 16*disc) ===")
expect = {
 'E4': 16*t**4*(t-1)**4*(t+1)**4/(t**2+1)**8,
 'E3': 4*(t-1)**4*(t+1)**4*(t**4+1)**2/(t**2+1)**8,
 'E2': 16*t**4*(t-1)**4*(t+1)**4/(t**2+1)**8,
 'E1': 4*(t-1)**4*(t+1)**4*(t**4+1)**2/(t**2+1)**8,
 'E0': 64*t**4*(t-1)**8*(t+1)**8*(t**4+1)**2/(t**2+1)**16,
}
for k,(a,b) in models.items():
    d = sp.simplify(disc_of(a,b))
    print(k, "disc match:", sp.simplify(d - expect[k])==0)

print()
print("=== pairwise j equality (Qbar(t)-isomorphism) ===")
keys = list(models)
for i in range(len(keys)):
    for k in range(i+1, len(keys)):
        d = sp.simplify(J[keys[i]] - J[keys[k]])
        print(keys[i], keys[k], "j equal:", d==0)

print()
print("=== numeric j at t=2 (alpha=9/25, beta=16/25) ===")
for k in keys:
    print(k, sp.nsimplify(J[k].subs(t,2), rational=True))
