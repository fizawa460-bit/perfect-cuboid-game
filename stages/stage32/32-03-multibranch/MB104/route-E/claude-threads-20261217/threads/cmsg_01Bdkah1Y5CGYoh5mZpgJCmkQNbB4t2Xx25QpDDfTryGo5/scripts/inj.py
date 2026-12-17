# test injectivity of (m,[x]) -> class of u = -x w/(m l) in F_{p^2}/mu4 (w cancels)
from math import isqrt
def gauss(n):
    out=[]
    for a in range(-isqrt(n),isqrt(n)+1):
        b2=n-a*a;b=isqrt(b2)
        if b*b==b2:
            out.append((a,b))
            if b: out.append((a,-b))
    return out
def isprime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def mul(x,y,p): return ((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
coll=[];tot=0
for p in range(7,1200,4):
    if not isprime(p): continue
    for l in range(3,p,4):
        if not isprime(l): continue
        seen={}
        for m in range(1,(p-1)//l+1):
            n=m*(p-m*l)
            inv=pow(m,-1,p)
            for x in gauss(n):
                y=(x[0]*inv%p,x[1]*inv%p)
                key=min([y,mul(y,(0,1),p),mul(y,(p-1,0),p),mul(y,(0,p-1),p)])
                seen.setdefault(key,set()).add((m,(x[0],x[1])))
        for key,s in seen.items():
            ms={mm for mm,_ in s}
            # classes: distinct m or distinct x up to units
            reps=set()
            for mm,x in s:
                a,b=x; orb=min([(a,b),(-b,a),(-a,-b),(b,-a)]); reps.add((mm,orb))
            tot+=1
            if len(reps)>1: coll.append((p,l,sorted(reps)))
print("classes checked",tot,"collisions",len(coll)); print(coll[:10])
