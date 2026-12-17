import sys
from functools import lru_cache
from math import comb, factorial
sys.setrecursionlimit(10000)
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def beta(lam,L): lam=list(lam)+[0]*(L-len(lam)); return [lam[i]+(L-1-i) for i in range(L)]
def frombeta(B):
    B=sorted(B,reverse=True);L=len(B)
    return tuple(x for x in (B[i]-(L-1-i) for i in range(L)) if x>0)
@lru_cache(None)
def dsign(lam,d):
    L=len(lam);L+=(-L)%d;B=set(beta(lam,L));s=1
    while True:
        for b in sorted(B):
            if b-d>=0 and (b-d) not in B:
                if sum(1 for c in B if b-d<c<b)%2: s=-s
                B.remove(b);B.add(b-d);break
        else: break
    return s
@lru_cache(None)
def quot(lam,d):
    L=len(lam);L+=(-L)%d;L=max(L,d);B=beta(lam,L)
    run=[[b//d for b in B if b%d==r] for r in range(d)]
    q=tuple(frombeta(x) for x in run)
    core=frombeta([r+d*i for r in range(d) for i in range(len(run[r]))])
    return core,q
def fromquot(core,qs,d):
    L=len(core)+d*max([len(q) for q in qs]+[0])+d;L+=(-L)%d
    B0=beta(core,L);cnt=[sum(1 for b in B0 if b%d==r) for r in range(d)]
    B=[]
    for r in range(d):
        q=qs[r];assert len(q)<=cnt[r]
        B+= [r+d*x for x in beta(q,cnt[r])]
    return frombeta(B)
@lru_cache(None)
def fdim(lam):
    n=sum(lam)
    if n==0: return 1
    conj=[sum(1 for x in lam if x>j) for j in range(lam[0])]
    h=1
    for i,r in enumerate(lam):
        for j in range(r): h*=r-j+conj[j]-i-1
    return factorial(n)//h
def content(lam): return sum(j-i for i,r in enumerate(lam) for j in range(r))
@lru_cache(None)
def chiq(nu,al,be):  # chi^nu at (2^al,1^be)
    w=sum(nu); assert w==2*al+be
    if w==0: return 1
    if al==0: return fdim(nu)
    if al==1: return fdim(nu)*content(nu)//comb(w,2)
    if be==0:
        core,(q0,q1)=quot(nu,2)
        if core: return 0
        return dsign(nu,2)*comb(al,sum(q0))*fdim(q0)*fdim(q1)
    t=0
    for i in range(len(nu)):
        if i==len(nu)-1 or nu[i]>nu[i+1]:
            nn=list(nu);nn[i]-=1;nn=tuple(x for x in nn if x)
            t+=chiq(nn,al,be-1)
    return t
def chibig(l0,l1,eps,cls):
    n4,n2,n1=cls;a=sum(l0);t=0
    for a1 in range(0,n4+1):
        b1=a-2*a1
        if b1<0 or b1>n2: continue
        a2=n4-a1;b2=n2-b1
        if 2*a2+b2!=sum(l1): continue
        t+=comb(n4,a1)*comb(n2,b1)*chiq(l0,a1,b1)*chiq(l1,a2,b2)
    return eps*t
def multiparts(j,k):
    if k==1:
        for p in parts(j): yield (p,)
        return
    for a in range(j+1):
        for p in parts(a):
            for r in multiparts(j-a,k-1): yield (p,)+r
@lru_cache(None)
def lamlist(n,g):
    assert (n-g)%4==0; j=(n-g)//4;core=(1,) if g else ();out=[]
    for m0,m1,m2,m3 in multiparts(j,4):
        l0=fromquot((),(m0,m1),2);l1=fromquot((),(m2,m3),2)
        lam=fromquot(core,(l0,l1),2)
        out.append((l0,l1,dsign(lam,2),fdim(lam)))
    return out
def csize(n,c):
    n4,n2,n1=c;return factorial(n)//(4**n4*factorial(n4)*2**n2*factorial(n2)*factorial(n1))
@lru_cache(None)
def Ndis(n,cls):
    if n==0: return 1
    g=cls[0][2];F=factorial(n);S=0
    for l0,l1,eps,f in lamlist(n,g):
        p=1
        for c in cls:
            v=chibig(l0,l1,eps,c)
            if v==0: p=0;break
            p*=v
        if p: S+=p*(F//f)
    t=1
    for c in cls: t*=csize(n,c)
    r=S*t;assert r%(F*F)==0;return r//(F*F)
def subs(c):
    n4,n2,n1=c
    for i4 in range(n4+1):
        for i2 in range(n2+1):
            for i1 in range(n1+1): yield (i4,i2,i1),(n4-i4,n2-i2,n1-i1)
def sz(c): return 4*c[0]+2*c[1]+c[2]
@lru_cache(None)
def Ncon(n,cls):
    t=Ndis(n,cls)
    X,Y,Z=cls
    for xa,xb in subs(X):
        a=sz(xa)
        if a==0 or a==n: continue
        for ya,yb in subs(Y):
            if sz(ya)!=a: continue
            for za,zb in subs(Z):
                if sz(za)!=a: continue
                if not (xa[2]==ya[2]==za[2]): continue
                t-=comb(n-1,a-1)*Ncon(a,(xa,ya,za))*Ndis(n-a,(xb,yb,zb))
    return t
def nV(n,a):
    m=(n-1)//2;r=m-a
    X=(m//2,0,1);Y=(a//2,m-a,1);Z=(r//2,m-r,1)
    v=Ncon(n,(X,Y,Z));F=factorial(n);assert v%F==0;return v//F
if __name__=='__main__':
    a=int(sys.argv[1])
    for n in map(int,sys.argv[2:]):
        print(n,a,nV(n,a),flush=True)
