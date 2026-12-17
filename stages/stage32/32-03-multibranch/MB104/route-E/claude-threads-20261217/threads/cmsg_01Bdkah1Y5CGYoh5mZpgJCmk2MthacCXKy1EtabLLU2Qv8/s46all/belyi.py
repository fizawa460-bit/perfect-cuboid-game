import sys,random
from construct import cycles,transitive
def ct(x): return tuple(sorted((len(c) for c in cycles(x)),reverse=True))
def perm_of_type(n,parts):
    pts=list(range(n));random.shuffle(pts);x=list(range(n));i=0
    for k in parts:
        cyc=pts[i:i+k];i+=k
        for j in range(k): x[cyc[j]]=cyc[(j+1)%k]
    return x
def comp(a,b): return [a[b[i]] for i in range(len(b))]
def invp(a):
    r=[0]*len(a)
    for i,v in enumerate(a): r[v]=i
    return r
def T(parts,n): return tuple(sorted(parts+[1]*(n-sum(parts)),reverse=True))
def find(p,a,tries=200000):
    m=(p-1)//2;r=m-a
    L0=[4]*(r//2)+[2]*a; L4=[4]*(a//2)+[2]*r; Li=[4]*(m//2)
    z=perm_of_type(p,Li);t4=T(L4,p)
    for _ in range(tries):
        x=perm_of_type(p,L0)
        y=invp(comp(z,x))  # z x y = 1
        if ct(y)==t4 and transitive([x,y],list(range(p))): return x,y,z
    return None
random.seed(2)
for p in (13,17,29,37,41,53):
    m=(p-1)//2
    for a in range(2,m,2):
        if (m-a)%2: continue
        print(p,a,m-a,find(p,a) is not None,flush=True)
