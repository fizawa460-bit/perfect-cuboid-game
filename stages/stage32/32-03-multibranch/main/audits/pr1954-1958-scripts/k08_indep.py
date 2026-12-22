# Independent check of K08: Cartier on basis P0 x^j dx / y^(p-2), curve y^(p-1)=f, F_p-rational points.
import random, itertools, sys
def pmul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def ppow(a,e,p):
    r=[1]
    while e:
        if e&1: r=pmul(r,a,p)
        a=pmul(a,a,p); e>>=1
    return r
def pdivexact(a,b,p):
    a=a[:]; db=len(b)-1; inv=pow(b[-1],p-2,p); q=[0]*(len(a)-db)
    for i in range(len(a)-1,db-1,-1):
        c=a[i]*inv%p; q[i-db]=c
        if c:
            for j in range(db+1): a[i-db+j]=(a[i-db+j]-c*b[j])%p
    assert all(x==0 for x in a[:db]), "not divisible"
    return q
def det(M,p):
    M=[r[:] for r in M]; n=len(M); d=1
    for c in range(n):
        piv=next((i for i in range(c,n) if M[i][c]),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d=d*M[c][c]%p; inv=pow(M[c][c],p-2,p)
        for i in range(c+1,n):
            f=M[i][c]*inv%p
            if f:
                for k in range(c,n): M[i][k]=(M[i][k]-f*M[c][k])%p
    return d%p
def cartier_det(p,afin,xs):
    f=[1];P0=[1]
    for a,x in zip(afin,xs):
        f=pmul(f,ppow([-x%p,1],a,p),p); P0=pmul(P0,ppow([-x%p,1],a-1,p),p)
    r=len(afin)+1; n=r-3; f2=ppow(pmul(f,f,p),p-1,p); fP0=pmul(f,P0,p)
    cols=[]
    for j in range(n):
        G=pmul(pmul(P0,[0]*j+[1],p),f2,p)
        E=[G[k*p+p-1] if k*p+p-1<len(G) else 0 for k in range((len(G))//p+1)]
        while len(E)>1 and E[-1]==0: E.pop()
        q=pdivexact(E,fP0,p) if any(E) else [0]
        q=q+[0]*(n-len(q)); assert len(q)<=n or all(v==0 for v in q[n:]), ("deg q too big",len(q))
        cols.append(q[:n])
    M=[[cols[j][i] for j in range(n)] for i in range(n)]
    return det(M,p)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 7)
for p in [11,13,17]:
  for r in [5,6]:
    good=0;tot=0
    for t in range(25):
      while True:
        cuts=sorted(random.sample(range(1,2*p-2),r-1)); parts=[cuts[0]]+[cuts[i+1]-cuts[i] for i in range(r-2)]+[2*p-2-cuts[-1]]
        if max(parts)<=p-1: break
      afin=parts[1:]  # parts[0] at infinity
      tot+=1
      for tr in range(60):
        xs=random.sample(range(p),r-1)
        if cartier_det(p,afin,xs): good+=1; break
    print(p,r,'types',tot,'with det!=0 config',good)
