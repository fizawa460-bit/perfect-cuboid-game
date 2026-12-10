import cypari2,time; pari=cypari2.Pari(); pari.allocatemem(12*10**9)
R=pari(open('e50/orb48/red48.gp').read())
t=time.time(); nf=pari.nfinit([R,[2,3,5,7]]); print('nfinit',time.time()-t,flush=True)
print('field disc factor', pari.factor(pari.abs(nf.disc()) if False else pari.abs(pari.member_disc(nf)) ,10**7) if False else '',flush=True)
print('disc', pari.factor(pari('abs')(nf[2]) if False else pari('(nf)->abs(nf.disc)')(nf), 10**7),flush=True)
t=time.time(); A=pari.nfgaloisconj(nf); print('automorphisms',len(A),time.time()-t,flush=True)
for a in A: print('  ',str(a)[:200])
for p in [2,3,5,7]:
    print(p,[(int(q[2]),int(q[3])) for q in pari.idealprimedec(nf,p)],flush=True)
