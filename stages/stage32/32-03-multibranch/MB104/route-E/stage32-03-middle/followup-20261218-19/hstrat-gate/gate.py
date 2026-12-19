import itertools, sys
sys.path.insert(0,'/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes/hstrat-gate')
from nielsen import *
from collections import Counter

def standardizer(p,g,k):
    # h with h g h^-1 = std (pairs 01,23,...)
    pairs=[]; fixed=[]
    seen=[False]*p
    for i in range(p):
        if seen[i]: continue
        if g[i]==i: fixed.append(i); seen[i]=True
        else: pairs.append((i,g[i])); seen[i]=seen[g[i]]=True
    h=[0]*p
    for j,(x,y) in enumerate(pairs): h[x]=2*j; h[y]=2*j+1
    for j,x in enumerate(fixed): h[x]=2*k+j
    return tuple(h)

class Space:
    def __init__(self,p,ks):
        self.p=p; self.ks=ks
        self.classes,raw,fix,cent=enumerate_classes(p,ks)
        self.fix=fix
        perm=list(range(p))
        for j in range(ks[fix]): perm[2*j],perm[2*j+1]=2*j+1,2*j
        self.std=tuple(perm); self.cent=centralizer(p,self.std)
        self.index={c:i for i,c in enumerate(self.classes)}
        self.cache={}
    def canon(self,tup):
        if tup in self.cache: return self.cache[tup]
        h=standardizer(self.p,tup[self.fix],self.ks[self.fix])
        t2=tuple(conj(h,g) for g in tup)
        c=canonical(t2,self.cent)
        self.cache[tup]=c
        return c
    def act(self,fn):
        # permutation of classes induced by tuple transformation fn
        return [self.index[self.canon(fn(t))] for t in self.classes]

def twist(S):
    def fn(tup):
        gS=tuple(range(len(tup[0])))
        for i in S: gS=compose(gS,tup[i])
        return tuple(conj(gS,g) if i in S else g for i,g in enumerate(tup))
    return fn
def sigma(i):
    def fn(tup):
        t=list(tup); a,b=t[i],t[i+1]
        t[i]=conj(a,b); t[i+1]=a
        return tuple(t)
    return fn
def compose_fn(f,g): return lambda t: f(g(t))
def power_fn(f,n):
    def fn(t):
        for _ in range(n): t=f(t)
        return t
    return fn

def orbits(perms,n,subset=None):
    parent=list(range(n))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    idxs=subset if subset is not None else range(n)
    s=set(idxs)
    for perm in perms:
        for i in idxs:
            j=perm[i]
            if j in s:
                a,b=find(i),find(j)
                if a!=b: parent[a]=b
    groups={}
    for i in idxs: groups.setdefault(find(i),[]).append(i)
    return sorted([len(v) for v in groups.values()],reverse=True), list(groups.values())

for p,ks,label in [(5,(2,2,2,0,1,1),'p5 222011'),(5,(2,2,1,1,1,1),'p5 221111'),
                   (7,(0,1,2,3,3,3),'p7 012333'),(7,(1,2,1,2,3,3),'p7 121233')]:
    sp=Space(p,ks)
    print('\n',label,'classes',len(sp.classes))
    perms={}
    for name,S in [('T{1,-1}',(2,3)),('T{i,-i}',(4,5)),('T{+-1,+-i}',(2,3,4,5)),('T{0,inf}',(0,1))]:
        perms[name]=sp.act(twist(S))
        o,_=orbits([perms[name]],len(sp.classes))
        print(' ',name,'orbits',o[:12],'...' if len(o)>12 else '','n_orbits',len(o))
    o,_=orbits([perms['T{1,-1}'],perms['T{i,-i}'],perms['T{+-1,+-i}']],len(sp.classes))
    print('  group<inner,outer> orbits',o)
    o,_=orbits([perms['T{1,-1}'],perms['T{i,-i}']],len(sp.classes))
    print('  group<inner> orbits',o)
    # single procyclic generator candidates: T_inner^a * T_outer^b, a,b in 0..3 (tame generator up to exponents)
    best=[]
    for a in range(4):
        for b in range(4):
            if a==0 and b==0: continue
            fn=compose_fn(power_fn(twist((2,3,4,5)),b),
                          compose_fn(power_fn(twist((2,3)),a),power_fn(twist((4,5)),a)))
            perm=sp.act(fn)
            o,_=orbits([perm],len(sp.classes))
            best.append((o[0],a,b,o))
    best.sort(reverse=True)
    print('  procyclic candidates max orbit:',[(m,a,b) for m,a,b,_ in best[:4]])
    # sigma lifts for symmetries
    if ks==(2,2,2,0,1,1):
        perm=sp.act(compose_fn(sigma(0),sigma(4)))
        fixed=[i for i in range(len(sp.classes)) if perm[i]==i]
        o,groups=orbits([perm],len(sp.classes))
        print('  iota lift sigma0*sigma4: fixed',len(fixed),'orbits',Counter(o))
    if ks==(2,2,1,1,1,1):
        perm_i=sp.act(compose_fn(sigma(0),sigma(4)))
        print('  iota lift fixed',sum(1 for i in range(len(sp.classes)) if perm_i[i]==i))

print('\n=== procyclic partitions (a=inner exp, b=outer exp) ===')
for p,ks,label in [(5,(2,2,2,0,1,1),'p5 222011'),(5,(2,2,1,1,1,1),'p5 221111'),(7,(0,1,2,3,3,3),'p7 012333')]:
    sp=Space(p,ks)
    for a in range(3):
        for b in range(3):
            if a==0 and b==0: continue
            fn=compose_fn(power_fn(twist((2,3,4,5)),b),
                          compose_fn(power_fn(twist((2,3)),a),power_fn(twist((4,5)),a)))
            perm=sp.act(fn)
            o,_=orbits([perm],len(sp.classes))
            print(label,'a',a,'b',b,'orbits',o)
