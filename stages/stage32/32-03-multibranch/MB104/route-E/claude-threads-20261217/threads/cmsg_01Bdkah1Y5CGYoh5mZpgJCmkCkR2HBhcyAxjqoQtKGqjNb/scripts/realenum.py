import sys
from base import comp,ctype,trans
def canon(gens):
    n=len(gens[0]);best=None
    for s in range(n):
        lab={s:0};order=[s];k=0
        while k<len(order):
            x=order[k];k+=1
            for g in gens:
                y=g[x]
                if y not in lab: lab[y]=len(order);order.append(y)
        if len(order)<n: return None
        rel=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in gens)
        if best is None or rel<best: best=rel
    return best
def T(n,a): m=(n-1)//2; return tuple(sorted([4]*(a//2)+[2]*(m-a)+[1],reverse=True))
def base01(n,k,l,j):
    s0=list(range(n));s1=list(range(n));v=1
    def e(s,x,y): s[x]=y;s[y]=x
    for _ in range(k): e(s0,v,v+1);e(s1,v+1,v+2);e(s0,v+2,v+3);v+=4
    for _ in range(l): e(s1,v,v+1);e(s0,v+1,v+2);e(s1,v+2,v+3);v+=4
    for _ in range(j):
        c=list(range(v,v+8))
        for t in range(8): e(s0 if t%2==0 else s1,c[t],c[(t+1)%8])
        v+=8
    assert v==n
    return s0,s1
def chainok(P,x,maxL):
    # follow partial perm P from x forward; return False if bad
    L=1;y=P[x]
    while y is not None and y!=x:
        L+=1
        if L>maxL: return False
        y=P[y]
    if y==x: return L in (1,2,4)
    # open chain: also extend backward
    return True
def enum(n,a):
    m=(n-1)//2;r=m-a;TA=T(n,a);TR=T(n,r)
    res={}
    for j in range(m//4+1):
        for k in range(m//2-2*j+1):
            l=m//2-2*j-k
            s0,s1=base01(n,k,l,j)
            s2=[None]*n
            B=[None]*n;C=[None]*n  # B=s1∘s2? use comp convention: B(x)=s1[s2[x]] as perm composition s1 after s2
            Binv=[None]*n;Cinv=[None]*n
            def setv(x,y):
                s2[x]=y;s2[y]=x
                for u,w in ((x,y),(y,x)):
                    B[u]=s1[w];Binv[s1[w]]=u
                    C[w]=s2[s0[w]] if s2[s0[w]] is not None else None
                # recompute C entries affected: C(z)=s2(s0(z)) defined when s2[s0[z]] set
                for u in (x,y):
                    z=s0[u];C[z]=s2[u]
            def unset(x,y):
                for u in (x,y):
                    B[u]=None
                for u in (x,y):
                    C[s0[u]]=None
                s2[x]=None;s2[y]=None
            def ok(x,y):
                for P in (B,C):
                    for u in (x,y):
                        # backward length + forward
                        if not chk(P,u): return False
                return True
            def chk(P,u):
                # find start of chain through u
                L=1;y=P[u]
                while y is not None and y!=u:
                    L+=1
                    if L>4: return False
                    y=P[y]
                if y==u: return L in (1,2,4)
                # forward open of length L from u; go backward
                Q={}
                cnt=L;z=u
                # backward via search
                while True:
                    pre=None
                    for t in range(n):
                        if P[t]==z: pre=t;break
                    if pre is None: break
                    cnt+=1;z=pre
                    if cnt>4: return False
                return True
            def rec(x):
                while x<n and s2[x] is not None: x+=1
                if x==n:
                    Bp=comp(s1,s2);Cp=comp(s2,s0)
                    if ctype(Bp)==TA and ctype(Cp)==TR:
                        key=canon([s0,s1,s2])
                        if key is not None: res[key]=1
                    return
                for y in [x]+[y for y in range(x+1,n) if s2[y] is None]:
                    setv(x,y)
                    if ok(x,y): rec(x+1)
                    unset(x,y)
            rec(0)
    return len(res)
if __name__=="__main__":
    n=int(sys.argv[1])
    for a in range(0,(n-1)//2+1,2):
        print(n,a,(n-1)//2-a,enum(n,a),flush=True)
