# Deeper ping-pong search for selected rigid configurations: words in H1 u H2 letters, alternating groups, with
# adjacent commuting letters (o_ij = 0) treated as reducible (skip the word if a commuting adjacent pair appears in
# non-canonical order), more random conjugations and a finer radius grid.
import sys, os, pickle, math, cmath, random, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from certify_fast import diskset, ok, lift
from schottky import mul, inv, loxodromic
def gen_words(H1,H2,O,L):
    comm=set()
    for i,a in enumerate('abc'):
        for j,x in enumerate('xyz'):
            if abs(O[i,j])<1e-9: comm.add((a,x)); comm.add((x,a))
    order={c:k for k,c in enumerate('abcxyz')}
    out=[]
    groups=[H1,H2]
    def rec(w,last,mat,ln):
        if ln>0: out.append((w,mat))
        if ln==L: return
        for gi,grp in enumerate(groups):
            if gi==last: continue
            for n,g in grp:
                if w and (w[-1],n) in comm and order[w[-1]]>order[n]: continue   # canonical order for commuting pair
                if len(w)>=2 and (w[-1],n) in comm and w[-2]==n: continue        # n w[-1] n = w[-1]
                rec(w+n,gi,mul(mat,g),ln+1)
    rec('',-1,[[1,0],[0,1]],0)
    return out
def search(O,L,maxtot,trials,G,seed=11):
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    W0=[(w,m) for w,m in gen_words(H1,H2,O,L) if loxodromic(m)]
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
    want=os.environ.get('WANT','')   # e.g. "diag:0.25,0.25,0.25;diag:0,0.5,0.5"
    L=int(os.environ.get('L','4')); MAXT=int(os.environ.get('MAXT','7')); TR=int(os.environ.get('TR','30')); G=int(os.environ.get('G','30'))
    sel=[]
    for item in want.split(';'):
        if not item: continue
        nm,ts=item.split(':'); ts=tuple(float(x) for x in ts.split(','))
        sel.append((nm,ts))
    for name,targets,n,real,c,O in data:
        if n or real or np.any(np.abs(np.abs(O**2)-1)<1e-8): continue
        tt=tuple(round(x,4) for x in targets)
        if sel and not any(nm==name and all(abs(a-b)<1e-6 for a,b in zip(ts,tt)) for nm,ts in sel): continue
        r=search(O,L,MAXT,TR,G)
        print(name,tt,r,flush=True)
