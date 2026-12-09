import sys,cypari2,time
pari=cypari2.Pari(); pari.allocatemem(8*10**9)
P=pari(open(sys.argv[1]).read()); Pc=pari(str(P).replace('I','(-I)'))
N=pari.simplify(P*Pc/pari.gcd(P,Pc)); N=N*pari.denominator(pari.content(N)); N=N/pari.content(N)
t=time.time(); F=pari.factor(N)[0]; print('Q-factor degrees',sorted(int(pari.poldegree(f)) for f in F),round(time.time()-t),'s',flush=True)

