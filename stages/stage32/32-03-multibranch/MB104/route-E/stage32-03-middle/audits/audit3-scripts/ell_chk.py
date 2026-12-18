# independent check of the elliptic-curve facts used in §71
from math import isqrt
def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
def ap(A,B,l):
    sq=[0]*l
    for y in range(l): sq[y*y%l]+=1
    return l+1-(1+sum(sq[(x**3+A*x+B)%l] for x in range(l)))
j=128; A=3*j*(1728-j); B=2*j*(1728-j)**2
D=-16*(4*A**3+27*B**2)
def fac(n):
    n=abs(n); f={}; q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
print('A,B',A,B,'disc factors',fac(D))
c4=-48*A; print('j check', (c4**3)/D if D else None)
for l in [7,11,13,17,19,23,29,31,37,41,43]:
    print('a_%d(j=128 model) ='%l, ap(A,B,l))
# CM side: y^2=x^3+x ; a_l vs primary a+bi
for l in [x for x in range(5,200) if isprime(x) and x%4==1]:
    a_l=ap(1,0,l)
    for a in range(1,isqrt(l)+1,1):
        b=isqrt(l-a*a)
        if a*a+b*b==l and a%2==1: break
    ok = abs(a_l)==2*a
    if not ok: print('MISMATCH',l,a_l,a,b)
print('CM: |a_l| = 2*(odd part) checked for l<200, l=1 mod 4')
# formula check: fixed lines from a_l vs formula from b
def lines(a,l,p):
    d=(a*a-4*l)%p
    if d==0: return 'deg'
    return 2 if pow(d,(p-1)//2,p)==1 else 0
bad=0
for p in [5,7,11,13,17,19,23,29,31,37]:
    for l in [x for x in range(5,400) if isprime(x) and x%4==1 and x!=p]:
        a_l=ap(1,0,l)
        for a in range(1,isqrt(l)+1):
            b=isqrt(l-a*a)
            if a*a+b*b==l and a%2==1: break
        pred = 'deg' if b%p==0 else (2 if p%4==1 else 0)
        if lines(a_l,l,p)!=pred: bad+=1; print('bad',p,l)
print('CM count formula vs a_l: mismatches',bad)
