# independent check of X137+X144 against recorded N(c) factorizations
from math import isqrt
def gauss(n):
    out=[]
    for a in range(-isqrt(n),isqrt(n)+1):
        b2=n-a*a
        b=isqrt(b2)
        if b*b==b2:
            out.append((a,b))
            if b: out.append((a,-b))
    return out
def vl(x,l):
    a,b=x;t=0
    if a==0 and b==0: return 99
    while a%l==0 and b%l==0: a//=l;b//=l;t+=1
    return t
def isprime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def pred(p,l):
    s=0
    for m in range(1,(p-1)//l+1):
        n=m*(p-m*l)
        if n<=0: continue
        xs=gauss(n)
        E=sum(1+vl(x,l) for x in xs)
        assert E%4==0
        s+=(-2 if m%2 else 4)*(E//4)
    if l==3: s+=2*(p+1)//4
    return s
data={7:{3:6,7:-4},11:{3:12,7:-2,11:-6},19:{3:12,7:8,11:-2,19:-10},23:{3:12,7:2,11:4,19:-2,23:-12},
31:{3:28,7:8,23:-2,31:-16},43:{3:34,7:2,19:8,11:-2,23:-4,43:-22},47:{3:32,11:10,19:4,23:4,7:-4,31:-2,43:-2,47:-24},
59:{3:54,7:4,11:4,23:6,19:-4,43:-2,59:-30},79:{3:62,7:20,19:8,31:8,11:-4,43:-2,47:-2,59:-4,71:-2,79:-40}}
bad=0
for p,d in data.items():
    for l in range(3,p+1):
        if not isprime(l): continue
        if l==p: P=-2*(p+1)//4
        elif l%4==1: P=0
        else: P=pred(p,l)
        O=d.get(l,0)
        if P!=O: bad+=1; print("MISMATCH",p,l,P,O)
    # extra primes in data not <=p?
    for l in d:
        if l>p: print("extra",p,l)
print("mismatches",bad)
# without X144 (e=1 always) for l=3:
def pred1(p,l):
    s=sum((-2 if m%2 else 4)*len(gauss(m*(p-m*l)))//4 for m in range(1,(p-1)//l+1))
    return s+(2*(p+1)//4 if l==3 else 0)
print({p:(pred1(p,3),data[p][3]) for p in data})
