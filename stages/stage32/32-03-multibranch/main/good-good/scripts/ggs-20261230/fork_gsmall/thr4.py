# Theorem G++ (Abel-summed count). See fork_gsmall.md.
import numpy as np
R=4200
j=np.arange(R,dtype=np.int64)
Qj=(j+1)*(j+2)//2
def Lvec(extra):
    L=Qj.copy()
    if extra:
        L[1]=max(L[1],7); L[2:]=np.maximum(L[2:],16)
    return L
def closes_table(a,k,extra=True,abel=True,Nmax=2100):
    L=Lvec(extra); S=np.concatenate([[0],np.cumsum(L)[:-1]])  # S[r]=sum_{j<r}L(j)
    res={}
    for N in range(1,Nmax+1):
        r=j[:(N-1)//a+1]           # a r < N
        val=L[r]*(N-a*r)+(a*S[r] if abel else 0)
        ok=val>k*N*N
        res[N]=int(r[ok][0]) if ok.any() else None
    return res
if __name__=='__main__':
    cov={4,8,12,16}
    T={}
    for a in (1,2):
        for k in range(1,13):
            T[(a,k)]=closes_table(a,k)
    G={}
    for a in (1,2):
        for k in range(1,13):
            G[(a,k)]=closes_table(a,k,extra=False,abel=False)
    print('# rows 3/4 (Lemma C: one orbit, a=1, N=2n+5): open n (4|n, n not in 4,8,12,16)')
    for k in range(1,13):
        bad=[n for n in range(4,1001,4) if n not in cov and T[(1,k)][2*n+5] is None]
        old=[n for n in range(4,1001,4) if n not in cov and G[(1,k)][2*n+5] is None]
        print('row34 k=%2d G++ open:'%k,bad,'| G+ open:',old)
    print('# rows 5/6: one orbit (a=2,N=2n+6) or largest one-u-one-w piece (a=1, N_j in [n+3,2n+5])')
    for k in range(1,13):
        bad=[];old=[]
        for n in range(4,1001,4):
            if n in cov: continue
            c1=T[(2,k)][2*n+6] is not None
            c2=all(T[(1,k)][Nj] is not None for Nj in range(n+3,2*n+6))
            if not(c1 and c2): bad.append((n,('' if c1 else '1orb')+('' if c2 else '2orb')))
            o1=G[(2,k)][2*n+6] is not None
            if not o1: old.append(n)
        print('row56 k=%2d G++ open:'%k,bad,'| G+ (one orbit) open:',old)
    print('# witnesses')
    print('row34 k=4 n=20 N=45 r=',T[(1,4)][45])
    for n in range(20,48,4): print('row56 k=2 n=%d one-orbit r='%n,T[(2,2)][2*n+6],' piece min over N_j r:',[T[(1,2)][Nj] for Nj in (n+3,2*n+5)])
