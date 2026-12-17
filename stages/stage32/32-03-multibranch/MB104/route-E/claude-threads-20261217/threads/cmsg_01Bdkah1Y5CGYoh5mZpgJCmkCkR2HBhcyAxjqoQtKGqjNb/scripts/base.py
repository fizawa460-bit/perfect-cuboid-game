import random, itertools, sys
def comp(g,h): return [g[h[i]] for i in range(len(h))]  # g∘h
def inv(g):
    r=[0]*len(g)
    for i,x in enumerate(g): r[x]=i
    return r
def ctype(g):
    n=len(g);seen=[0]*n;t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=g[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def trans(gs):
    n=len(gs[0]);s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in s: s.add(y);st.append(y)
    return len(s)==n
def typ4(m): return tuple([4]*(m//2)+[1])
def typ2(n,k): return tuple([2]*k+[1]*(n-2*k))
def randinv(n,k):
    p=list(range(n));random.shuffle(p);g=list(range(n))
    for i in range(k): a,b=p[2*i],p[2*i+1];g[a]=b;g[b]=a
    return g
def rand4(n,m):
    p=list(range(n));random.shuffle(p);g=list(range(n))
    for i in range(m//2):
        c=p[4*i:4*i+4]
        for j in range(4): g[c[j]]=c[(j+1)%4]
    return g
def search(n,a,r,tries=10**6):
    m=(n-1)//2
    for _ in range(tries):
        g0=rand4(n,m);g1=randinv(n,a);gm=randinv(n,r)
        P=comp(g0,comp(g1,gm))
        if ctype(P)==typ4(m) and trans([g0,g1,gm]):
            return g0,g1,gm,inv(P)
if __name__=="__main__":
    n,a,r=map(int,sys.argv[1:4])
    print(search(n,a,r))
