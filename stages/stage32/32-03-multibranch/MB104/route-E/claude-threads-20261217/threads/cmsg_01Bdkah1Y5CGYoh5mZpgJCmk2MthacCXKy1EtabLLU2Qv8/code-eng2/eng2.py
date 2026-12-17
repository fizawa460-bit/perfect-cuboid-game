# Engel II Thm 7.14, n=2, N=4: normalized brackets <p_a(mu^r) p_b(mu^s)>/F(empty) mod prime
import sys
from functools import lru_cache
PR=int(sys.argv[1]) if len(sys.argv)>1 else (1<<61)-1
Q=int(sys.argv[2]) if len(sys.argv)>2 else 20
N=4
def inv(a): return pow(a%PR,PR-2,PR)
def fr(a,b): return a*inv(b)%PR
def br(r): r%=N; return r if r else N
# sparse Laurent-q series: dict (y,qdeg)->val
def smul(A,B):
    C={}
    for (y1,q1),v1 in A.items():
        for (y2,q2),v2 in B.items():
            qq=q1+q2
            if qq>Q: continue
            yy=y1+y2
            if abs(yy)>Q: continue
            k=(yy,qq); C[k]=(C.get(k,0)+v1*v2)%PR
    return C
def sadd(A,B,c=1):
    C=dict(A)
    for k,v in B.items(): C[k]=(C.get(k,0)+c*v)%PR
    return C
def sscale(A,c): return {k:v*c%PR for k,v in A.items()}
@lru_cache(None)
def g(r,j):  # d_w^j log theta_r(e^w) as Laurent series in y (|q|<|y|<1)
    r%=N; G={}
    a0=br(r); b0=br(-r)
    m=1
    while True:
        a=N*(m-1)+a0; b=N*(m-1)+b0
        if a>Q and b>Q: break
        for l in range(1,Q+1):
            if l*a<=Q: G[(l,l*a)]=(G.get((l,l*a),0)-pow(l,j-1,PR))%PR
            if l*b<=Q: G[(-l,l*b)]=(G.get((-l,l*b),0)-((-1)**j)*pow(l,j-1,PR))%PR
        m+=1
    if r==0:
        pass
        for l in range(1,Q+1): G[(l,0)]=(G.get((l,0),0)-pow(l,j-1,PR))%PR
    return G
FACT=[1,1,2,6,24,120,720]
def Mvals(C):
    return [ (C[(r-1)%N]-C[r]+(1 if r==0 else 0))*4-1 for r in range(N)]  # times 4
def single(ri,C,kmax):
    M4=Mvals(C)
    h={}
    for j in range(1,kmax+1):
        H={}
        for r in range(N):
            H=sadd(H,g(r,j),fr(M4[(ri-r)%N],4))
        h[j]=sscale(H,inv(FACT[j]))  # h_j * z^j/j!
    # exp(sum h_j z^j) up to z^kmax
    Phi={0:{(0,0):1}}
    # use recursion: Phi' = (sum j h_j z^{j-1}) Phi  => k Phi_k = sum_j j h_j Phi_{k-j}
    for k in range(1,kmax+1):
        acc={}
        for j in range(1,k+1):
            acc=sadd(acc,smul(h[j],Phi[k-j]),j)
        Phi[k]=sscale(acc,inv(k))
    return Phi
def pairser(r12,k1max,k2max):
    # Pair = exp(sum_{i,j>=1} z1^i (-z2)^j/(i!j!) f^{(i+j)}(u))
    T={}
    for i in range(1,k1max+1):
        for j in range(1,k2max+1):
            T[(i,j)]=sscale(g(r12,i+j),((-1)**j)*inv(FACT[i]*FACT[j]))
    P={(0,0):{(0,0):1}}
    # general exp truncated: P = sum_n (sum T)^n/n!
    cur={(0,0):{(0,0):1}}
    for n in range(1,k1max+1):
        new={}
        for (a,b),S in cur.items():
            for (i,j),t in T.items():
                if a+i<=k1max and b+j<=k2max:
                    key=(a+i,b+j); new[key]=sadd(new.get(key,{}),smul(S,t))
        cur={k:sscale(v,inv(n)) for k,v in new.items()}
        for k,v in cur.items(): P[k]=sadd(P.get(k,{}),v)
    return P
def qser(A):  # dict y-> qlist
    out={}
    for (y,q),v in A.items():
        out.setdefault(y,[0]*(Q+1)); out[y][q]=(out[y][q]+v)%PR
    return out
def qmul(a,b):
    c=[0]*(Q+1)
    for i,x in enumerate(a):
        if x:
            for j in range(Q+1-i):
                if b[j]: c[i+j]=(c[i+j]+x*b[j])%PR
    return c
# prefactor 1/theta0(e^z) = (1/z) sum_k P_k z^k, P_k q-series
def prefactor(kmax):
    # 1/(2 sinh(z/2)) = (1/z) * sum c_k z^k ; compute via series of z/(2sinh(z/2))
    # z/(2 sinh(z/2)) = 1 - z^2/24 + 7 z^4/5760 - ...
    base=[1,0,fr(-1,24),0,fr(7,5760),0,fr(-31,967680)]
    # exp( sum_{k even>=2} 2 z^k/k! * S_k(q) ), S_k = sum_{m,l} l^{k-1} q^{4ml}
    ex=[[0]*(Q+1) for _ in range(kmax+1)]; ex[0][0]=1
    lg=[[0]*(Q+1) for _ in range(kmax+1)]
    for k in range(2,kmax+1,2):
        for m in range(1,Q+1):
            for l in range(1,Q+1):
                if 4*m*l<=Q: lg[k][4*m*l]=(lg[k][4*m*l]+2*pow(l,k-1,PR)*inv(FACT[k]))%PR
    for k in range(1,kmax+1):
        acc=[0]*(Q+1)
        for j in range(1,k+1):
            t=qmul(lg[j],ex[k-j]); acc=[(x+j*y)%PR for x,y in zip(acc,t)]
        ex[k]=[x*inv(k)%PR for x in acc]
    out=[]
    for k in range(kmax+1):
        s=[0]*(Q+1)
        for i in range(k+1):
            if base[i]:
                s=[(x+base[i]*y)%PR for x,y in zip(s,ex[k-i])]
        out.append(s)
    return out
PF=prefactor(4)
def Fcoef(r,s,C,k1,k2):
    # coefficient [z1^k1 z2^k2] of F/F(empty)
    K1=k1+1;K2=k2+1
    P1=single(r,C,K1);P2=single(s,C,K2);Pa=pairser((r-s)%N,K1,K2)
    P1q={a:qser(v) for a,v in P1.items()};P2q={a:qser(v) for a,v in P2.items()};Paq={k:qser(v) for k,v in Pa.items()}
    def CT(a1,a2):
        tot=[0]*(Q+1)
        for b1 in range(0,a1+1):
            for b2 in range(0,a2+1):
                pk=(a1-b1,a2-b2)
                if pk not in Paq: continue
                A=P1q[b1];B=P2q[b2];Pp=Paq[pk]
                for c,pc in Pp.items():
                    if -c in A and c in B:
                        t=qmul(qmul(A[-c],B[c]),pc); tot=[(x+y)%PR for x,y in zip(tot,t)]
        return tot
    # F = (1/z1)(sum PF_i z1^i)(1/z2)(sum PF_j z2^j) CT ; coefficient z1^k1 z2^k2 needs CT_{a1,a2} with a1+i-1=k1
    tot=[0]*(Q+1)
    for i in range(0,k1+2):
        for j in range(0,k2+2):
            a1=k1+1-i;a2=k2+1-j
            if a1<0 or a2<0: continue
            t=qmul(qmul(PF[i],PF[j]),CT(a1,a2)); tot=[(x+y)%PR for x,y in zip(tot,t)]
    return tot
if __name__=='__main__':
    import pickle
    for name,C in (('empty',[0,0,0,0]),('one',[1,0,0,-1])):
        res={}
        for r in range(N):
            for s in range(N):
                res[(2,1,r,s)]=[x*2%PR for x in Fcoef(r,s,C,2,1)]
                res[(1,1,r,s)]=Fcoef(r,s,C,1,1)
                print(name,r,s,flush=True)
        pickle.dump(res,open('br_%s_%d_%d.pkl'%(name,PR,Q),'wb'))
