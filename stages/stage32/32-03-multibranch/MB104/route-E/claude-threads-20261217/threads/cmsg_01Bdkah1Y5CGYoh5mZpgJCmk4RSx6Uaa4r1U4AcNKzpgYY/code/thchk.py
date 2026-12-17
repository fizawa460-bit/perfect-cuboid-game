import cmath
def th(t,N=60):  # sum_n e^{2 pi i n^2 t}
    return sum(cmath.exp(2j*cmath.pi*n*n*t) for n in range(-N,N+1))
def A(t): return th(4*t)
def Bt(t): return th(t)-th(4*t)
def mono(t,a,k): return A(t)**a*Bt(t)**(2*k-a)
tau=0.1234+0.9j*0.05+0.3j
for (a,b,c,d) in [(1,0,16,1),(5,1,16,1+0) ,(1,1,0,1),(9,2,16*4,29),(-3,1,16*-1,-5+0)]:
    pass
import itertools
mats=[]
for c in [16,32,-16,48]:
    for d in range(-15,16):
        if d==0: continue
        from math import gcd
        if gcd(c,d)!=1: continue
        # find a,b with ad-bc=1
        for a in range(-60,61):
            if (a*d-1)%c==0:
                b=(a*d-1)//c; mats.append((a,b,c,d)); break
        if len(mats)>12: break
for (a,b,c,d) in mats[:14]:
    g=(a*tau+b)/(c*tau+d); j=c*tau+d
    out=[]
    for k in (1,2,3):
        for aa in (0,k,2*k):
            r=mono(g,aa,k)/(j**k*mono(tau,aa,k)); out.append(round(r.real,6)+round(r.imag,6)*1j)
    print((a,b,c,d),"d mod4=",d%4, sorted(set(out),key=abs))
