import pickle,sys,random
L,perms=pickle.load(open(sys.argv[1],'rb'));N=len(L)
def fix(p): return sum(1 for i in range(N) if p[i]==i)
def mul(a,b): return [b[a[i]] for i in range(N)]
print(sys.argv[1],'N',N,'gen fixed:',[fix(p) for p in perms])
random.seed(0);odd=None
for t in range(300):
    w=[random.randrange(len(perms)) for _ in range(random.randint(2,6))]
    q=list(range(N))
    for g in w: q=mul(q,perms[g])
    f=fix(q)
    if f%2: odd=(w,f);break
print('odd-fixed element:',odd)
# 2-block test: minimal block containing {0,y}
def minblock(y):
    par=list(range(N))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    par[fd(y)]=fd(0);stack=[(0,y)]
    while stack:
        a,b=stack.pop()
        for p in perms:
            u,v=fd(p[a]),fd(p[b])
            if u!=v: par[v]=u;stack.append((p[a],p[b]))
    r=fd(0);return sum(1 for x in range(N) if fd(x)==r)
if odd is None and len(sys.argv)>2:
    # find y with block size 2
    cands=[y for y in range(1,N) if all(True for p in perms)]
    found=[]
    for y in range(1,N):
        if minblock(y)==2: found.append(y);break
    print('2-block partner:',found)
