import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equiv import check, isprime
from place import placements
from symfix import ALLSUB, preserves, conj_class
from octa import group
from symclass import gname
from math import comb, factorial
def FC(p,k): return factorial(p-k-1)//(factorial(k)*factorial(p-2*k))
for p in range(11,int(sys.argv[1])+1):
    if not isprime(p): continue
    m=(p-1)//2; Ts=[]
    if p%3==1: Ts.append(((p-1)//3,)*6)
    for c in range(1,m):
        a=p-1-2*c
        if 0<=a<=m and a!=c: Ts.append((a,a,c,c,c,c))
    n=0; bad=0
    for T in Ts:
        AT=frozenset(g for g in group if preserves(g,T)); done=set()
        for S in ALLSUB:
            if not(S<=AT and gname(S) in ('C2v','C3')): continue
            cc=conj_class(S,AT)
            if cc in done: continue
            done.add(cc)
            if not placements(p,T,S): continue
            over=[K for K in ALLSUB if K<=AT and K>S]
            if not any(gname(K) in ('V4nn','D3') for K in over): continue
            r,info=check(p,T,S,AT); n+=1
            L,sub=r
            if gname(AT)=='D4':
                a,c=T[0],T[2]; A=comb(c,a//2); C=FC(p,c)
                rA=comb((c-a//2)//2+a//4,a//4) if (a%4==0 and (p-1-2*a)%4==0) else 0
                rC=comb((p-c-1)//2,c//2) if c%2==0 else 0
                LL=p*C*C*A*A; SS=p*A*C+rA*rA*C+A*rC*rC
                ok=(a%2==0)
            else:
                t=T[0]//2; cat=comb(4*t,2*t)//(2*t+1); X=comb(2*t,t); Y=comb(t,t//2) if t%2==0 else 0
                if gname(S)=='C2v': LL=p*cat*cat*X*X; SS=p*X*cat+X**3+cat*Y*Y
                else: LL=p*cat*cat; SS=p*cat+X
                ok=True
            if not ok or L!=LL or sub!=SS: bad+=1; print('mismatch',p,T,gname(S),L,LL,sub,SS,info)
    print(p,'layers',n,'mismatch',bad,flush=True)
