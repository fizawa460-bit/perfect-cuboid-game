import itertools, sys, math
from collections import Counter
exec(open('perG.py').read().split("rng=random.Random")[0])
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        for rest in pairings(lst[1:i]+lst[i+1:]): yield [(a,lst[i])]+rest
def build(t,pairs):
    H=4*t+2; alpha=[0]*H
    for a,b in pairs: alpha[a]=b; alpha[b]=a
    sigma=[0]*H; vert=[0]*H; pos=[0]*H
    for v in range(t):
        for i in range(4):
            h=4*v+i; sigma[h]=4*v+(i+1)%4; vert[h]=v; pos[h]=i%2
    L1,L2=4*t,4*t+1; sigma[L1]=L1; sigma[L2]=L2; vert[L1]=t; vert[L2]=t+1
    if alpha[L1]==L2: return None
    V=t+2; par=list(range(V))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for h in range(H): par[f(vert[h])]=f(vert[alpha[h]])
    if len({f(v) for v in range(V)})>1: return None
    phi=[sigma[alpha[h]] for h in range(H)]
    seen=[-1]*H; faces=[]
    for h in range(H):
        if seen[h]<0:
            c=[];x=h
            while seen[x]<0: seen[x]=len(faces); c.append(x); x=phi[x]
            faces.append(c)
    if V-H//2+len(faces)!=2: return None
    return dict(t=t,H=H,alpha=alpha,vert=vert,pos=pos,faces=faces,face_of=seen,L1=L1,L2=L2)
def classsize(lam):
    N=sum(lam); c=Counter(lam); d=1
    for k,m in c.items(): d*=k**m*math.factorial(m)
    return math.factorial(N)//d
lam=tuple(int(x) for x in sys.argv[1:]); t=len(lam)-1; N=sum(lam)
UA=[0,0];UD=[0,0]
for pr in pairings(list(range(4*t+2))):
    G=build(t,pr)
    if G is None: continue
    sf=int(G['face_of'][G['L1']]==G['face_of'][G['L2']])
    for Ls in set(itertools.permutations(lam)):
        A,D=counts(G,list(Ls)); UA[sf]+=A; UD[sf]+=D
den=math.factorial(t)*4**t
fac=math.factorial(N)/classsize(lam)/den
print("lam",lam,"A diff/same",UA[0]*fac,UA[1]*fac,"D diff/same",UD[0]*fac,UD[1]*fac)
