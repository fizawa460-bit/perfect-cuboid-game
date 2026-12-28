# claim 1 for the combined group (python3 mkC1b.py ../pcjob/groups_comb.pkl 2000 inst): 32 parity classes x off-wall cells
# claim 1 (off-wall Delta>=0) for one weighted group, exact 2D counting: instances (terms(mu,nf,rows), reg)
import pickle, sys, itertools, os, math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob')); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','c2N'))
from fractions import Fraction as Fr
from eng import Eng
import gterms2 as gterms
from gterms2 import add, scal, ONE, NV
D=gterms.D; E=Eng(NV)
G,_=pickle.load(open(sys.argv[1],'rb')); gid=int(sys.argv[2]); outdir=sys.argv[3]
mem=G[gid]; den=1
for v in mem.values(): den=den*Fr(v).denominator//math.gcd(den,Fr(v).denominator)
wk={k:int(Fr(mem[o['g']])*den) for k,o in enumerate(D) if o['g'] in mem}
def unit(i,m=1,c=0):
    v=[Fr(0)]*(NV+1); v[i]=Fr(m); v[NV]=Fr(c); return tuple(v)
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
os.makedirs(outdir,exist_ok=True); n=0
D2=[o for o in D]
for r in itertools.product((0,1),repeat=5):
    sig=unit(0,2,r[0]); tau=unit(1,2,r[1]); cf=[unit(2+i,2,r[2+i]) for i in range(3)]
    S=scal(sig,2); T=scal(tau,2)
    dom=[E.ge(sig),E.ge(tau),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
    # all events, weighted
    gterms.D=[dict(o,w=o['w']*wk[k]) if k in wk else dict(o,kind='NONE') for k,o in enumerate(D)]
    terms=gterms.terms_at(S,T,cf)
    hs=[]
    for sg in SIGNS:
        h=scal(ONE,-2)
        for k in range(3): h=add(h,scal(cf[k],2*sg[k]))
        hs.append(add(add(S,T),h,-1))       # s+t-h
    for side in itertools.product((0,1),repeat=8):
        reg=list(dom)+[E.ge(hs[j],2) if side[j] else E.le(hs[j],-2) for j in range(8)]
        if not E.feas(reg): continue
        tt=gterms.merge(terms,reg)
        fn=f'{outdir}/c1_{"".join(map(str,r))}_{"".join(map(str,side))}.pkl'
        pickle.dump((tt,reg),open(fn,'wb')); n+=1
        print(fn,len(tt),flush=True)
print('instances',n)
