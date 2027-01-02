import numpy as np, cmath, math
def wp_tau(z,tau,N=40):
    q=cmath.exp(2j*math.pi*tau); u=cmath.exp(2j*math.pi*z); s=1/12+u/(1-u)**2
    for n in range(1,N):
        qn=q**n; s+=qn*u/(1-qn*u)**2+qn/u/(1-qn/u)**2-2*qn/(1-qn)**2
    return (2j*math.pi)**2*s
def reduce_basis(w1,w2):
    for _ in range(100):
        if abs(w2)<abs(w1): w1,w2=w2,w1
        t=w2/w1; m=round(t.real); w2=w2-m*w1
        if abs(w2)>=abs(w1): break
    if (w2/w1).imag<0: w2=-w2
    return w1,w2
def make_wp(w1,w2):
    w1,w2=reduce_basis(w1,w2); tau=w2/w1
    def f(z):
        zz=z/w1; k=round(zz.imag/tau.imag); zz-=k*tau; zz-=round(zz.real)
        return wp_tau(zz,tau)/w1**2
    return f,(w1,w2)
wpE,_=make_wp(1,1j); e=wpE(0.5).real
def x(z): P=wpE(z); return (P+1j*e)/(P-1j*e)
z0=0.75+0.25j
print('x(z0) huge?', abs(x(z0)))
lattices={'ideal(2+i)':(5,3+1j),'ideal(2-i)':(5,2+1j),'k0':(5,1j),'k1':(5,1+1j),'k4':(5,4+1j),'Z+5iZ':(1,5j)}
def jquartic(c):
    e_,d,c_,b,a=c
    I=12*a*e_-3*b*d+c_**2; J=72*a*c_*e_+9*b*c_*d-27*a*d**2-27*e_*b**2-2*c_**3
    return 6912*I**3/(4*I**3-J**2)
def jcubic(c):
    c0,c1,c2,c3=c; a,b,cc=c2/c3,c1/c3,c0/c3
    p=b-a*a/3; qq=2*a**3/27-a*b/3+cc
    return 1728*4*p**3/(4*p**3+27*qq**2)
allj=[]
P=np.polynomial.polynomial
for name,(a,b) in lattices.items():
    wp,(u1,u2)=make_wp(a,b)
    # g2,g3 of the lattice via e_k
    ek=[wp(u1/2),wp(u2/2),wp((u1+u2)/2)]
    g2=-4*(ek[0]*ek[1]+ek[1]*ek[2]+ek[2]*ek[0]); g3=4*ek[0]*ek[1]*ek[2]
    jEp=1728*g2**3/(g2**3-27*g3**2)
    # w1 candidates: X = wp_{L'}(z), z = +-z0 + m + n i  mod L'
    vals=[]
    for sg in (1,-1):
        for m in range(5):
            for n in range(5):
                v=wp(sg*z0+m+1j*n)
                if not any(abs(v-w)<1e-7*max(1,abs(w)) for w in vals): vals.append(v)
    out=[]
    for w1 in vals:
        # G(t) = 4(t+w1)^3 - g2 (t+w1) - g3 ; E'': (sY)^2 = t G(t)
        G=P.polysub(P.polysub(4*P.polypow(np.array([w1,1]),3),g2*np.array([w1,1])),np.array([g3]))
        jEpp=jquartic(np.concatenate([[0],G]))
        jcheck=jcubic(G)
        out.append(jEpp); allj.append((name,w1,jEpp))
    print(name,'j(E\')=',np.round(jEp,4),'#w1',len(vals),' j(E″)=',[np.round(j,6) for j in out])
np.save('/tmp/audit/aut30_all.npy',np.array([t[2] for t in allj]))
