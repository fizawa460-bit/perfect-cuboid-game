# verify closed forms of LHS/RHS in Lemma S3e (D4 C2e, O C2e) against placement computation
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lemk_delta import check, isprime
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
    bad=0;n=0
    for T in Ts:
        AT=frozenset(g for g in group if preserves(g,T)); done=set()
        for S in ALLSUB:
            if S<=AT and gname(S)=='C2e':
                cc=conj_class(S,AT)
                if cc in done: continue
                done.add(cc)
                r,info=check(p,T,S,AT)
                if r is None: print('cannot',T,info); bad+=1; continue
                N,R=r; n+=1
                if gname(AT)=='D4':
                    a,c=T[0],T[2]
                    NN=p*p*FC(p,a)*FC(p,c)**2 if a>0 else None
                    RR=p*comb(c,a//2)*FC(p,c) if a%2==0 else 0
                else:
                    t=T[0]//2; cat=comb(4*t,2*t)//(2*t+1)
                    NN=p*p*cat**3; RR=p*cat*(comb(2*t,t)+2)
                if NN is not None and (N!=NN or R!=RR): bad+=1; print('mismatch',p,T,N,NN,R,RR,info)
    print(p,'C2e layers',n,'mismatch/cannot',bad,flush=True)
