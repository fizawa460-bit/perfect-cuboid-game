# F2 check: Gamma(4)/Gamma(8) = {I+4A : tr A = 0 mod 2}; parabolic generators of Gamma(4) at all cusps;
# the linear form phi(A)=a+b+c (A=[[a,b],[c,d]] mod 2) equals 1 on every cusp generator, is conj-invariant.
import itertools
def mul(X,Y,N): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
SL8=[((a,b),(c,d)) for a,b,c,d in itertools.product(range(8),repeat=4) if (a*d-b*c)%8==1]
T4=((1,4),(0,1))
def inv(X,N):
    (a,b),(c,d)=X; return ((d%N,(-b)%N),((-c)%N,a%N))
phi=lambda A:(A[0][0]+A[0][1]+A[1][0])%2
imgs=set(); ok=True
for g in SL8:
    M=mul(mul(g,T4,8),inv(g,8),8)
    A=(((M[0][0]-1)//4)%2,(M[0][1]//4)%2),((M[1][0]//4)%2,((M[1][1]-1)//4)%2)
    imgs.add(A); ok&= phi(A)==1
print("cusp-generator images mod 8 (A):",sorted(imgs)," phi=1 on all:",ok)
# conj invariance of phi on Gamma(4)/Gamma(8)
G4=[A for A in itertools.product(range(2),repeat=4) if (A[0]+A[3])%2==0]
inv_ok=True
for g in SL8:
    for a,b,c,d in G4:
        M=((1+4*a,4*b),(4*c,1+4*d)); C=mul(mul(g,M,8),inv(g,8),8)
        A2=(((C[0][0]-1)//4)%2,(C[0][1]//4)%2),((C[1][0]//4)%2,((C[1][1]-1)//4)%2)
        inv_ok&= phi(A2)==phi(((a,b),(c,d)))
print("phi conjugation-invariant (Gamma_H normal in SL2(Z)):",inv_ok)
print("index of Gamma_H in PSL2(Z) = 24*2 =",48,"; genus = 1+48/12-6/2 =",1+48//12-3)
