"""Independent check that G is irreducible over Q(i), for every layer in ../data/T*/.
Uses the primes l (= 1 mod 4) and square roots of -1 listed in each modfac_cert.json; recomputes the factorizations.
A layer holds either the full G (G_b4.json.gz) or, when G is too big for GitHub, G reduced mod each l (G_mod.json.gz,
with the sha256 of the full G_b4.json; with the full file at hand, pass it as --full T0235=path to check it too).
Needs python-flint. usage: python verify_irred.py [data dir] [--full T<type>=G_b4.json ...]"""
import gzip, json, sys, glob, os, hashlib
from flint import nmod_poly
full={}
for i,a in enumerate(sys.argv):
    if a=='--full' and i+1<len(sys.argv): k,v=sys.argv[i+1].split('=',1); full[k]=v
args=[a for i,a in enumerate(sys.argv[1:],1) if a!='--full' and sys.argv[i-1]!='--full']
root=args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
for d in sorted(glob.glob(os.path.join(root,'T*'))):
    name=os.path.basename(d)
    cert=json.load(open(os.path.join(d,'modfac_cert.json')))['reductions']
    if os.path.exists(os.path.join(d,'G_b4.json.gz')) or name in full:
        if name in full:
            raw=open(full[name],'rb').read(); m=json.load(gzip.open(os.path.join(d,'G_mod.json.gz')))
            assert hashlib.sha256(raw).hexdigest()==m['sha256_of_G_b4.json'], 'sha256 differs'
            g=json.loads(raw)
        else: g=json.load(gzip.open(os.path.join(d,'G_b4.json.gz')))
        RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
        red=lambda l:(RE,IM); src='full G'
    else:
        m=json.load(gzip.open(os.path.join(d,'G_mod.json.gz')))
        red=lambda l:(m['mod'][str(l)]['re'],m['mod'][str(l)]['im']); RE=m['mod'][str(cert[0][0])]['re']; src='G mod l (sha256 %s...)'%m['sha256_of_G_b4.json'][:12]
    n=len(RE)-1; poss=(1<<(n+1))-1
    for l,s,_,_ in cert:
        assert (s*s+1)%l==0
        R,I=red(l)
        co=[(a+b*s)%l for a,b in zip(R,I)]; assert co[-1]!=0, 'leading coefficient vanishes'
        f=nmod_poly(co,l); assert f.gcd(f.derivative()).degree()==0, 'not squarefree'
        degs=sorted(x.degree() for x,e in f.factor()[1]); S=1
        for k in degs: S|=S<<k
        poss&=S
    left=[k for k in range(1,n) if poss>>k&1]
    print(name,'degree',n,'from',src,'primes',sorted({c[0] for c in cert}),'->','IRREDUCIBLE over Q(i)' if not left else 'NOT DECIDED %s'%left[:10])
