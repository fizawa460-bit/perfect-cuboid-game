import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkMNJdaw6r4CjNTWZu4Lpgjm/s44')
from fastN import Ndis
from fractions import Fraction as F
from math import factorial
X=30
U=[F(0)]*X;U[0]=F(1)
# U = prod (1-x^{4m})^{-1/4}
import math
def mulser(a,b): 
    c=[F(0)]*X
    for i in range(X):
        if a[i]:
            for j in range(X-i): c[i+j]+=a[i]*b[j]
    return c
# log U = (1/4) sum_m sum_k x^{4mk}/k
lg=[F(0)]*X
for m in range(1,X):
    for k in range(1,X):
        if 4*m*k<X: lg[4*m*k]+=F(1,4*k)
# exp
U=[F(0)]*X;U[0]=F(1)
for n in range(1,X):
    U[n]=sum(F(k)*lg[k]*U[n-k] for k in range(1,n+1))/n
Ud=[F(Ndis(n,((4,)*(n//4),(4,)*(n//4),(2,)*(n//2))),factorial(n)) if n%4==0 else F(0) for n in range(X)]
print("U check",all(U[n]==Ud[n] for n in range(0,X,4)),[str(U[n]) for n in range(0,X,4)])
Hd=[F(0)]*X
for d in range(5,X,4):
    m=(d-1)//2;k=m//2
    Hd[d]=F(Ndis(d,((4,)*k+(1,),(4,)*k+(1,),(2,)+(1,)*(d-2),(2,)*(m-1)+(1,1,1))),factorial(d))
Ui=[F(0)]*X;Ui[0]=F(1)
for n in range(1,X): Ui[n]=-sum(U[k]*Ui[n-k] for k in range(1,n+1))
HU=mulser(Hd,Ui)
S={5:8,9:64,13:200,17:480,21:896,25:1568,29:2504}
V={1:1,5:2,9:1,13:2,17:2,21:0,25:3,29:2}
B={4:5,8:22,12:60,16:92,20:150,24:264,28:280}
for d in range(5,X,4):
    pred=S[d]+sum(V[d-b]*B[b] for b in B if d-b in V)
    print(d,HU[d],pred)
