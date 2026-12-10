# refine p=5 legs to high precision, build prod(X-d0) over the type, recognize over Q(i), and read
# per 5-adic factor: e, v_5(d0), parity of v_P(d0)=e*v_5
import sys,pickle,mpmath as mp,numpy as np,cypari2
pari=cypari2.Pari(); pari.allocatemem(4*10**9)
typ=sys.argv[1]; DPS=int(sys.argv[2]); mp.mp.dps=DPS
exec(open('typed5.py').read().split('rng=np.random')[0].replace('import numpy as np, pickle, sys','import pickle').replace("typ=[int(c) for c in sys.argv[1]]; R=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0","typ=[int(c) for c in TYP]") if False else '')
T=[int(c) for c in typ]; bs=[mp.mpc(1),mp.mpc(0,1),mp.mpc(-1),mp.mpc(0,-1)]
def pmul(a,b):
    out=[mp.mpc(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def resid(X):
    n0,n1,d0,d1=X[:4]; N=[n0,n1,1]; D=[d0,d1,1]
    xN2=[0]+pmul(N,N); D2=pmul(D,D); res=[]; j=4
    for k,b in zip(T,bs):
        L=[xN2[i]-(b*D2[i] if i<5 else 0) for i in range(6)]
        if k==2:
            a,p,q=X[j:j+3]; j+=3; Q=[q,p,1]; Rr=pmul([a,1],pmul(Q,Q))
        elif k==1:
            al,be,ga,de=X[j:j+4]; j+=4; Rr=pmul([ga,be,al,1],pmul([de,1],[de,1]))
        else: continue
        res+= [L[i]-Rr[i] for i in range(5)]
    return res
U=pickle.load(open(f'legs5_{typ}.pkl','rb'))
D0=[]
for s in U:
    X=[mp.mpc(complex(z)) for z in s]
    for it in range(40):
        r=resid(X); h=mp.mpf(10)**(-DPS//2)
        J=mp.matrix(len(r),len(X))
        for v in range(len(X)):
            Y=list(X); Y[v]+=h; rv=resid(Y)
            for i in range(len(r)): J[i,v]=(rv[i]-r[i])/h
        dx=mp.lu_solve(J,mp.matrix(r))
        X=[X[i]-dx[i] for i in range(len(X))]
        if max(abs(z) for z in dx)<mp.mpf(10)**(-DPS+20): break
    D0.append(X[2])
print('legs',len(D0),'max resid',float(max(abs(z) for z in resid(X))))
# polynomial prod (X - d0)
pol=[mp.mpc(1)]
for d in D0: pol=pmul(pol,[-d,1])
# recognise: Gaussian rationals; use pari bestappr on re, im
pari.set_real_precision(DPS-10)
cs=[]
for c in pol:
    re=pari.bestappr(pari(mp.nstr(c.real,DPS-10)),pari(10)**(DPS//2-10)); im=pari.bestappr(pari(mp.nstr(c.imag,DPS-10)),pari(10)**(DPS//2-10))
    cs.append(re+pari('I')*im)
Pol=sum(c*pari('x')**i for i,c in enumerate(cs))
err=max(abs(complex(pari.subst(pari.real(pari(str(cs[i]).replace('I','*I')) if False else cs[i]),'x',0))-complex(mp.nstr(pol[i].real,15)) ) for i in range(len(cs))) if False else 0
print('poly over Q(i):', str(Pol)[:300])
den=pari.denominator(pari.content(pari.lift(pari.subst(Pol,'I',pari('Mod(y,y^2+1)'))))) if False else None
Qy=pari(str(Pol).replace('I','y'))
K=pari.nfinit('y^2+1'); fa=pari.nffactor(K,Qy)[0]
out=[]
for f in fa:
    f=pari.lift(f); d=int(pari.poldegree(f)); res=[]
    for sgn in [1,-1]:
        ip=sgn*pari.sqrt(pari('-1+O(5^200)')); ipm=int(pari.lift(pari.Mod(pari.truncate(ip),5)))
        g=pari.subst(f,'y',ip); 
        fp=pari.factorpadic(g,5,150)[0]; es=[]
        for h in fp:
            dh=int(pari.poldegree(h)); v0=pari.valuation(h.polcoef(0),5); vl=pari.valuation(h.polcoef(dh),5)
            slope=(v0-vl)/dh
            H=sum(pari.truncate(h.polcoef(k))*pari('x')**k for k in range(dh+1))
            H=H*pari.denominator(pari.content(H)); 
            nf=pari.nfinit([H,[5]])
            prs=[(int(q[2]),int(q[3])) for q in pari.idealprimedec(nf,5)]; cand=[q for q in prs if q[0]*q[1]==dh]
            e=cand[0][0] if len(set(cand))==1 else None
            es.append((dh,'e=%s'%e,'v5=%s'%slope,'vP=%s'%(slope*e if e else '?'), prs if e is None else ''))
        res.append(('i=%d mod 5'%ipm,es))
    print('factor deg',d,'(2+i)/(2-i) embeddings:',res,flush=True)
