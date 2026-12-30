# Ping-pong on powers: for loxodromic words g, h (length <= L) without a common fixed point, test <g^k, h^m> free
# with Apollonian disks, total k|g| + m|h| <= MAXT.  Input: conj/*.txt lines (u-vectors), as runconj.py.
import sys,os,cmath,random,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from certify_fast import diskset, ok, lift, fixmu
from deep import gen_words
from schottky import mul, inv
from certify_v2 import lox
L=int(os.environ.get('L','4')); MAXT=int(os.environ.get('MAXT','23')); TR=int(os.environ.get('TR','6')); G=int(os.environ.get('G','24')); KMAX=int(os.environ.get('KMAX','6'))
def mpow(A,k):
    R=[[1,0],[0,1]]
    for _ in range(k): R=mul(R,A)
    return R
def search(O):
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    W=[(w,m) for w,m in gen_words(H1,H2,O,L) if lox(m)]
    # one representative per cyclic class is enough; keep all (cheap)
    cands=[]
    for (wa,ma) in W:
        for (wb,mb) in W:
            if wa>=wb: continue
            for k in range(1,KMAX+1):
                for mm in range(1,KMAX+1):
                    t=k*len(wa)+mm*len(wb)
                    if t<=MAXT: cands.append((t,wa,ma,k,wb,mb,mm))
    cands.sort(key=lambda c:c[0])
    rnd=random.Random(3)
    Ps=[]
    for _ in range(TR):
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        d=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(d); P=[[x/s for x in r] for r in P]; Ps.append((P,inv(P)))
    cache={}
    def ds(w,m,k,pi):
        key=(w,k,pi)
        if key not in cache:
            P,Pi=Ps[pi]; A=mul(mul(P,mpow(m,k)),Pi)
            cache[key]=diskset(A,G) if abs(A[1][0])>1e-10 else None
        return cache[key]
    for t,wa,ma,k,wb,mb,mm in cands:
        for pi in range(TR):
            if ok(ds(wa,ma,k,pi),ds(wb,mb,mm,pi)): return (t,'(%s)^%d'%(wa,k),'(%s)^%d'%(wb,mm))
    return None
for fn in sys.argv[1:]:
    name=None;k=0
    for line in open(fn):
        line=line.strip()
        if not line: continue
        if line.startswith('#'): name=line[2:]; k=0; continue
        k+=1
        if line=='REAL': continue
        v=[float(x) for x in line.split()]
        z=[complex(v[2*i],v[2*i+1]) for i in range(9)]
        O=np.array(z).reshape(3,3).T
        print(name,k,search(O),flush=True)
