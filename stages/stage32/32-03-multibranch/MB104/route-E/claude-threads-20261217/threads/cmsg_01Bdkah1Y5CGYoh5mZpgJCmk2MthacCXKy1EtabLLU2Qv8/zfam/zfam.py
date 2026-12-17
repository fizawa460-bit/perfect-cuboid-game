# monodromy of the psi-symmetric 1-parameter family Z on a layer
# points in order [-d,-e,0,e,d,inf]; types given as 6 numbers (k transpositions); inf type checked
import random,sys,pickle
from collections import Counter
n=int(sys.argv[1]); m=(n-1)//2
types=list(map(int,sys.argv[2:8])); mode=sys.argv[8]  # mode O or A
exec(open('brcore.py').read())
random.seed(5);tries=0
while True:
    tries+=1
    gs=[rinv(k) for k in types[:5]]
    pr=I
    for g in gs: pr=mul(pr,g)
    ginf=inv(pr)
    if ctype(ginf)==tuple(sorted([2]*types[5]+[1]*(n-2*types[5]))) and transitive(gs+[ginf]): break
seed=canon(tuple(gs+[ginf]))
pure=[A(j,k) for j in range(6) for k in range(j+1,6)]
X={seed:0};L=[seed];q=0
while q<len(L):
    t=L[q];q+=1
    for w in pure:
        u=canon(word(t,w))
        if u not in X: X[u]=len(L);L.append(u)
N=len(L)
X1=A(3,4)+A(0,1)
R=[(1,1),(2,1),(1,1)]
def winv(w): return [(j,-s) for (j,s) in reversed(w)]
if mode=='O': gens={'X1':X1,'R':R}
else: gens={'X1':X1,'R2':R+R,'RX1R-':R+X1+winv(R)}
P={}
for name,w in gens.items():
    p=[X.get(canon(word(t,w)),-1) for t in L]
    assert -1 not in p, name
    P[name]=p
def fix(p): return sum(1 for i in range(len(p)) if p[i]==i)
def mulp(a,b): return [b[a[i]] for i in range(len(a))]
# orbits
seen=[-1]*N;orbs=[]
for s in range(N):
    if seen[s]>=0: continue
    st=[s];seen[s]=len(orbs);c=1
    while st:
        x=st.pop()
        for p in P.values():
            y=p[x]
            if seen[y]<0: seen[y]=len(orbs);st.append(y);c+=1
    orbs.append(c)
print(n,types,mode,'N',N,'Z-orbits',sorted(orbs),'gen fixed',{k:fix(v) for k,v in P.items()},flush=True)
random.seed(1);names=list(P);odd=[]
for t in range(400):
    w=[random.choice(names) for _ in range(random.randint(1,6))]
    q=list(range(N))
    for g in w: q=mulp(q,P[g])
    f=fix(q)
    if f%2: odd.append((w,f));break
print('odd element:',odd,flush=True)
pickle.dump((L,P),open('z_%d_%s_%s.pkl'%(n,''.join(map(str,types)),mode),'wb'))
