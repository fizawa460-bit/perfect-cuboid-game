# reduction test: Q=(x0,y0) on y^2=x(x-1)(x+i), x0 in {-1, i}; reduce mod primes q=1 mod 4, compute order of Q~ (both choices of i, sqrt)
from sympy import isprime, sqrt_mod
def add(P,R,a2,a4,q):
    if P is None: return R
    if R is None: return P
    (x1,y1),(x2,y2)=P,R
    if x1==x2 and (y1+y2)%q==0: return None
    if P==R: l=(3*x1*x1+2*a2*x1+a4)*pow(2*y1,-1,q)%q
    else: l=(y2-y1)*pow(x2-x1,-1,q)%q
    x3=(l*l-a2-x1-x2)%q; y3=(-(y1+l*(x3-x1)))%q
    return (x3,y3)
def order(P,a2,a4,q):
    R=P;n=1
    while R is not None:
        R=add(R,P,a2,a4,q); n+=1
        if n>4*q: return None
    return n
for x0name in ['-1','i']:
  res=[]
  for q in range(5,400):
    if not isprime(q) or q%4!=1: continue
    I=sqrt_mod(q-1,q)
    for ii in [I,q-I]:
        a2=(ii-1)%q; a4=(-ii)%q
        x0=(q-1) if x0name=='-1' else ii
        f=(x0**3+a2*x0*x0+a4*x0)%q
        r=sqrt_mod(f,q)
        if r is None or r==0: continue
        res.append((q,ii,order((x0,r),a2,a4,q)))
  print(x0name,res[:14])
