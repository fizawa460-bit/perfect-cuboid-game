import numpy as np, sys, pickle, math
from fractions import Fraction
sys.path.insert(0,'/tmp/g2'); sys.path.insert(0,'/tmp/g2/hp')
import refine as RF, wlstar
from satker import int_kernel
NCALL=0
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
# Gauss-Kronrod 7-15
xgk=np.array([0.991455371120813,0.949107912342759,0.864864423359769,0.741531185599394,0.586087235467691,0.405845151377397,0.207784955007898,0.0])
wgk=np.array([0.022935322010529,0.063092092629979,0.104790010322250,0.140653259715525,0.169004726639267,0.190350578064785,0.204432940075298,0.209482141084728])
wg=np.array([0.129484966168870,0.279705391489277,0.381830050505119,0.417959183673469])
X=np.concatenate([-xgk[:-1],xgk[::-1]]); WK=np.concatenate([wgk[:-1],wgk[::-1]])
gi=[1,3,5,7,9,11,13]; WG=np.zeros(15); WG[[1,3,5]]=wg[:3]; WG[7]=wg[3]; WG[[9,11,13]]=wg[2::-1]
def gk(f,a,b):
    h=(b-a)/2; t=(a+b)/2+h*X; v=f(t)
    return h*(WK[:,None]*v).sum(0), h*(WG[:,None]*v).sum(0)
def adapt(f,a,b,tol,depth=0):
    global NCALL; NCALL+=1
    K,G=gk(f,a,b)
    if np.max(np.abs(K-G))<max(tol,1e-13*np.max(np.abs(K))) or depth>45: return K
    m=(a+b)/2; return adapt(f,a,m,tol/2,depth+1)+adapt(f,m,b,tol/2,depth+1)
def sp(a,m,oth,d,tol=1e-14):
    c=m-a; g=c/(a-oth); s0=np.sqrt(np.prod(a-oth))
    def f(u):
        u=np.asarray(u)
        den=s0*np.prod(np.sqrt(1+g[None,:]*u[:,None]**2),axis=1)
        return np.stack([2*np.sqrt(c)*(a+c*u**2-d)/den, 2*np.sqrt(c)/den],axis=1)
    I=adapt(f,0.0,1.0,tol)
    yend=np.sqrt(c)*s0*np.prod(np.sqrt(1+g))
    return yend,I[0],I[1]
def leg(b,i):
    S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10/'
    dd=pickle.load(open(S+b,'rb')); x,an,au=dd['covers'][i]
    crit=[];ys=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ys.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ys,10)
    mobL=lambda z: complex((z-R1)/(z-R2))
    W=np.array([mobL(RF.polish_root(a_,b_,y,z)) for y in [2,3,4,5] for z in an[y][0]])
    kd=[k for k in range(len(ys)) if ys[k]==(0 if an[0][1] else 1)][0]
    return W,mobL(cr_[kd]),rs_
def judge(W,d,m0):
    R=[sp(W[j],m0,np.delete(W,j),d) for j in range(6)]
    sg=[1 if abs(R[j][0]-R[0][0])<abs(R[j][0]+R[0][0]) else -1 for j in range(6)]
    J=[(sg[j]*R[j][1],sg[j]*R[j][2]) for j in range(6)]
    per=[(2*(J[j][0]-J[k][0]),2*(J[j][1]-J[k][1])) for j in range(5) for k in range(j+1,6)]
    p1=np.array([p[0] for p in per]); p2=np.array([p[1] for p in per])
    b1=max(p1,key=abs); b2=max(p1,key=lambda v:abs((v/b1).imag)*abs(v))
    A=np.array([[b1.real,b2.real],[b1.imag,b2.imag]])
    co=[np.linalg.solve(A,[v.real,v.imag]) for v in p1]
    fr=[(Fraction(u).limit_denominator(64),Fraction(w).limit_denominator(64)) for u,w in co]
    err=max(max(abs(float(F)-u),abs(float(G)-w)) for (u,w),(F,G) in zip(co,fr))
    den=1
    for F,G in fr: den=den*F.denominator//math.gcd(den,F.denominator); den=den*G.denominator//math.gcd(den,G.denominator)
    M=[[int(F*den) for F,G in fr],[int(G*den) for F,G in fr]]
    K=int_kernel(M)
    z=[sum(k*p for k,p in zip(kv,p2)) for kv in K]; z=[v for v in z if abs(v)>1e-8*max(abs(p2))]
    z1=max(z,key=abs); z2=max(z,key=lambda v:abs((v/z1).imag)*abs(v))
    t=z2/z1
    if t.imag<0: t=-t
    for _ in range(200):
        t=t-round(t.real)
        if abs(t)<1-1e-14: t=-1/t
        else: break
    s=max(abs(float(Fraction(t.real).limit_denominator(1000))-t.real),abs(float(Fraction(t.imag).limit_denominator(1000))-t.imag))
    return err,t,s,max(abs(R[j][0])-abs(R[0][0]) for j in range(6))
for b,i in [('c6_015543.pkl',56),('c6_015444.pkl',1311),('c6_015453.pkl',117),('c6_015444.pkl',62),('c6_015543.pkl',0)]:
    W,d,rs=leg(b,i); 
    mins=min(abs(W[j]-W[k]) for j in range(6) for k in range(j+1,6))
    for m0 in [wlstar.base(W)[1], np.mean(W)+2j*max(abs(W-np.mean(W))), np.mean(W)-2*max(abs(W-np.mean(W)))]:
        err,t,s,_=judge(W,d,m0)
        print(b,i,'refine',flush=True) if False else None
        print(b,i,'refine',rs,'minsep %.1e'%mins,'om1 err %.1e'%err,'tau',t,'dist from Q(i)_{<=1000} %.1e'%s,'calls',NCALL,flush=True)
