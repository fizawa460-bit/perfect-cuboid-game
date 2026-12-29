"""Independent check that G is irreducible over Q(i), for every layer in ../data/T*/.
Uses the primes l (= 1 mod 4) and square roots of -1 listed in each modfac_cert.json; recomputes everything from G.
Needs python-flint. usage: python verify_irred.py [data dir]"""
import gzip, json, sys, glob, os
from flint import nmod_poly
root=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
for d in sorted(glob.glob(os.path.join(root,'T*'))):
    g=json.load(gzip.open(os.path.join(d,'G_b4.json.gz'))); RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
    n=len(RE)-1; poss=(1<<(n+1))-1
    cert=json.load(open(os.path.join(d,'modfac_cert.json')))['reductions']
    for l,s,_,_ in cert:
        assert (s*s+1)%l==0
        co=[(a+b*s)%l for a,b in zip(RE,IM)]; assert co[-1]!=0, 'leading coefficient vanishes'
        f=nmod_poly(co,l); assert f.gcd(f.derivative()).degree()==0, 'not squarefree'
        degs=sorted(x.degree() for x,e in f.factor()[1]); S=1
        for k in degs: S|=S<<k
        poss&=S
    left=[k for k in range(1,n) if poss>>k&1]
    print(os.path.basename(d),'degree',n,'primes',sorted({c[0] for c in cert}),'->','IRREDUCIBLE over Q(i)' if not left else 'NOT DECIDED %s'%left[:10])
