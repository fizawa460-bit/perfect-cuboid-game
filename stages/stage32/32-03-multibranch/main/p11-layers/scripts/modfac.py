"""Irreducibility of G over Q(i) by factoring mod degree-1 primes of Z[i] (l = 1 mod 4, i -> sqrt(-1) mod l).
Each squarefree reduction gives the set of possible degrees of a factor over Q(i); intersect until only {0,1100}."""
import json, sys, time
from flint import nmod_poly, nmod
g=json.load(open('G_b4.json')); RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
n=len(RE)-1; FULL=(1<<(n+1))-1
def isprime(p): return p>1 and all(p%q for q in range(2,int(p**0.5)+1))
def sqrtm1(l):
    for a in range(2,l):
        r=pow(a,(l-1)//4,l)
        if r*r%l==l-1: return r
poss=FULL; used=0; log=[]
l=13; t0=time.time()
while used<200:
    l+=4
    if not isprime(l): continue
    for s in {sqrtm1(l), l-sqrtm1(l)}:
        co=[(a+b*s)%l for a,b in zip(RE,IM)]
        if co[-1]==0: continue
        f=nmod_poly(co,l)
        if f.gcd(f.derivative()).degree()>0: continue
        c,fac=f.factor()
        degs=sorted(d.degree() for d,e in fac)
        S=1
        for d in degs: S|=S<<d
        poss&=S; used+=1
        left=[k for k in range(1,n) if poss>>k&1]
        log.append((l,s,degs[:8],len(degs)))
        print('l=%d s=%d  #factors %d  smallest degrees %s  remaining possible degrees %d'%(l,s,len(degs),degs[:6],len(left)),flush=True)
        if not left:
            print('IRREDUCIBLE over Q(i): proven with %d reductions, %.0f s'%(used,time.time()-t0))
            json.dump({'reductions':log},open('modfac_cert.json','w')); sys.exit(0)
print('not decided; remaining',left[:20])
