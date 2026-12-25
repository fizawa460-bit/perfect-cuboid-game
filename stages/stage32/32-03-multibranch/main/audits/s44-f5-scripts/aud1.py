# audit 1: problem value (buildT, as the exact checker counts it) <= independent value from fev2 (per-event counts of d5)
import sys, glob, pickle, random, subprocess, re, os
sys.path.insert(0,'/home/user/s44/c2N')
from fractions import Fraction as Fr
from exact2d import *
from buildT import build_T
def fev2(pts):
    inp='\n'.join(' '.join(map(str,p)) for p in pts)
    out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input=inp,capture_output=True,text=True,env={'PEREV':'1'}).stdout.split('\n')
    res=[]; cur={'S':0,'E':0}
    for l in out:
        if l.startswith('E '):
            p=l.split()
            if p[4]=='nf2': cur[p[3]]+=int(p[5][1:])*int(p[7])
        elif ':' in l: res.append(cur); cur={'S':0,'E':0}
    return res
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
def points(fn,q):
    b=os.path.basename(fn)[:-4].split('_')
    if b[0]=='k': ax,r,j=b[1],b[2],int(b[3])
    else: r,j,T=b[1],int(b[2]),b[3]
    r=[int(x) for x in r]; S=2*(2*q[0]+r[0]); c=[2*q[1+i]+r[1+i] for i in range(3)]
    h=-2+sum(2*SIGNS[j][k]*c[k] for k in range(3))
    if b[0]=='k':
        other=h-S
        Q=(S,0) if ax=='s' else (0,S); P=(S,other) if ax=='s' else (other,S)
        R=fev2([Q+tuple(c),P+tuple(c)]); return (R[0]['S']+R[1]['S']-R[1]['E'], -R[1]['E']-R[0]['E'])
    Y=h+2-S; R=fev2([(S,Y)+tuple(c)]); v=R[0]['S']; vn=-R[0]['E']
    nb={'1':(S,Y-2),'2':(S-2,Y)}
    for t in T:
        R=fev2([nb[t]+tuple(c)]); v+=R[0]['S']-R[0]['E']; vn+=-R[0]['E']
    return (v,vn)
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
files=sorted(glob.glob(sys.argv[1])); NP=int(sys.argv[3]) if len(sys.argv)>3 else 3
n=0; bad=0; eq=0; negbad=[0]
for fn in files:
    T,cons=build_T(fn); nq=4
    def val(X,q): return sum(X[i]*q[i] for i in range(nq))+X[nq]
    got=0; tries=0
    while got<NP and tries<3000:
        tries+=1; sc=random.choice([3,6,12,25])
        q=[random.randint(0,sc) for _ in range(nq)]
        if not all(val(c,q)>=0 for c in cons): continue
        box=[]
        for i in range(nq):
            e=[Fr(0)]*(nq+1); e[i]=Fr(1); e[nq]=Fr(-q[i]); box.append(tuple(e)); e=[Fr(0)]*(nq+1); e[i]=Fr(-1); e[nq]=Fr(q[i]); box.append(tuple(e))
        node=Node(cons+box,nq); F=0; Fneg=0
        for mu,rows in T:
            while True:
                try: P=count_poly(node,rows,nq); break
                except NeedResidue as e: node.known[('mod',e.X,e.d)]=val(e.X,q)%e.d
            v_=mu*evalpoly(P,q); F+=v_
            if mu<0: Fneg+=v_
        ind,indneg=points(fn,q); n+=1; got+=1
        if Fneg!=indneg: negbad[0]+=1; print('NEGMISMATCH',os.path.basename(fn),q,Fneg,indneg,flush=True)
        if F>ind: bad+=1; print('BAD',os.path.basename(fn),q,F,ind,flush=True)
        elif F==ind: eq+=1
        if os.environ.get("SHOW"): print(os.path.basename(fn),q,F,ind,flush=True)
print('checked',n,'points over',len(files),'problems; problem>true:',bad,'equal:',eq,'END-part mismatches:',negbad[0],flush=True)
