import numpy as np, math, cmath
def jtau(t):
    for _ in range(200):
        t=t-round(t.real)
        if abs(t)<1: t=-1/t
        else: break
    q=cmath.exp(2j*math.pi*t)
    if abs(q)<1e-5: return 1/q+744+196884*q+21493760*q*q
    E4=1+240*sum(sum(d**3 for d in range(1,k+1) if k%d==0)*q**k for k in range(1,60))
    E6=1-504*sum(sum(d**5 for d in range(1,k+1) if k%d==0)*q**k for k in range(1,60))
    return 1728*E4**3/(E4**3-E6**2)
js=np.load('/tmp/audit/aut30_all.npy')
targets=list(js)
best=[]
hcount={}
for f in range(1,400):
    D=-4*f*f; forms=[]
    a=1
    while 3*a*a<=-D:
        for b in range(-a+1,a+1):
            if (b*b-D)%(4*a): continue
            c=(b*b-D)//(4*a)
            if c<a: continue
            if math.gcd(math.gcd(a,abs(b)),c)!=1: continue
            if b<0 and (a==c): continue
            forms.append((a,b,c))
        a+=1
    hcount[f]=len(forms)
    for a,b,c in forms:
        tt=(-b+cmath.sqrt(D))/(2*a)
        if tt.imag>7: continue
        jj=jtau(tt)
        for t in targets:
            best.append((abs(jj-t)/abs(t),f,(a,b,c),jj,t))
best.sort(key=lambda r:r[0])
print('h(-4f^2)<=8 for f in', [f for f in hcount if hcount[f]<=8])
for r in best[:5]: print(r)
