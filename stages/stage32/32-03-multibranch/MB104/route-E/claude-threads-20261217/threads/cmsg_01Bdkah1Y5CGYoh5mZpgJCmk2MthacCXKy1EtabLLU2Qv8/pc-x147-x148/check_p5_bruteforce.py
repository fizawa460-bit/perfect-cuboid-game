import sys
def sqrtm1(l):
    for a in range(2,l):
        r=pow(a,(l-1)//4,l)
        if r*r%l==l-1: return r
def pmul(a,b,l):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%l
    return c
def pmod(a,b,l):
    a=a[:]; inv=pow(b[-1],l-2,l)
    while len(a)>=len(b):
        if a[-1]:
            c=a[-1]*inv%l; s=len(a)-len(b)
            for j,y in enumerate(b): a[s+j]=(a[s+j]-c*y)%l
        a.pop()
    while a and a[-1]==0: a.pop()
    return a
def gcd(a,b,l):
    while b: a,b=b,pmod(a,b,l)
    return a
def deriv(a,l): return [(i*a[i])%l for i in range(1,len(a))]
def ndouble(F,l):
    g=gcd(F,deriv(F,l),l)
    return len(g)-1
for l in [13,17,29,37,41]:
    I=sqrtm1(l); vals=[1,l-1,I,l-I]; cnt=0
    for n0 in range(l):
      for n1 in range(l):
        N=[n0,n1,1]; xN2=[0]+pmul(N,N,l)
        for d0 in range(1,l):
          for d1 in range(l):
            D=[d0,d1,1]
            if len(gcd([0]+N,D,l))>1: continue
            D2=pmul(D,D,l)
            ok=True
            for v in vals:
                F=[(xN2[k]-(v*D2[k] if k<len(D2) else 0))%l for k in range(6)]
                if ndouble(F,l)!=1: ok=False;break
            if ok: cnt+=1
    print(l,cnt)
