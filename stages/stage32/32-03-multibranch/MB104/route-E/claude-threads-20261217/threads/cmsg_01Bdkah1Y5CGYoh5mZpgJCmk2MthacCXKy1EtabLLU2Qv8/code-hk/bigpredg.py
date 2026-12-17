# exact evaluation of Engel's 1-point formula for eta=(3), N=4, up to q^M; compare with d*s(d)/8, d=4k+3
import sys
from fractions import Fraction as Fr
M=int(sys.argv[1]); N=4
import ast; eta=ast.literal_eval(sys.argv[2]); from fempty import charges; C=charges(eta)
def Mf(r): return C[(r-1)%N]-C[r%N]+(1 if r%N==0 else 0)-Fr(1,N)
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
# F0 = sum sigma1(4k+3)/4 q^k  (Prop 7.15, checked)
import fempty; fempty.M=M; _,_,_,F0=fempty.series_F(eta); P=2305843009213693951; F0=[Fr(x if x<P//2 else x-P) for x in F0]
E2=[Fr(0)]*(M+1); E2[0]=Fr(1)
for n in range(1,M//4+1): E2[4*n]=Fr(-24*sig(n))
def mul(a,b):
    r=[Fr(0)]*(M+1)
    for i,x in enumerate(a):
        if x:
            for k in range(0,M+1-i):
                if b[k]: r[i+k]+=x*b[k]
    return r
res={}
for r in range(N):
    m0=lambda k: Mf(r-k)   # alpha(n>0) = -sum_{k>=0} m0(k) q^{nk}
    m1=lambda l: Mf(r+l)   # alpha(-n) = sum_{l>=1} m1(l) q^{nl}
    # g2 = 2 sum_{n>=1} alpha(n)alpha(-n) = -2 sum_{n} sum_{k>=0,l>=1} m0(k)m1(l) q^{n(k+l)}
    h=[Fr(0)]*(M+1)
    for t in range(1,M+1):
        h[t]=sum(m0(k)*m1(t-k) for k in range(0,t))
    g2=[Fr(0)]*(M+1)
    for t in range(1,M+1):
        for n in range(1,M//t+1): g2[n*t]+=-2*h[t]
    # g3 = 3*T1 + 3*T2
    # T1 = sum_{a,b>=1} alpha(a)alpha(b)alpha(-a-b) = sum_{k,k'>=0,l>=1} m0 m0 m1 sum_{a,b} q^{a(k+l)+b(k'+l)}
    # T2 = sum_{a,b>=1} alpha(a+b)alpha(-a)alpha(-b) = -sum_{k>=0,l,l'>=1} m0(k)m1(l)m1(l') q^{(a+b)k + a l + b l'} = -sum q^{a(k+l)+b(k+l')}
    g3=[Fr(0)]*(M+1)
    for s1 in range(1,M+1):
        for s2 in range(1,M+1-s1):
            W1=sum(m0(s1-l)*m0(s2-l)*m1(l) for l in range(1,min(s1,s2)+1))
            W2=-sum(m0(k)*m1(s1-k)*m1(s2-k) for k in range(0,min(s1,s2)))
            W=3*(W1+W2)
            if W==0: continue
            for a in range(1,M//s1+1):
                for b in range(1,(M-a*s1)//s2+1):
                    g3[a*s1+b*s2]+=W
    p1=mul(F0,[x/2-y/24 for x,y in zip(g2,E2)])
    p2=mul(F0,[x/3 for x in g3])
    res[r]=(p1,p2)
a=[N*C[r]+r+Fr(1,2)-Fr(N,2) for r in range(N)]
K=sum(x**3 for x in a)/24
c=[K*x for x in F0]
for r in range(N):
    for i in range(M+1): c[i]+=8*res[r][1][i]+4*a[r]*res[r][0][i]
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def s(d): return sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0)
print("vals",[str(x) for x in c[:12]]); import pickle; pickle.dump(c,open("pred_%s_%d.pkl"%(sys.argv[2],M),"wb"))

