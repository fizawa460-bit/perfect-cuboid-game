import sys,cypari2,itertools,time
pari=cypari2.Pari(); pari.allocatemem(12*10**9)
fn=sys.argv[1]; l=int(sys.argv[2]); K=int(sys.argv[3]); target=int(sys.argv[4])
E=[int(v) for v in sys.argv[5].split(',')]
S=pari(2)**E[0]*pari(3)**E[1]*pari(5)**E[2]*pari(7)**E[3]
P=pari(open(fn).read()); d=int(pari.poldegree(P))
M=pari(l)**K
r=pari.lift(pari.sqrt(pari.Mod(-1,l))); 
rK=pari.lift(pari.polhensellift(pari('x^2+1'),[pari('x')-r,pari('x')+r],l,K)[0]); rK=(-rK.polcoef(0))%M
assert (rK*rK+1)%M==0
def red(c): 
    re=pari.real(c); im=pari.imag(c)
    return (re + im*rK)%M if True else None
co=[pari.Mod(pari.numerator(pari.real(P.polcoef(k)))*pari.lift(pari.Mod(pari.denominator(pari.real(P.polcoef(k))),M)**-1)
      + rK*pari.numerator(pari.imag(P.polcoef(k)))*pari.lift(pari.Mod(pari.denominator(pari.imag(P.polcoef(k))),M)**-1), M) for k in range(d+1)]
PK=pari.lift(sum(co[k]*pari('x')**k for k in range(d+1)))
F=pari.factormod(PK,l)[0]; fl=[pari.lift(f) for f in F]; degs=[int(pari.poldegree(f)) for f in fl]
print('mod',l,'degs',degs,flush=True)
t=time.time(); L=pari.polhensellift(PK,fl,l,K); print('lifted',round(time.time()-t),flush=True)
L=[pari.lift(pari.Mod(1,M)*g) for g in L]
def recog(g):
    # find a,b small with a + b*rK = S*g mod M
    t=(S*g)%M
    B=pari.matrix(2,2,[M,-rK,0,1])  # columns (M,0),(-rK,1)
    R=B*pari.qflll(B)
    # babai: solve for coefficients of target (t,0)
    v=pari.matsolve(R,pari.matrix(2,1,[t,0]))
    w=R*pari.matrix(2,1,[pari.round(v[0,0]),pari.round(v[1,0])])
    a=t-w[0,0]; b=-w[1,0]
    return (a+b*pari('I'))/S
for k in range(1,len(L)+1):
    for sub in itertools.combinations(range(len(L)),k):
        if sum(degs[j] for j in sub)!=target: continue
        G=pari(1)
        for j in sub: G=pari.lift(pari.Mod(1,M)*G*L[j])
        Gc=sum(recog(G.polcoef(m))*pari('x')**m for m in range(target+1))
        rem=pari.lift(P%Gc) if False else P%Gc
        ok=(rem==0)
        print('subset',sub,'divides',ok,flush=True)
        if ok:
            open(fn.replace('.gp',f'_g{target}.gp'),'w').write(str(Gc))
            Q=P/Gc; open(fn.replace('.gp',f'_g{d-target}.gp'),'w').write(str(pari.simplify(Q))); sys.exit()
