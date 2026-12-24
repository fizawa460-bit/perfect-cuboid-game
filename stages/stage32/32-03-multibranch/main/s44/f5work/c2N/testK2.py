# validate build_T (integrality-fixed) against direct brute force of the instance's terms WITH integrality
import sys, pickle, random
from fractions import Fraction as Fr
from exact2d import *
from buildT import build_T
from pre2 import nk
fn=sys.argv[1]; NP=int(sys.argv[2]) if len(sys.argv)>2 else 5
terms,reg=pickle.load(open(fn,'rb'))[:2]
T,cons=build_T(fn); n=4
NV=5
def val4(X,q): return sum(X[i]*q[i] for i in range(n))+X[n]
def p5(q): return [q[0],0,q[1],q[2],q[3]]   # drop index 1 (fixed 0)
def gv(g,p): return sum(Fr(g[i])*p[i] for i in range(NV))+Fr(g[NV])
def brute_terms(p,B=70):
    tot=0
    for t in terms:
        if any(gv(g,p)!=0 for g in t['eqs']): continue
        lo=nk(t['k']); R=[(gv(g,p),c) for g,c in t['ys']]
        cnt=0
        for u in range(lo[0],B):
            for v in range(lo[1],B):
                ok=True
                for G,c in R:
                    y=G-Fr(c[0])*u-Fr(c[1])*v
                    if y<0 or y.denominator!=1: ok=False; break
                if ok: cnt+=1
        tot+=t['mu']*cnt
    return tot
random.seed(2); done=0; tries=0
while done<NP and tries<5000:
    tries+=1; sc=random.choice([2,5,10])
    q=[random.randint(0,sc) for _ in range(n)]
    if not all(val4(c,q)>=0 for c in cons): continue
    box=[]
    for i in range(n):
        e=[Fr(0)]*(n+1); e[i]=Fr(1); e[n]=Fr(-q[i]); box.append(tuple(e)); e=[Fr(0)]*(n+1); e[i]=Fr(-1); e[n]=Fr(q[i]); box.append(tuple(e))
    node=Node(cons+box,n); F=0
    for mu,rows in T:
        while True:
            try: P=count_poly(node,rows,n); break
            except NeedResidue as e: node.known[('mod',e.X,e.d)]=val4(e.X,q)%e.d
        F+=mu*evalpoly(P,q)
    b=brute_terms(p5(q))
    print(q,'buildT',F,'brute',b,'OK' if F<=b else 'BAD(F>brute)', 'eq' if F==b else '')
    done+=1
