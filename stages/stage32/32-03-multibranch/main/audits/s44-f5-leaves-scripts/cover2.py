import pickle,random,subprocess,math
import numpy as np
from fractions import Fraction as Fr
LEAVES=pickle.load(open('leaves.pkl','rb')); n=5
terms,reg=pickle.load(open('/home/user/s44/c1x/inst/c1_10000_01010111.pkl','rb'))
W=pickle.load(open('/home/user/s44/f4p/groups_comb.pkl','rb'))[0][2000]
def regok(q): return all(sum(Fr(a[i])*q[i] for i in range(n))<=Fr(b) for a,b in reg)
# integer rows
rows=[]; owner=[]
for k,(cs,mods,F) in enumerate(LEAVES):
    for g in cs:
        den=1
        for x in g: den=den*x.denominator//math.gcd(den,x.denominator)
        rows.append([int(x*den) for x in g]); owner.append(k)
R=np.array(rows,dtype=object); A=np.array([r[:n] for r in rows],dtype=np.int64); b=np.array([r[n] for r in rows],dtype=np.int64)
owner=np.array(owner); nleaf=len(LEAVES)
def modok(q,mods):
    for X,d,r in mods:
        X=[Fr(x) for x in X]; v=sum(X[i]*q[i] for i in range(n))+X[n]
        if v.denominator!=1 or int(v)%d!=r: return False
    return True
random.seed(11); pts=[]
while len(pts)<1500:
    sc=random.choice([3,6,12,30,100,1000]); q=[random.randint(0,sc) for _ in range(n)]
    if regok(q): pts.append(q)
nocov=0; multi=0; recs=[]
for q in pts:
    ok=(A@np.array(q,dtype=np.int64)+b>=0)
    bad=np.bincount(owner[~ok],minlength=nleaf)
    cand=[k for k in np.nonzero(bad==0)[0] if modok(q,LEAVES[k][1])]
    if not cand: nocov+=1; continue
    multi+=len(cand)>1
    F=LEAVES[cand[0]][2]
    v=sum(Fr(c)*(1 if int(k.split(',')[0])<0 else q[int(k.split(',')[0])])*(1 if int(k.split(',')[1])<0 else q[int(k.split(',')[1])]) for k,c in F.items())
    recs.append((q,v,(2*(2*q[0]+1),2*(2*q[1]))+tuple(2*q[2+i] for i in range(3))))
out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input='\n'.join(' '.join(map(str,p)) for q,v,p in recs),capture_output=True,text=True).stdout.strip().split('\n')
above=0; eq=0
for (q,v,p),l in zip(recs,out):
    d={int(x.split(':')[0]):int(x.split(':')[1]) for x in l.split(' : ')[1].split()} if ' : ' in l else {}
    tv=840*sum(Fr(w)*d.get(g,0) for g,w in W.items())
    above+=v>tv; eq+=v==tv
print('points',len(pts),'not covered',nocov,'in several leaves',multi,'leaf polynomial above true',above,'equal',eq)
