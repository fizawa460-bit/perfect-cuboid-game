import sys
from functools import lru_cache
from math import comb, factorial
from fast import parts, beta, frombeta, quot, fromquot, fdim, content, chiq, csize, subs, sz
def fdim_nc(lam):
    n=sum(lam)
    conj=[sum(1 for x in lam if x>j) for j in range(lam[0])]
    h=1
    for i,r in enumerate(lam):
        for j in range(r): h*=r-j+conj[j]-i-1
    return factorial(n)//h
def dsign2(lam):
    L=len(lam);L+=L%2;B=set(beta(lam,L));s=1
    for b0 in sorted(B):
        b=b0
        while b>=2 and (b-2) not in B:
            if (b-1) in B: s=-s
            B.remove(b);b-=2;B.add(b)
    return s
@lru_cache(None)
def Elist(s):  # partitions of s with empty 2-core
    out=[]
    for a in range(s//2+1):
        for p in parts(a):
            for q in parts(s//2-a):
                out.append(fromquot((),(p,q),2))
    return out
def chib(l0,l1,eps,cls):
    n4,n2,n1=cls;a=sum(l0);t=0;s1=sum(l1)
    for a1 in range(0,n4+1):
        b1=a-2*a1
        if b1<0 or b1>n2: continue
        a2=n4-a1;b2=n2-b1
        if 2*a2+b2!=s1: continue
        t+=comb(n4,a1)*comb(n2,b1)*chiq(l0,a1,b1)*chiq(l1,a2,b2)
    return eps*t
REQ={}
def Ndis_req(n,cls):
    if n==0: return
    REQ.setdefault((n,cls[0][2]),set()).add(cls)
VAL={}
def compute(n,g,tuples):
    tuples=list(tuples);F=factorial(n);S=[0]*len(tuples);core=(1,) if g else ()
    w=(n-g)//2
    for s0 in range(0,w+1,2):
        L0=Elist(s0);L1=Elist(w-s0)
        for l0 in L0:
            for l1 in L1:
                cv={}
                ok=False;prods=[]
                for cls in tuples:
                    p=1
                    for c in cls:
                        if c not in cv: cv[c]=chib(l0,l1,1,c)
                        v=cv[c]
                        if v==0: p=0;break
                        p*=v
                    prods.append(p)
                    if p: ok=True
                if not ok: continue
                lam=fromquot(core,(l0,l1),2)
                eps=dsign2(lam);Ff=F//fdim_nc(lam)
                for i,p in enumerate(prods):
                    if p: S[i]+=eps*p*Ff
    for i,cls in enumerate(tuples):
        t=1
        for c in cls: t*=csize(n,c)
        r=S[i]*t;assert r%(F*F)==0;VAL[(n,cls)]=r//(F*F)
def Ndis(n,cls):
    if n==0: return 1
    return VAL[(n,cls)]
def walk(n,cls,mode,memo):
    if (n,cls) in memo: return memo[(n,cls)]
    if mode==0: Ndis_req(n,cls)
    t=Ndis(n,cls) if mode else 0
    X,Y,Z=cls
    for xa,xb in subs(X):
        a=sz(xa)
        if a==0 or a==n: continue
        for ya,yb in subs(Y):
            if sz(ya)!=a: continue
            for za,zb in subs(Z):
                if sz(za)!=a or not (xa[2]==ya[2]==za[2]): continue
                B=(xb,yb,zb)
                if mode==0: Ndis_req(n-a,B); walk(a,(xa,ya,za),0,memo)
                else: t-=comb(n-1,a-1)*walk(a,(xa,ya,za),1,memo)*Ndis(n-a,B)
    memo[(n,cls)]=t;return t
def nV(n,a):
    m=(n-1)//2;r=m-a
    cls=((m//2,0,1),(a//2,m-a,1),(r//2,m-r,1))
    REQ.clear();walk(n,cls,0,{})
    for (nn,g),tups in sorted(REQ.items()): compute(nn,g,tups)
    v=walk(n,cls,1,{});F=factorial(n);assert v%F==0;return v//F
if __name__=='__main__':
    a=int(sys.argv[1])
    for n in map(int,sys.argv[2:]): print(n,a,nV(n,a),flush=True)
