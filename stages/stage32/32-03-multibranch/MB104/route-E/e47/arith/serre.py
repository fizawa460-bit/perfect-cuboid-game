# E: y^2=x(x-1)(x+i) over L0=Q(i,sqrt(2(i-1))). Frobenius traces at primes q split completely in L0; Serre Prop.19 criterion for G_p ⊇ SL2(F_p)
from sympy import isprime, sqrt_mod, legendre_symbol
def count(q,ii):
    a2=(ii-1)%q; a4=(-ii)%q
    sq=[0]*q
    for y in range(q): sq[y*y%q]+=1
    return q+1+sum(sq[(x*x*x+a2*x*x+a4*x)%q] for x in range(q))-q  # #E(F_q) = 1 + sum_x (1+chi(f(x)))
fro=[]
for q in range(3,6000):
    if not isprime(q) or q%4!=1: continue
    I=sqrt_mod(q-1,q)
    for ii in (I,q-I):
        if legendre_symbol((2*(ii-1))%q,q)!=1: continue
        N=count(q,ii); fro.append((q,q+1-N))
print('frobenius used',len(fro))
bad=[]
for p in [x for x in range(5,400) if isprime(x)]:
    c1=c2=c3=False; ss=None
    for q,a in fro:
        if q==p: continue
        t=a%p; d=q%p; D=(t*t-4*d)%p
        if D!=0:
            if legendre_symbol(D,p)==1: c1=True
            else: c2=True
        if t!=0:
            u=t*t*pow(d,-1,p)%p
            if u not in (0,1,2,4) and (u*u-3*u+1)%p!=0: c3=True
        if c1 and c2 and c3: break
    if not(c1 and c2 and c3): bad.append(p)
print('p in [7,400) where criterion not verified (range 5..399):',bad)
