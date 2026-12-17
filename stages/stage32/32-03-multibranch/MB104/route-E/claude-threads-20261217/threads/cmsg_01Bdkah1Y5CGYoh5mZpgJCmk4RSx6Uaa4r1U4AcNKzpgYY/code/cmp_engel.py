import pickle,sys
sys.path.insert(0,'theirs')
from fractions import Fraction as Fr
exec(open('analyze.py').read().split("allok=True")[0])  # loads R,J,X,helpers
c3=pickle.load(open('theirs/pred_(3,)_100.pkl','rb')); c2=pickle.load(open('theirs/pred_(2,)_100.pkl','rb'))
for k,p in enumerate(PR):
    i4=inv(4,p)
    U=[0]*(X+1);P=[0]*(X+1);B=[0]*(X+1)
    for j in range(J+1):
        U[4*j]=R[('U',j)][k]; P[4*j+3]=(R[('P3',j)][k]+R[('P111',j)][k])*i4%p
        if 4*j+2<=X: B[4*j+2]=(R[('B2',j)][k]+R[('B11',j)][k])*i4%p
    def div(a,b):
        r=[0]*(X+1); ib=inv(b[0],p)
        for i in range(X+1): r[i]=(a[i]-sum(r[i-t]*b[t] for t in range(1,i+1) if b[t]))*ib%p
        return r
    PU=div(P,U);BU=div(B,U)
    ok3=all(PU[4*j+3]==fr(Fr(3,2)*c3[j],p) for j in range(J+1))
    ok2=all(BU[4*j+2]==fr(Fr(1,2)*c2[j],p) for j in range(J+1) if 4*j+2<=X)
    print(p,"Psi/U == (3/2)*Engel7.14(eta=(3)) through x^%d:"%X,ok3," B == (1/2)*Engel7.14(eta=(2)):",ok2)
