import sys,os,pickle,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cmath, random
from certify_fast import diskset, ok, lift, fixmu
from deep import gen_words
from schottky import mul, inv, tr
def lox(m):
    t=tr(m); disc=cmath.sqrt(t*t-4); l1=(t+disc)/2; l2=(t-disc)/2
    return abs(abs(l1)-abs(l2))>1e-6
def search(O,L,maxtot,trials,G,seed=11):
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    W0=[(w,m) for w,m in gen_words(H1,H2,O,L) if lox(m)]
    if not W0: return 'no loxodromic word'
    rnd=random.Random(seed); best=None
    for t in range(trials):
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        det=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(det); P=[[x/s for x in r] for r in P]; Pi=inv(P)
        W=[]
        for w,m in W0:
            A=mul(mul(P,m),Pi)
            if abs(A[1][0])<1e-10: continue
            d=diskset(A,G)
            if d is not None: W.append((w,d))
        W.sort(key=lambda x:len(x[0]))
        lim=maxtot if best is None else best[0]-1
        for tot in range(2,lim+1):
            found=None
            for i,(wa,da) in enumerate(W):
                if len(wa)>=tot: break
                for wb,db in W[i+1:]:
                    if len(wa)+len(wb)==tot and ok(da,db): found=(tot,wa,wb); break
                if found: break
            if found: best=found; break
    return best
if __name__=='__main__':
    data=pickle.load(open(sys.argv[1],'rb'))
    L=int(os.environ.get('L','5')); MAXT=int(os.environ.get('MAXT','11')); TR=int(os.environ.get('TR','8')); G=int(os.environ.get('G','20'))
    for name,tg,k,n,O,smin in data:
        if k not in ('complex','real-hyperbolic') or smin<1e-8: continue
        r=search(O,L,MAXT,TR,G)
        print(name,tuple(round(x,4) for x in tg),k,r,flush=True)
