import sys,pickle,cypari2
pari=cypari2.Pari(); pari.allocatemem(6*10**9)
name=sys.argv[1]; DPS=int(sys.argv[2]); p=int(sys.argv[3]); widx=int(sys.argv[4]) if len(sys.argv)>4 else 0
res=pickle.load(open(f'h7_{name}_{DPS}.pkl','rb'))
pari.set_real_precision(DPS-30)
W=[[1,0,0,0,0,0],[1,2,3,5,7,11],[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]][widx]
import os
ths=[]
for c,err in res:
    cc=[pari(s.replace('j','*I')) for s in c]
    ths.append(sum(w*v for w,v in zip(W,cc)))
u=[]
for t in ths:
    if all(abs(t-s)>pari('1e-100') for s in u): u.append(t)
P=pari(1)
for t in u: P=P*(pari('x')-t)
co=[P.polcoef(k) for k in range(len(u)+1)]
rec=[]; ok=True; B=pari('10^%d'%((DPS-30)//3))
for c in co:
    re=pari.bestappr(pari.real(c),B); im=pari.bestappr(pari.imag(c),B)
    if abs(re+pari('I')*im-c)>pari('1e-%d'%(DPS-60)): ok=False
    rec.append(re+pari('I')*im)
hmax=max(len(str(r)) for r in rec)
print(name,'refined',len(res),'distinct',len(u),'recognized',ok,'max digits',hmax,flush=True)
if not ok: sys.exit()
Q=sum(r*pari('x')**k for k,r in enumerate(rec)); open(f'poly7_{name}_w{widx}.gp','w').write(str(Q))
K=pari.nfinit('y^2+1'); fa=pari.nffactor(K,pari(str(Q).replace('I','y')))[0]
for f in fa:
    f=pari.lift(f); d=int(pari.poldegree(f))
    A=pari.rnfequation(K,f)
    A=A*pari.denominator(pari.content(A))  # integral
    lc=A.polcoef(int(pari.poldegree(A)))
    fp=pari.factorpadic(A,p,300)[0]; es=[]
    for h in fp:
        dh=int(pari.poldegree(h)); H=sum(pari.truncate(h.polcoef(k))*pari('x')**k for k in range(dh+1))
        nf=pari.nfinit([H,[p]])
        if int(pari.length(nf))==2: nf=nf[0]
        es.append((dh,[(int(pr[2]),int(pr[3])) for pr in pari.idealprimedec(nf,p)]))
    print('  factor deg/Q(i)',d,'7-adic pieces (deg,[(e,f)])',es,flush=True)
