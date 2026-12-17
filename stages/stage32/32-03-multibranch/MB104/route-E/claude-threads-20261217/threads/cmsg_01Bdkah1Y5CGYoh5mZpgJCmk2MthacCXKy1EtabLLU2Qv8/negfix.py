# neg-fixed legs <-> degree-p covers G over (0,inf,1,-1) with cycle types (4^k 1, 4^k 1, 2^a 1.., 2^b 1..), k=m/2
import random, sys
def cyc_type(g):
    n=len(g); seen=[0]*n; t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1; j=g[j]; l+=1
            t.append(l)
    return sorted(t,reverse=True)
def rand_in_class(n,parts):
    p=list(range(n)); random.shuffle(p); g=list(range(n)); i=0
    for L in parts:
        c=p[i:i+L]; i+=L
        for j in range(L): g[c[j]]=c[(j+1)%L]
    return g
def mul(g,h): return [h[g[i]] for i in range(len(g))]  # apply g then h
def inv(g):
    r=[0]*len(g)
    for i,x in enumerate(g): r[x]=i
    return r
def transitive(gs,n):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==n
p=int(sys.argv[1]); a=int(sys.argv[2]); m=(p-1)//2; b=m-a; k=m//2
c0=[4]*k+[1]; c2=[2]*a+[1]*(p-2*a); c3=sorted([2]*b+[1]*(p-2*b),reverse=True)
N=int(sys.argv[3]); hits=0; trans=0
for t in range(N):
    g0=rand_in_class(p,c0); gi=rand_in_class(p,c0); g1=rand_in_class(p,c2)
    g3=inv(mul(mul(g0,gi),g1))
    if cyc_type(g3)==c3:
        hits+=1
        if transitive([g0,gi,g1,g3],p): trans+=1
print(p,a,b,"hits",hits,"transitive",trans,"of",N)
