import cypari2,sys,itertools
pari=cypari2.Pari()
p=int(sys.argv[1]); k=int(sys.argv[2]); q=p**k; m=(p-1)//2
g=pari(f"ffgen({q},'u)") if k>1 else pari(f'Mod(1,{p})')
if k>1:
    w=pari.ffprimroot(g); els=[0*g]+[w**j for j in range(q-1)]
else:
    els=[pari(f'Mod({j},{p})') for j in range(p)]
x=pari('x'); good=[]; cnt=0
for a in itertools.product(range(q),repeat=m):
    N=x**m+sum(els[a[j]]*x**j for j in range(m))
    if N.polcoef(0)==0: continue
    dN=pari.deriv(N,'x')
    for b in itertools.product(range(q),repeat=m):
        D=x**m+sum(els[b[j]]*x**j for j in range(m))
        if D.polcoef(0)==0: continue
        W=N*D+2*x*(dN*D-N*pari.deriv(D,'x'))
        if (x**4*N**8-D**8)%W==0:
            cnt+=1
            if pari.poldegree(pari.gcd(N,D))==0 and pari.poldegree(pari.gcd(W,N*D))==0 and pari.poldegree(pari.gcd(W,pari.deriv(W,'x')))==0:
                F=x**4*N**8-D**8; R=F/W**2
                sqf = pari.poldegree(pari.gcd(R,pari.deriv(R,'x')))==0 and pari.poldegree(pari.gcd(R,W))==0
                good.append((str(N),str(D),'R sqfree',sqf, int(pari.poldegree(R))))
print('p',p,'q',q,'divisible',cnt,'good',len(good)); [print(t) for t in good[:10]]
