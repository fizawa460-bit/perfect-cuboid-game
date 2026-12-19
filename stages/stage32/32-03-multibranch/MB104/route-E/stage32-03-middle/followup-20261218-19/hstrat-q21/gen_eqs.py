import sympy as sp
x,t,a1,a0,b1,b0=sp.symbols('x t a1 a0 b1 b0')
N=x**2+a1*x+a0; D=x**2+b1*x+b0
W=x**4+(3*b1-a1)*x**3+(a1*b1-3*a0+5*b0)*x**2+(3*a1*b0-a0*b1)*x+a0*b0
H=sp.Poly(sp.expand(sp.resultant(W, x*N**2-t*D**2, x)), t)
S=a0**2 - a0*a1*b1 - 2*a0*b0 + a0*b1**2 + a1**2*b0 - a1*b0*b1 + b0**2
def quot(num, den):
    q=sp.cancel(num/den)
    assert sp.denom(q)==1, q
    return sp.expand(q)
E1=quot(H.nth(1), 4*b0*S**2)
E2=quot(H.nth(2), -b0*S**2)
E3=quot(H.nth(3), 4*b0*S**2)
E0=sp.expand(b0*(4*b0-b1**2)**2 + a0**3*(4*a0-a1**2)**2)
assert sp.expand(H.nth(4)+H.nth(0)-16*b0*S**2*E0)==0
eqs=[E1,E2,E3,E0]
for e in eqs:
    p=sp.Poly(e,a1,a0,b1,b0); print('deg',p.total_degree(),'terms',len(p.terms()))
with open('/tmp/q21/eqs.txt','w') as f:
    for e in eqs: f.write(str(e).replace('**','^')+'\n')
for prime in [10007,32003,65521]:
    with open(f'/tmp/q21/sys_{prime}.ms','w') as f:
        f.write('a1,a0,b1,b0\n%d\n'%prime)
        f.write(',\n'.join(str(e).replace('**','^') for e in eqs)+'\n')
print('ok')
