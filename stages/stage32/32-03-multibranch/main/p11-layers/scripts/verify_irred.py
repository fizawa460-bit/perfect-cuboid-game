"""Independent check: G (data/G_b4.json.gz) is irreducible over Q(i).
Needs python-flint. Runs in about a second.  usage: python verify_irred.py [path]"""
import gzip, json, sys
from flint import nmod_poly
path=sys.argv[1] if len(sys.argv)>1 else '../data/G_b4.json.gz'
g=json.load(gzip.open(path)); RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
n=len(RE)-1; assert n==1100
FULL=(1<<(n+1))-1; poss=FULL
for l,s in [(17,4),(29,17)]:
    assert (s*s+1)%l==0
    co=[(a+b*s)%l for a,b in zip(RE,IM)]; assert co[-1]!=0
    f=nmod_poly(co,l); assert f.gcd(f.derivative()).degree()==0, 'not squarefree'
    degs=sorted(d.degree() for d,e in f.factor()[1])
    S=1
    for d in degs: S|=S<<d
    poss&=S; print('l=%d, i->%d: factor degrees %s'%(l,s,degs))
left=[k for k in range(1,n) if poss>>k&1]
print('possible degrees of a proper factor over Q(i):',left)
print('IRREDUCIBLE over Q(i)' if not left else 'NOT DECIDED')
