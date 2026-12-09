import sys,cypari2,time
pari=cypari2.Pari(); pari.allocatemem(6*10**9)
P=pari(open(sys.argv[1]).read()); d=int(pari.poldegree(P))
C=[]
for k in range(d+1):
    c=P.polcoef(k); re=pari.real(c); im=pari.imag(c)
    C.append((int(pari.numerator(re)),int(pari.denominator(re)),int(pari.numerator(im)),int(pari.denominator(im))))
print('parsed',flush=True)
possible=(1<<(d+1))-1; used=0
for l in range(13,100000):
    if l%4!=1 or not pari.isprime(l): continue
    r=int(pari.lift(pari.sqrt(pari.Mod(-1,l))))
    co=[(a*pow(b,-1,l)+r*c*pow(e,-1,l))%l for a,b,c,e in C]
    if co[-1]==0: continue
    Q=pari.Pol(co[::-1])*pari.Mod(1,l)
    if pari.issquarefree(Q)==0: continue
    F=pari.factormod(pari.lift(Q),l); degs=[]
    for j in range(len(F[0])): degs+= [int(pari.poldegree(F[0][j]))]*int(F[1][j])
    b=1
    for k in degs: b|=b<<k
    possible&=b; used+=1
    sub=[k for k in range(1,d) if possible>>k&1]
    print(l,'nfactors',len(degs),'possible proper degrees',len(sub),sub[:12],flush=True)
    if not sub or used>=30: break
