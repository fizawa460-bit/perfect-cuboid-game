# Independent random test of the circle catalogue.
from fractions import Fraction
# Tiling vertices from frames; fold labels by purely combinatorial propagation (not by the S4 tracking of tiling.py);
# random non-backtracking walks o=x0..x_L, closing automorphism gamma chosen among the 8 with gamma(o)=x_L,
# kept iff gamma is in Gamma0 (fold labels of a flag preserved). Records fan sizes j on both sides (j>=2).
import numpy as np, math, random, collections, sys
from tiling import build, key, o, B, R, LMIN
D=float(sys.argv[1]); N=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
els,_=build(D)
u0=B@o; Rk=[np.linalg.matrix_power(R,k) for k in range(8)]
vid={}; vM={}
for M,O in els:
    k=key(M@o)
    if k not in vid: vid[k]=len(vid); vM[vid[k]]=M
nbr={v:[vid.get(key(M@Rk[k]@u0)) for k in range(8)] for v,M in vM.items()}
# --- fold labels by propagation ---
E=[np.array(v) for v in [(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1)]]
def T(v): return tuple(int(x) for x in v)
def link(a):
    a=np.array(a); b=np.array((1,0,0)) if abs(a[0])==0 else np.array((0,1,0))
    c=np.cross(a,b)            # right-handed around a: b -> c
    return [T(b),T(c),T(-b),T(-c)]
i0=vid[key(o)]
lab={i0:(0,0,1)}
# orientation at o: neighbours ccw e1,e2,-e1,-e2 repeated
lk=link((0,0,1)); 
# rotate list so that position 0 is e1
s=lk.index((1,0,0)); lk=lk[s:]+lk[:s]
for k in range(8):
    if nbr[i0][k] is not None: lab[nbr[i0][k]]=lk[k%4]
q=collections.deque(nbr[i0]); bad=0
while q:
    v=q.popleft()
    if v is None or v not in nbr or v not in lab: continue
    nb=nbr[v]; known=[(k,w) for k,w in enumerate(nb) if w is not None and w in lab]
    if not known: continue
    lk=link(lab[v]); k0,w0=known[0]; s=lk.index(lab[w0])
    for k,w in enumerate(nb):
        if w is None: continue
        L_=lk[(s+(k-k0))%4]
        if w in lab:
            if lab[w]!=L_: bad+=1
        else: lab[w]=L_; q.append(w)
print("labelled",len(lab),"of",len(nbr),"inconsistencies",bad)
pos={v:{w:k for k,w in enumerate(nb) if w is not None} for v,nb in nbr.items()}
rnd=random.Random(seed)
best=collections.defaultdict(lambda:(-99,None)); found=collections.Counter()
for it in range(N):
    L=rnd.choice([3,4,5,6,7,8])
    p=[i0]; ok=True
    for s_ in range(L):
        nb=[w for w in nbr[p[-1]] if w is not None and (len(p)<2 or w!=p[-2])]
        if len(nb)<7: ok=False;break
        p.append(rnd.choice(nb))
    if not ok: continue
    xL=p[-1]
    if xL not in lab or lab[xL]!=lab[i0] or xL not in nbr: continue
    for k in range(8):
        w=nbr[xL][k]
        if w is None or lab.get(w)!=lab[nbr[i0][0]]: continue
        # gamma maps nbr[o][i] -> nbr[xL][(k+i)%8]
        prev=nbr[i0][(pos[xL][p[-2]]-k)%8]; nxt=nbr[xL][(k+pos[i0][p[1]])%8]
        seq=[prev]+p[:-1]+[xL,nxt]
        js=[]
        for t in range(L):
            a_,c,b_=seq[t],seq[t+1],seq[t+2]
            js.append((pos[c][b_]-pos[c][a_])%8)
        if 0 in js: continue
        trivial=(xL==i0 and k==0)
        for jj in (js,[8-x for x in js]):
            if min(jj)<2: continue
            m=sum(x-2 for x in jj); Q=6+L-m
            if Q<=0: continue
            found[L]+=1
            iso2=any(jj[i]==2 and jj[i-1]>2 and jj[(i+1)%L]>2 for i in range(L))
            for tag in ('all','iso2' if iso2 else None):
                if tag and Fraction(Q,L)>best[(L,tag)][0]: best[(L,tag)]=(Fraction(Q,L),tuple(jj),trivial)
from fractions import Fraction
print("closed walks with Q>0 found per L:",dict(found))
for k in sorted(best): print(k,best[k])
