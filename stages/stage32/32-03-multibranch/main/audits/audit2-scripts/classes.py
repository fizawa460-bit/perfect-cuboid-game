import itertools,sys
sys.path.insert(0,'/home/user/aud')
# independent octahedral group: Mobius maps over Q(i) acting on B, built from z->iz and z->(1+z)/(1-z)
from fractions import Fraction as F
INF='inf'
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cadd(a,b): return (a[0]+b[0],a[1]+b[1])
def cinv(a):
    n=a[0]*a[0]+a[1]*a[1]; return (F(a[0])/n,F(-a[1])/n)
Z=(0,0);O=(1,0);I=(0,1)
B=[Z,INF,O,(-1,0),I,(0,-1)]
def mob(M,z):
    a,b,c,d=M
    if z==INF: num,den=a,c
    else: num,den=cadd(cm(a,z),b),cadd(cm(c,z),d)
    if den==Z: return INF
    r=cm(num,cinv(den)); return (F(r[0]),F(r[1]))
def norm(z): return z if z==INF else (F(z[0]),F(z[1]))
Bn=[norm(z) for z in B]
def perm(M): return tuple(Bn.index(norm(mob(M,z))) for z in Bn)
g1=perm((I,Z,Z,O)); g2=perm((O,O,(-1,0),O))
G={tuple(range(6))};fr=[tuple(range(6))]
while fr:
    nf=[]
    for g in fr:
        for h in (g1,g2):
            c=tuple(h[g[k]] for k in range(6))
            if c not in G: G.add(c); nf.append(c)
    fr=nf
assert len(G)==24
def act(g,a):
    b=[None]*6
    for k in range(6): b[g[k]]=a[k]
    return tuple(b)
def classes(p):
    m=(p-1)//2; seen={}
    for a in itertools.product(range(m+1),repeat=6):
        if sum(a)!=2*p-2: continue
        if not any(a[x]==m and a[y]==m for x,y in [(0,1),(2,3),(4,5)]): continue
        o=min(act(g,a) for g in G)
        if o not in seen: seen[o]=sum(1 for g in G if act(g,a)==a)
    return seen
if __name__=='__main__':
    from collections import defaultdict
    for p in map(int,sys.argv[1:]):
        s=classes(p); by=defaultdict(list)
        for o,st in s.items(): by[tuple(sorted(o))].append((o,st))
        multi={k:v for k,v in by.items() if len(v)>1}
        print('p',p,'O-classes',len(s),'multisets with >=2 classes',len(multi))
        if p<=11:
            for k,v in sorted(multi.items()): print('  ',k,v)
