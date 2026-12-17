from math import gcd
j=128; A=3*j*(1728-j); B=2*j*(1728-j)**2
D=-16*(4*A**3+27*B**2)
def fac(n):
    n=abs(n); f=[];d=2
    while d*d<=n:
        while n%d==0: f.append(d); n//=d
        d+=1
    if n>1: f.append(n)
    return f
print('disc factors',sorted(set(fac(D))))
def ap(l):
    sq=[0]*l
    for y in range(l): sq[y*y%l]+=1
    n=1+sum(sq[(x**3+A*x+B)%l] for x in range(l))
    return l+1-n
for l in [3,7,11,19,23,31,43,47,59,67,71,79,83]:
    if D%l==0: print(l,'bad'); continue
    print(l,ap(l))
