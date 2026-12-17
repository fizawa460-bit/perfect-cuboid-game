import subprocess
from fractions import Fraction as F
P=2305843009213693951
def S(n,core): return int(subprocess.run(['./fast',str(P),str(n),core,'0'],capture_output=True,text=True).stdout.split()[0])
N=64
u={b:S(b,'-') for b in range(0,N+1,4)}
# coefficients of prod (1-y^m)^(-1/4), y=x^4
M=N//4; c=[F(1)]+[F(0)]*M
for m in range(1,M+1):
    # multiply by (1-y^m)^(-1/4) = sum binom(-1/4,k)(-1)^k y^{mk}
    new=[F(0)]*(M+1); co=F(1); k=0
    coeffs=[]
    while m*k<=M:
        coeffs.append(co); co=co*(F(1,4)+k)/(k+1); k+=1
    for i in range(M+1):
        for k,cv in enumerate(coeffs):
            if i+m*k<=M: new[i+m*k]+=c[i]*cv
    c=new
ok=all(u[4*i]==c[i].numerator*pow(c[i].denominator,P-2,P)%P for i in range(M+1))
print("u = prod(1-x^4m)^(-1/4) to",N,ok)
V={n:S(n,'1') for n in range(1,N+1,4)}
G={}
for n in sorted(V):
    G[n]=(V[n]-sum(G[n-b]*u[b] for b in u if b>0 and n-b in G))%P
def r(n): return sum((0 if e%2==0 else (1 if e%4==1 else -1)) for e in range(1,n+1) if n%e==0)
print("G0 = sum chi4 to",N,all(G[n]==r(n)%P for n in G))
