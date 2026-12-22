import sympy as sp
x,a,b,c,k,s0,s1,s2,h,y,z1,z2,z3,t=sp.symbols('x a b c k s0 s1 s2 h y z1 z2 z3 t')
Q=x**2*(x-1); P=k*(x-a)**4*(x-b)**2*(x-c); C3=x**3+s2*x**2+s1*x+s0
D=sp.expand(P-Q-k*C3**2*(x-h))
coeffs=[sp.expand(D).coeff(x,i) for i in range(6,-1,-1)]
assert sp.expand(D).coeff(x,7)==0
lam=-1
F=sp.expand(P-lam*Q)
eqs=coeffs+[sp.expand(F.subs(x,y)), sp.expand(sp.diff(F,x).subs(x,y))]
eqs.append(sp.expand(z1*k*a*b*c*(a-1)*(b-1)*(c-1)*(a-b)*(a-c)*(b-c)-1))
disc=sp.discriminant(C3,x)
eqs.append(sp.expand(z2*disc*sp.expand(C3.subs(x,h))-1))
eqs.append(sp.expand(z3*y**2*(y-1)-1))
# invariant under neg: a'=(a-c)/(b-c), b'=b(a-c)/(a(b-c)), c'=(a-c)(b-1)/((b-c)(a-1))
ap=(a-c)/(b-c); bp=b*(a-c)/(a*(b-c)); cp=(a-c)*(b-1)/((b-c)*(a-1))
# check involution symbolically
def tr(A,B,C):
    return ((A-C)/(B-C), B*(A-C)/(A*(B-C)), (A-C)*(B-1)/((B-C)*(A-1)))
a2,b2,c2=tr(ap,bp,cp)
print('involution check', [sp.simplify(a2-a),sp.simplify(b2-b),sp.simplify(c2-c)])
I=(a+ap)+2*(b+bp)+3*(c+cp)
num,den=sp.fraction(sp.together(I))
print('I num deg',sp.Poly(num,a,b,c).total_degree(),'den',sp.factor(den))
eq_t=sp.expand(t*den-num)
def write(fn,vars_,char,eqs_):
    with open(fn,'w') as f:
        f.write(','.join(str(v) for v in vars_)+'\n'+str(char)+'\n')
        f.write(',\n'.join(str(e).replace('**','^') for e in eqs_)+'\n')
vars12=[a,b,c,k,s0,s1,s2,h,y,z1,z2,z3]
write('/tmp/q28/sys_m1_q.ms',vars12,0,eqs)
write('/tmp/q28/sys_m1_65521.ms',vars12,65521,eqs)
write('/tmp/q28/sys_m1_7.ms',vars12,7,eqs)
# lambda=2 char7 for gate: rebuild F eqs
F2=sp.expand(P-2*Q)
eqs2=coeffs+[sp.expand(F2.subs(x,y)),sp.expand(sp.diff(F2,x).subs(x,y))]+eqs[9:]
write('/tmp/q28/sys_2_7.ms',vars12,7,eqs2)
write('/tmp/q28/sys_m1_t.ms',vars12+[t],0,eqs+[eq_t])
print('eqs',len(eqs),'terms',[len(e.args) if e.is_Add else 1 for e in eqs+[eq_t]])
