import sys, itertools
def perm_from_cycles(cyc,N):
    p=list(range(N))
    for c in cyc:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
def involutions(N,k):  # k transpositions
    res=[]
    def rec(avail,cur,k):
        if k==0:
            p=list(range(N))
            for a,b in cur: p[a]=b;p[b]=a
            res.append(tuple(p)); return
        if len(avail)<2*k: return
        a=avail[0]
        # a fixed
        rec(avail[1:],cur,k)
        for b in avail[1:]:
            rec([x for x in avail[1:] if x!=b],cur+[(a,b)],k-1)
    rec(list(range(N)),[],k); return res
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))  # p after q
def inv(p):
    r=[0]*len(p)
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
def transitive(gens,N):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==N
nu=[int(x) for x in sys.argv[1:]];N=sum(nu);phi=N%2;t=len(nu)-2+phi
cyc=[];s=0
for k in nu: cyc.append(list(range(s,s+k)));s+=k
P=perm_from_cycles(cyc,N)
X=involutions(N,(N-phi)//2); Y=involutions(N,t)
Xs=set(X); cnt=0; cntall=0
# product convention: x1*y*x2 = P with composition (x1 after y after x2)? count both conventions
for x1 in X:
    for y in Y:
        x2=comp(inv(comp(x1,y)),P)  # x2 = (x1 y)^-1 P
        if x2 in Xs:
            cntall+=1
            if transitive([x1,y,x2],N): cnt+=1
print(nu,"t",t,"D_conn",cnt,"D_total",cntall)
