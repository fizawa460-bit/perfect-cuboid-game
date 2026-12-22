from rr import *
import sys
from fractions import Fraction as Fr
f1=sys.argv[1] if len(sys.argv)>1 else 't42.txt'; f0=sys.argv[2] if len(sys.argv)>2 else 'e42.txt'
P_=int(sys.argv[3]) if len(sys.argv)>3 else P
import rr as R; R.P=P_
D1=load(f1);D0=load(f0);NN=min(len(D1),len(D0))
def fr(x): return x.numerator*pow(x.denominator,P_-2,P_)%P_
# polynomial in (a,b,c0,c1) as dict mono->Fraction
def pmul(A,B):
    C={}
    for (i,j,k,l),x in A.items():
        for (i2,j2,k2,l2),y in B.items():
            m=(i+i2,j+j2,k+k2,l+l2);C[m]=C.get(m,0)+x*y
    return {m:v for m,v in C.items() if v}
fT={(0,0,1,0):Fr(2),(0,0,0,1):Fr(2)}
fR3={(1,0,0,0):Fr(1,3),(0,1,0,0):Fr(-1,3)}
fR5={(2,0,0,0):Fr(1,10),(1,1,0,0):Fr(-1,5),(0,2,0,0):Fr(1,10),(1,0,0,0):Fr(-1,10),(0,1,0,0):Fr(-1,10),(0,0,1,0):Fr(-2,15),(0,0,0,1):Fr(2,15)}
fR2={(0,1,0,0):Fr(1),(1,0,0,0):Fr(-1)}
fR4={(2,0,0,0):Fr(-1,6),(1,1,0,0):Fr(1,3),(0,2,0,0):Fr(-1,6),(1,0,0,0):Fr(1,6),(0,1,0,0):Fr(1,6),(0,0,1,0):Fr(-2,3),(0,0,0,1):Fr(2,3)}
one={(0,0,0,0):Fr(1)}
def S(D,poly):
    return [sum(D[n][mons.index(m)]*fr(c) for m,c in poly.items())%P_ for n in range(NN)]
def smul(a,b):
    c=[0]*NN
    for i,x in enumerate(a):
        if x:
            for j in range(NN-i): c[i+j]=(c[i+j]+x*b[j])%P_
    return c
def sdiv(num,den):
    inv0=pow(den[0],P_-2,P_);out=[]
    for k in range(NN):
        out.append((num[k]-sum(den[j]*out[k-j] for j in range(1,k+1)))*inv0%P_)
    return out
def sub(a,b,c=1): return [(x-c*y)%P_ for x,y in zip(a,b)]
U=S(D0,one)
Z1=S(D1,one)
def sig(n,k): return sum(e**k for e in range(1,n+1) if n%e==0)
Fq=[sig(2*n+1,1)%P_ for n in range(NN)]
# check U = prod (1-q^n)^{-1/2}: qD log U = (1/2) sum sigma(n) q^n
DU=[n*U[n]%P_ for n in range(NN)];Lg=sdiv(DU,U)
print('U ok',all(Lg[n]==fr(Fr(sig(n,1),2)) for n in range(1,NN)))
print('Z1=F*U ok',sdiv(Z1,U)==Fq)
N_R5TT=sdiv(S(D1,pmul(fR5,pmul(fT,fT))),U)
N_R3T=sdiv(S(D1,pmul(fR3,fT)),U)
N_TT=sdiv(S(D1,pmul(fT,fT)),U)
E210=sdiv(S(D0,pmul(fR2,fT)),U)
E011=sdiv(S(D0,pmul(fT,fT)),U)
E400=sdiv(S(D0,fR4),U)
N0_R4TT=sdiv(S(D0,pmul(fR4,pmul(fT,fT))),U)
O310=sub(N_R3T,smul(Fq,E210))
O111=sub(N_TT,smul(Fq,E011))
salt=sub(sub(sub(N_R5TT,smul(O310,E210),2),smul(Fq,N0_R4TT)),smul(O111,E400))
import pickle
pickle.dump(dict(salt=salt,O310=O310,O111=O111,E210=E210,E011=E011,E400=E400,N0=N0_R4TT,NR5=N_R5TT),open('pieces_%d.pkl'%P_,'wb'))
alt={int(l.split()[0]):int(l.split()[1]) for l in (l for l in open('/home/user/w11/a2/alt2f.txt') if l.strip())}
ok=[(2*n+1, salt[n]==alt[2*n+1]%P_) for n in range(NN) if 2*n+1 in alt]
print('salt vs direct',ok)
print('E pieces small n',[[str(rr(x)) for x in s[:6]] for s in (E210,E011,E400,O310,O111)])
