import sys,cypari2,time
from collections import Counter
pari=cypari2.Pari(); pari.allocatemem(12*10**9)
fn=sys.argv[1]; p=int(sys.argv[2]); prec=int(sys.argv[3])
P=pari(open(fn).read()); Pc=pari(str(P).replace('I','(-I)'))
N=pari.simplify(P*Pc/pari.gcd(P,Pc)); N=N*pari.denominator(pari.content(N)); N=N/pari.content(N)
d=int(pari.poldegree(N))
for c in range(0,50):
    if pari.valuation(pari.subst(N,'x',c),p)==0: break
Nt=pari.substpol(pari.subst(N,'x',pari(f'{c}+1/y')),'y','y')*pari('y')**d
Nt=pari.simplify(Nt); Nt=pari.subst(Nt,'y','x')
Nt=Nt*pari.denominator(pari.content(Nt)); Nt=Nt/pari.content(Nt)
print('c',c,'deg',pari.poldegree(Nt),'v lc',pari.valuation(Nt.polcoef(d),p),flush=True)
M=pari(p)**(prec+50)
Nr=sum((Nt.polcoef(k)%M)*pari('x')**k for k in range(d+1))
t=time.time(); fp=pari.factorpadic(Nr,p,prec)[0]
degs=[int(pari.poldegree(h)) for h in fp]; print('factorpadic',round(time.time()-t),'s, degree sum',sum(degs),flush=True)
C=Counter()
for h in fp:
    dh=int(pari.poldegree(h)); H=sum(pari.truncate(h.polcoef(k))*pari('x')**k for k in range(dh+1))
    nf=pari.nfinit([H,[p]])
    if int(pari.length(nf))==2: nf=nf[0]
    C[(dh,tuple((int(pr[2]),int(pr[3])) for pr in pari.idealprimedec(nf,p)))]+=1
print(fn,'pieces (deg,((e,f),..)):count',dict(C),flush=True)
