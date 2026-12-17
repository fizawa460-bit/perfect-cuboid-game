import sys
from fractions import Fraction
argv=sys.argv
sys.argv=[argv[0],'1']
exec(open('orb.py').read().split("N=int(sys.argv[1])")[0])
N=int(argv[1]); kind=argv[2]  # '5', '33', '8'
def special(n):
    out=[]
    if kind=='5':
        if n>=5: out=[tuple(sorted((5,)+mu,reverse=True)) for mu in (types(n-5,[4,2,1]) if n>5 else [()])]
    elif kind=='33':
        if n>=6:
            out+= [tuple(sorted((3,3)+mu,reverse=True)) for mu in (types(n-6,[4,2,1]) if n>6 else [()])]
            out+= [tuple(sorted((6,)+mu,reverse=True)) for mu in (types(n-6,[4,2,1]) if n>6 else [()])]
    elif kind=='8':
        if n>=8: out=[tuple(sorted((8,)+mu,reverse=True)) for mu in (types(n-8,[4,2,1]) if n>8 else [()])]
    elif kind=='3':
        if n>=3: out=[tuple(sorted((3,)+mu,reverse=True)) for mu in (types(n-3,[4,2,1]) if n>3 else [()])]
    return out
def Hall(n,sp):
    if n==0: return Fraction(1)
    A2=types(n,[2,1]); A4=types(n,[4,2,1]); B=special(n) if sp else A4
    if sp and not B: return Fraction(0)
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
print(kind," ".join(f"{n}:{C[n]}" for n in range(1,N+1)),flush=True)
