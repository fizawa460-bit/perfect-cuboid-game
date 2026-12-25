# 監査3の確認（独立）。使い方: python3 checks.py <fev2> <ev.txt> <f4p dir> <c1x/inst dir>
import sys, os, glob, pickle, itertools, random, subprocess
from collections import Counter
from fractions import Fraction as Fr
FEV, EV, F4P, INST = sys.argv[1:5]
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
# 1) event multiset closed under swapping c's
tok=open(EV).read().split(); p=[0]
def nx(): p[0]+=1; return int(tok[p[0]-1])
evs=[]
for _ in range(nx()):
    g=nx(); st=nx(); w=nx(); nf=nx(); nk=tuple(nx() for _ in range(nf))
    cons=[tuple(nx() for _ in range(6)) for _ in range(nx())]; ys=[]
    for e in range(nx()):
        den=nx(); need=nx(); f=tuple(nx() for _ in range(6)); cf=tuple(nx() for _ in range(nf)); ys.append((den,need,f,cf))
    evs.append((st,w,nk,cons,ys))
def canon(ev,perm):
    st,w,nk,cons,ys=ev; P=lambda v:(v[0],v[1])+tuple(v[2+perm[k]] for k in range(3))+(v[5],); best=None
    for fp in itertools.permutations(range(len(nk))):
        key=(st,w,tuple(nk[j] for j in fp),tuple(sorted(P(c) for c in cons)),tuple(sorted((d,n,P(f),tuple(cf[j] for j in fp)) for d,n,f,cf in ys)))
        best=key if best is None or key<best else best
    return best
base=Counter(canon(e,(0,1,2)) for e in evs)
for perm in [(1,0,2),(0,2,1)]: print('symmetry',perm,Counter(canon(e,perm) for e in evs)==base)
# 2) weights
rows=pickle.load(open(f'{F4P}/perG.pkl','rb'))
for f in sorted(glob.glob(f'{F4P}/dense_26_9_*.pkl')): rows+=pickle.load(open(f,'rb'))
bad=set(g for x,d in rows for g,v in d.items() if v<0)
G10,_=pickle.load(open(f'{F4P}/groups_rat10.pkl','rb')); Gc,_=pickle.load(open(f'{F4P}/groups_comb.pkl','rb'))
fail={1010,1007,1011,1000,1013,1001,1017,1016,1021,1015,1019,1020,1025,1023,1032,1024,1029,1026,1033}
tot=Counter()
for g in G10:
    if g not in fail:
        for s,w in G10[g].items(): tot[s]+=Fr(w)
for s,w in Gc[2000].items(): tot[s]+=Fr(w)
print('bad',len(bad),'bad with total!=1',sum(1 for g in bad if tot[g]!=1),'others over 1',sum(1 for s in tot if s not in bad and tot[s]>1))
# 3) cell coverage
names=set(os.path.basename(f)[:-4] for f in glob.glob(f'{INST}/c1_*.pkl')); random.seed(9); n=miss=0
for _ in range(200000):
    sc=random.choice([5,20,100,1000,10**5]); sg,ta=random.randint(0,sc),random.randint(0,sc); c=sorted(random.randint(1,sc) for _ in range(3))
    d=[2*sg+2*ta-(-2+sum(2*sg_[k]*c[k] for k in range(3))) for sg_ in SIGNS]
    if 0 in d: continue
    n+=1; nm='c1_'+''.join(str(x%2) for x in (sg,ta,*c))+'_'+''.join('1' if x>=2 else '0' for x in d); miss+=nm not in names
print('off-wall points',n,'not covered',miss)
# 4) corner c3<=5
pairs=[]
for c1 in range(1,6):
  for c2 in range(c1,6):
    for c3 in range(c2,6):
      for h in set(2*(a*c1+b*c2+c*c3)-2 for a,b,c in SIGNS):
        for s in range(2,h-1,2):
          t=h-s
          if t>=2 and h%2==0: pairs.append((((s,0) if s>=t else (0,t))+(c1,c2,c3),(s,t,c1,c2,c3)))
out=subprocess.run([FEV,EV],input='\n'.join(' '.join(map(str,q)) for pr in pairs for q in pr),capture_output=True,text=True).stdout.strip().split('\n')
v=[sum(int(x.split(':')[1]) for x in (l.split(' : ')[1].split() if ' : ' in l else [])) for l in out]
print('corner pairs',len(pairs),'shortfall',sum(1 for i in range(len(pairs)) if v[2*i]+v[2*i+1]<0))
