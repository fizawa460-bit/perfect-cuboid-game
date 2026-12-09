import pickle,sys
sys.argv=['x','5','150']
src=open('refine.py').read().split("res=[]\nfor i,(N,D,dbl)")[0]
exec(src)
import mpmath as mp
from cypari import pari
target=tuple(int(c) for c in sys.argv_t) if False else None
import itertools
PAT=(0,2,0,2)
data=[d for d in data if tuple(len(d[2][y]) for y in range(2,6))==PAT]
vals=[]
for N,D,dbl in data:
    c,err=refine(N,D,dbl); vals.append(c[0])
mp.mp.dps=150
u=[]
for v in vals:
    if all(abs(v-w)>1e-40 for w in u): u.append(v)
print(len(vals),len(u))
pari.set_real_precision(140)
x=pari('x')
P=pari(1)
for v in u:
    P=P*(x-pari(mp.nstr(v.real,140))-pari('I')*pari(mp.nstr(v.imag,140)))
co=[P.polcoef(k) for k in range(len(u)+1)]
rec=[]
for c in co:
    re=pari.bestappr(pari.real(c),pari('10^60')); im=pari.bestappr(pari.imag(c),pari('10^60'))
    print(abs(re+pari('I')*im-c) < pari('1e-100'), re, im)
    rec.append(re+pari('I')*im)
Q=sum(r*x**k for k,r in enumerate(rec))
Qy=pari(str(Q).replace('I','y'))
K=pari.nfinit('y^2+1')
fa=pari.nffactor(K,Qy)
print(fa[0])
for f in fa[0]:
    f=pari.lift(f); absp=pari.rnfequation(K,f); red=pari.polredbest(absp)
    nf=pari.nfinit([red,[5]])
    print([ (int(pr[2]),int(pr[3])) for pr in pari.idealprimedec(nf,5)])
