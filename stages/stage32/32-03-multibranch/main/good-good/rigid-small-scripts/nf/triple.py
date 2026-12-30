# Schottky search for rank-3 free subgroups: loxodromic words g1,g2,g3 (powers allowed) whose 6 Apollonian disks are
# pairwise disjoint (after a random Moebius conjugation).  Reports the least total length sum k_i |w_i|.
import sys,os,cmath,random,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from certify_fast import diskset, lift
from deep import gen_words
from schottky import mul, inv
from certify_v2 import lox
L=int(os.environ.get('L','3')); KMAX=int(os.environ.get('KMAX','3')); TR=int(os.environ.get('TR','6')); G=int(os.environ.get('G','10')); MAXT=int(os.environ.get('MAXT','30'))
def mpow(A,k):
    R=[[1,0],[0,1]]
    for _ in range(k): R=mul(R,A)
    return R
def search(O):
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    W=[(w,m) for w,m in gen_words(H1,H2,O,L) if lox(m)]
    rnd=random.Random(5); best=None
    for t in range(TR):
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        d=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(d); P=[[x/s for x in r] for r in P]; Pi=inv(P)
        nodes=[]  # (len, label, wordid, c1,r1,c2,r2)
        for wi,(w,m) in enumerate(W):
            for k in range(1,KMAX+1):
                if k*len(w)>MAXT: continue
                A=mul(mul(P,mpow(m,k)),Pi)
                if abs(A[1][0])<1e-10: continue
                D=diskset(A,G)
                if D is None: continue
                for row in D: nodes.append((k*len(w),'(%s)^%d'%(w,k),wi,row[0],row[1].real,row[2],row[3].real))
        if len(nodes)<3: continue
        nodes.sort(key=lambda x:x[0])
        ln=np.array([x[0] for x in nodes]); wid=np.array([x[2] for x in nodes])
        c1=np.array([x[3] for x in nodes]); r1=np.array([x[4] for x in nodes]); c2=np.array([x[5] for x in nodes]); r2=np.array([x[6] for x in nodes])
        mg=1+1e-6
        def dj(ca,ra,cb,rb): return np.abs(ca[:,None]-cb[None,:])>(ra[:,None]+rb[None,:])*mg
        C=dj(c1,r1,c1,r1)&dj(c1,r1,c2,r2)&dj(c2,r2,c1,r1)&dj(c2,r2,c2,r2)
        C&=(wid[:,None]!=wid[None,:])
        N=len(nodes); lim=best[0] if best else MAXT+1
        for i in range(N):
            if 3*ln[i]>=lim: break
            js=np.nonzero(C[i,i+1:])[0]+i+1
            for j in js:
                if ln[i]+2*ln[j]>=lim: break
                common=C[i]&C[j]; common[:j+1]=False
                ks=np.nonzero(common)[0]
                if len(ks):
                    k=ks[0]; tot=ln[i]+ln[j]+ln[k]
                    if tot<lim: lim=tot; best=(int(tot),nodes[i][1],nodes[j][1],nodes[k][1])
    return best
for fn in sys.argv[1:]:
    name=None;kk=0
    for line in open(fn):
        line=line.strip()
        if not line: continue
        if line.startswith('#'): name=line[2:]; kk=0; continue
        kk+=1
        if line=='REAL': continue
        v=[float(x) for x in line.split()]
        z=[complex(v[2*i],v[2*i+1]) for i in range(9)]
        O=np.array(z).reshape(3,3).T
        print(name,kk,search(O),flush=True)
        if os.environ.get('FIRST'): break
