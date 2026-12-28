"""12 CM legs of p=11, type (0,0,5,5): f = x N^2/D^2 from isogenies of E: y^2=x^3+x (lattice w*Z[i])."""
import mpmath as mp, pickle
from mpmath import mpf, mpc, pi, exp, nsum
mp.mp.dps=250
I=mpc(0,1)
def wp_tau(zp,tau,Nterms=None):
    q=exp(2*pi*I*tau); u=exp(2*pi*I*zp); s=mpf(1)/12+u/(1-u)**2
    qn=mpf(1)
    for n in range(1,4000):
        qn*=q
        if abs(qn)<mpf(10)**(-mp.mp.dps-20): break
        s+=qn*u/(1-qn*u)**2+qn/u/(1-qn/u)**2-2*qn/(1-qn)**2
    return (2*pi*I)**2*s
def reduce_basis(a,b):
    # Gauss reduction; return (a,b) with Im(b/a)>0, |tau|>=1,|Re tau|<=1/2
    while True:
        if abs(b)<abs(a): a,b=b,a
        t=b/a; k=mp.nint(t.real)
        if k==0 and abs(t)>=1: break
        b=b-k*a
        if abs(b)<abs(a): continue
        if k==0: break
    if (b/a).imag<0: b=-b
    return a,b
def wp(z,a,b):
    a,b=reduce_basis(a,b); tau=b/a; zp=z/a
    # reduce zp into |Im|<=Im tau/2
    y=zp.imag/tau.imag; zp=zp-mp.nint(y)*tau
    zp=zp-mp.nint(zp.real - (zp.imag/tau.imag)*tau.real)
    return wp_tau(zp,tau)/a**2
def omega():
    q=exp(-2*pi); E4=1+240*sum(sum(d**3 for d in range(1,n+1) if n%d==0)*q**n for n in range(1,200))
    g2=(4*pi**4/3)*E4
    return mp.root(mpc(-g2/4),4)
def legs():
    w=omega(); out=[]
    # check g2 of lattice w*Z[i]: e values of y^2=x^3+x are 0,+-i
    for k in range(12):
        if k<11: gens=[w*mpc(k,1),w*11]; red=lambda j: w*j; 
        else: gens=[w*1,w*mpc(0,11)]; red=lambda j: w*j*I
        a,b=gens; Q=[red(j) for j in range(1,6)]
        # 2-torsion T in (1/2)L~ with wp_L(T)=0
        cands=[a/2,b/2,(a+b)/2]
        vals=[wp(t,w,w*I) for t in cands]
        T=cands[min(range(3),key=lambda i:abs(vals[i]))]
        wT=wp(T,a,b)
        xt=lambda z: wp(z,a,b)-wT
        Nr=[xt(T+q) for q in Q]; Dr=[xt(q) for q in Q]
        out.append((Nr,Dr,vals,(a,b,T)))
    return out
def polyc(roots):  # ascending monic coeffs without leading 1
    c=[mpc(1)]
    for r in roots:
        c=[ (c[i-1] if i>0 else 0) - r*(c[i] if i<len(c) else 0) for i in range(len(c)+1)]
    return c[::-1][:-1] if False else c  # descending order list c[0]=1
if __name__=='__main__':
    res=[]
    for k,(Nr,Dr,vals,(a,b,T)) in enumerate(legs()):
        # verify f at random z
        z=mpc('0.137','0.211')*(a+b)/ (1)
        wz=wp(z,omega(),omega()*I)
        x=wp(z,a,b)-wp(T,a,b)
        f=x*mp.fprod([x-r for r in Nr])**2/mp.fprod([x-r for r in Dr])**2
        print(k,'check f-wp',mp.nstr(abs(f-wz),5),'|vals|',[mp.nstr(abs(v),3) for v in vals])
        res.append((Nr,Dr))
    pickle.dump(res,open('cm12_NDroots.pkl','wb'))
