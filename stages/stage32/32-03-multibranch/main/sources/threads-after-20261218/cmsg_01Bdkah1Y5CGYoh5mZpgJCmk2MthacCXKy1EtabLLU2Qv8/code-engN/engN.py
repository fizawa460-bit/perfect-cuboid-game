# Engel II n-point function, general N, mod prime. F(z)/F(0)-style normalized brackets <prod p_{k_i}(nu^{r_i})>
import sys
from functools import lru_cache
from itertools import product
class Eng:
    def __init__(s,N,PR,Q,C):
        s.N=N;s.PR=PR;s.Q=Q;s.C=C
        s.FACT=[1,1,2,6,24,120,720,5040]
        s.PF=s.prefactor(5)
        s._g={};s._single={};s._pair={}
    def inv(s,a): return pow(a%s.PR,s.PR-2,s.PR)
    def fr(s,a,b): return a*s.inv(b)%s.PR
    def br(s,r): r%=s.N; return r if r else s.N
    def smul(s,A,B):
        C={};Q=s.Q;PR=s.PR
        for (y1,q1),v1 in A.items():
            for (y2,q2),v2 in B.items():
                qq=q1+q2
                if qq>Q: continue
                yy=y1+y2
                if abs(yy)>Q: continue
                k=(yy,qq);C[k]=(C.get(k,0)+v1*v2)%PR
        return C
    def sadd(s,A,B,c=1):
        C=dict(A)
        for k,v in B.items(): C[k]=(C.get(k,0)+c*v)%s.PR
        return C
    def sscale(s,A,c): return {k:v*c%s.PR for k,v in A.items()}
    def g(s,r,j):
        key=(r%s.N,j)
        if key in s._g: return s._g[key]
        N=s.N;Q=s.Q;PR=s.PR;r%=N;G={}
        a0=s.br(r);b0=s.br(-r);m=1
        while True:
            a=N*(m-1)+a0;b=N*(m-1)+b0
            if a>Q and b>Q: break
            for l in range(1,Q+1):
                if l*a<=Q: G[(l,l*a)]=(G.get((l,l*a),0)-pow(l,j-1,PR))%PR
                if l*b<=Q: G[(-l,l*b)]=(G.get((-l,l*b),0)-((-1)**j)*pow(l,j-1,PR))%PR
            m+=1
        if r==0:
            for l in range(1,Q+1): G[(l,0)]=(G.get((l,0),0)-pow(l,j-1,PR))%PR
        s._g[key]=G;return G
    def single(s,ri,kmax):
        key=(ri,kmax)
        if key in s._single: return s._single[key]
        N=s.N;C=s.C
        M=[ (C[(r-1)%N]-C[r]+(1 if r==0 else 0))*N-1 for r in range(N)]
        h={}
        for j in range(1,kmax+1):
            H={}
            for r in range(N): H=s.sadd(H,s.g(r,j),s.fr(M[(ri-r)%N],N))
            h[j]=s.sscale(H,s.inv(s.FACT[j]))
        Phi={0:{(0,0):1}}
        for k in range(1,kmax+1):
            acc={}
            for j in range(1,k+1): acc=s.sadd(acc,s.smul(h[j],Phi[k-j]),j)
            Phi[k]=s.sscale(acc,s.inv(k))
        s._single[key]=Phi;return Phi
    def pair(s,r12,k1,k2):
        key=(r12%s.N,k1,k2)
        if key in s._pair: return s._pair[key]
        T={}
        for i in range(1,k1+1):
            for j in range(1,k2+1):
                T[(i,j)]=s.sscale(s.g(r12,i+j),((-1)**j)*s.inv(s.FACT[i]*s.FACT[j]))
        P={(0,0):{(0,0):1}};cur={(0,0):{(0,0):1}}
        for n in range(1,min(k1,k2)+1):
            new={}
            for (a,b),S in cur.items():
                for (i,j),t in T.items():
                    if a+i<=k1 and b+j<=k2:
                        kk=(a+i,b+j);new[kk]=s.sadd(new.get(kk,{}),s.smul(S,t))
            cur={k:s.sscale(v,s.inv(n)) for k,v in new.items()}
            for k,v in cur.items(): P[k]=s.sadd(P.get(k,{}),v)
        s._pair[key]=P;return P
    def prefactor(s,kmax):
        PR=s.PR;Q=s.Q;N=s.N
        base=[1,0,s.fr(-1,24),0,s.fr(7,5760),0,s.fr(-31,967680)]
        ex=[[0]*(Q+1) for _ in range(kmax+1)];ex[0][0]=1
        lg=[[0]*(Q+1) for _ in range(kmax+1)]
        for k in range(2,kmax+1,2):
            for m in range(1,Q+1):
                for l in range(1,Q+1):
                    if N*m*l<=Q: lg[k][N*m*l]=(lg[k][N*m*l]+2*pow(l,k-1,PR)*s.inv(s.FACT[k]))%PR
        for k in range(1,kmax+1):
            acc=[0]*(Q+1)
            for j in range(1,k+1):
                t=s.qmul(lg[j],ex[k-j]);acc=[(x+j*y)%PR for x,y in zip(acc,t)]
            ex[k]=[x*s.inv(k)%PR for x in acc]
        out=[]
        for k in range(kmax+1):
            v=[0]*(Q+1)
            for i in range(k+1):
                if base[i]: v=[(x+base[i]*y)%PR for x,y in zip(v,ex[k-i])]
            out.append(v)
        return out
    def qmul(s,a,b):
        Q=s.Q;PR=s.PR;c=[0]*(Q+1)
        for i,x in enumerate(a):
            if x:
                for j in range(Q+1-i):
                    if b[j]: c[i+j]=(c[i+j]+x*b[j])%PR
        return c
    def qser(s,A):
        out={}
        for (y,q),v in A.items():
            out.setdefault(y,[0]*(s.Q+1));out[y][q]=(out[y][q]+v)%s.PR
        return out
    def CT(s,rs,t):
        # coefficient [prod z_i^{t_i}] of CT_y prod S_i(y_i) prod P_ij(y_i/y_j)
        n=len(rs);Q=s.Q;PR=s.PR
        edges=[(i,j) for i in range(n) for j in range(i+1,n)]
        Sq=[{b:s.qser(v) for b,v in s.single(rs[i],t[i]).items()} for i in range(n)]
        Pq={e:{k:s.qser(v) for k,v in s.pair(rs[e[0]]-rs[e[1]],t[e[0]],t[e[1]]).items()} for e in edges}
        tot=[0]*(Q+1)
        opts=[ [k for k in Pq[e].keys()] for e in edges]
        for choice in product(*opts):
            use=[0]*n
            for e,(u,v) in zip(edges,choice): use[e[0]]+=u;use[e[1]]+=v
            if any(use[i]>t[i] for i in range(n)): continue
            b=[t[i]-use[i] for i in range(n)]
            act=[(e,Pq[e][c]) for e,c in zip(edges,choice) if c!=(0,0)]
            # sum over exponents of active edges
            def rec(k,net,ser):
                nonlocal tot
                if k==len(act):
                    acc=ser
                    for i in range(n):
                        A=Sq[i][b[i]].get(-net[i])
                        if A is None: return
                        acc=s.qmul(acc,A)
                    tot=[(x+y)%PR for x,y in zip(tot,acc)];return
                (i,j),P=act[k]
                for c,pc in P.items():
                    nn=list(net);nn[i]+=c;nn[j]-=c
                    rec(k+1,nn,s.qmul(ser,pc))
            one=[1]+[0]*Q
            rec(0,[0]*n,one)
        return tot
    def coef(s,rs,K):
        # [prod z_i^{K_i}] of prod (PF(z_i)/z_i) * CT  ;  times prod K_i! gives <prod p_{K_i}>
        n=len(rs);Q=s.Q;PR=s.PR;tot=[0]*(Q+1)
        for a in product(*[range(k+2) for k in K]):
            t=[K[i]+1-a[i] for i in range(n)]
            ct=s.CT(rs,t)
            pf=[1]+[0]*Q
            for i in range(n): pf=s.qmul(pf,s.PF[a[i]])
            tot=[(x+y)%PR for x,y in zip(tot,s.qmul(pf,ct))]
        m=1
        for k in K: m=m*s.FACT[k]%PR
        return [x*m%PR for x in tot]
