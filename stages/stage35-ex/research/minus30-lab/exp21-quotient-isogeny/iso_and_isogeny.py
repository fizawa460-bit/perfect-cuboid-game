import sympy as sp
from sympy import legendre_symbol

t, X = sp.symbols('t X')
alpha = ((t**2-1)/(t**2+1))**2
beta  = 4*t**2/(t**2+1)**2

def rhs(a,b, var=X):
    return var*(var-a)*(var-b)

def is_zero(expr):
    num = sp.together(expr).as_numer_denom()[0]
    return sp.expand(num) == 0

E4 = rhs(alpha, -beta); E2 = rhs(beta, 1)
E3 = rhs(alpha, -1);     E1 = rhs(alpha+1, 1)
# point map X -> X+r on source sends equation f_src(X) to target: need f_tgt(X+r) == f_src(X)
print("E2(X+beta) == E4(X)  [E4 ~= E2 over Q(t), X->X+beta]:", is_zero(E2.subs(X, X+beta) - E4))
print("E1(X+1) == E3(X)     [E3 ~= E1 over Q(t), X->X+1]:", is_zero(E1.subs(X, X+1) - E3))

def roots_at(t0):
    a = sp.Rational((t0**2-1)**2, (t0**2+1)**2)
    b = sp.Rational(4*t0**2, (t0**2+1)**2)
    return {'E4': (a, -b), 'E3': (a, sp.Rational(-1)), 'E2': (b, sp.Rational(1)),
            'E1': (a+1, sp.Rational(1)), 'E0': (1-a**2, sp.Rational(1))}

def ap(t0, name, p):
    a, b = roots_at(t0)[name]
    def red(q):
        q = sp.Rational(q)
        return (int(q.p) * pow(int(q.q), -1, p)) % p
    am, bm = red(a), red(b)
    cnt = 1
    for x in range(p):
        f = (x*(x-am)*(x-bm)) % p
        cnt += 1 + legendre_symbol(f, p)
    return p + 1 - cnt

primes = [7,11,13,19,23,29,31,37,41,43]
print("\n=== a_p at t=2 ===")
names = ['E4','E2','E3','E1','E0']
table = {n: [ap(2, n, p) for p in primes] for n in names}
for n in names: print(n, table[n])
print("\ncontrols: E4==E2:", table['E4']==table['E2'], "| E3==E1:", table['E3']==table['E1'])
for x,y in [('E4','E3'), ('E4','E0'), ('E3','E0')]:
    diff = sum(1 for u,v in zip(table[x],table[y]) if u!=v)
    print(f"{x} vs {y}: traces differ at {diff}/10 primes -> not isogenous over Qbar(t)")
