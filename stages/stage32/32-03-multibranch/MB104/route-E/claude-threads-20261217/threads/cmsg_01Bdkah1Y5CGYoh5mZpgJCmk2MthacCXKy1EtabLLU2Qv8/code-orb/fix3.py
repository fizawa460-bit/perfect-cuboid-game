import sys
from fractions import Fraction
sys.argv=[sys.argv[0],'1']+sys.argv[1:]
exec(open('orb.py').read().split("N=int(sys.argv[1])")[0])
N=int(sys.argv[2])
def types3(n):
    # cycle types with exactly one 3-cycle, other parts in {1,2,4}
    if n<3: return []
    return [tuple(sorted((3,)+mu,reverse=True)) for mu in types(n-3,[4,2,1])] if n>3 else [(3,)]
def Hall(n,with3):
    if n==0: return Fraction(1)
    A2=types(n,[2,1]); A4=types(n,[4,2,1]); B=types3(n) if with3 else A4
    if with3 and not B: return Fraction(0)
    tot=Fraction(0)
    for lam in partitions(n):
        dim=mn(lam,tuple([1]*n))
        A=sum(csize(n,mu)*mn(lam,mu) for mu in A2)
        Bs=sum(csize(n,mu)*mn(lam,mu) for mu in B)
        C=sum(csize(n,mu)*mn(lam,mu) for mu in A4)
        tot+=Fraction(A*Bs*C,dim)
    return tot/factorial(n)/factorial(n)
U=[Hall(n,False) for n in range(N+1)]
H=[Hall(n,True) for n in range(N+1)]
C=[Fraction(0)]*(N+1)
for n in range(1,N+1): C[n]=H[n]-sum(U[k]*C[n-k] for k in range(1,n))
sg=lambda n:sum(e for e in range(1,n+1) if n%e==0)
for n in range(3,N+1): print(n,C[n],"sig/4",Fraction(sg(n),4),flush=True)
