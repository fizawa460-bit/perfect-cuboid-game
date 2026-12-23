import os
# test: E2(P) == 1/2 * sum over 2D START events e active at L=P+(0,2) of w_e * count_e(at site P+(1,1), cons ignored)
import pickle, random, sys
from fractions import Fraction as Fr
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob','d5.pkl'),'rb'))
I2=[k for k,o in enumerate(D) if len(o['free'])==2]
def val(f,s,t,c): return f[0]*s+f[1]*t+f[2]*c[0]+f[3]*c[1]+f[4]*c[2]+f[5]
def active(o,s,t,c): return all(val(cn,s,t,c)==0 for cn in o['cons'])
import math
def count(o,s,t,c,B=3000):
    need={e:(2 if e in o['ge2'] else 1) for e,_,_ in o['ys']}
    nk=[2 if f in o['ge2'] else 1 for f in o['free']]
    rows=[(Fr(val(f,s,t,c))-need[e],(Fr(cf[0]),Fr(cf[1]))) for e,f,cf in o['ys']]
    cnt=0; started=False
    for u in range(nk[0],B):
        lo=nk[1]; hi=B; ok=True
        for g,(a0,a1) in rows:
            r=g-a0*u
            if a1==0:
                if r<0: ok=False;break
            elif a1>0: hi=min(hi, math.floor(r/a1))
            else: lo=max(lo, math.ceil(r/a1))
        if ok and hi>=lo: cnt+=hi-lo+1; started=True
        elif started and ok is False: pass
    return cnt
def S2E2(L,c):
    x,y=L; out={}
    sS=x+1; tS=y+1
    S=[k for k in I2 if D[k]['kind']=='START' and active(D[k],sS,tS,c)]
    return S
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
import itertools
SG=[(a,b,e) for a in (1,-1) for b in (1,-1) for e in (1,-1)]
tested=0
while tested<6:
    c=tuple(sorted(random.randint(1,9) for _ in range(3)))
    j=random.randrange(8); h=2*sum(s*x for s,x in zip(SG[j],c))-2
    H=h+2
    if H<10: continue
    x=random.randrange(4,H-5,2); y=H-x
    if y<6: continue
    L=(x,y); P1=(x,y-2); P2=(x-2,y)
    Sact=[k for k in I2 if D[k]['kind']=='START' and active(D[k],x+1,y+1,c)]
    for P in (P1,P2):
        Eact=[k for k in I2 if D[k]['kind']=='END' and active(D[k],P[0],P[1],c)]
        E2=sum(D[k]['w']*count(D[k],P[0],P[1],c) for k in Eact)
        ext=sum(D[k]['w']*count(D[k],P[0]+1,P[1]+1,c) for k in Sact)
        S2=sum(D[k]['w']*count(D[k],x+1,y+1,c) for k in Sact)
        print(c,'h',h,'L',L,'P',P,'E2',E2,'ext/2',Fr(ext,2),'S2(L)',S2,flush=True)
    tested+=1
