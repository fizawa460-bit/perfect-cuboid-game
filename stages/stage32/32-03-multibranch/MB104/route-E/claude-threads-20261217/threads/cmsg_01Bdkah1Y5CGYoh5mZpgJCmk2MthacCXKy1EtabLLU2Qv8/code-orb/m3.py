from fractions import Fraction as Fr
N=200
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i): c[i+j]+=x*b[j]
    return c
th=[0]*(N+1)
k=0
while k*k<=N:
    th[k*k]+=1 if k==0 else 2; k+=1
F=[0]*(N+1)
for n in range(1,N+1,2): F[n]=sum(e for e in range(1,n+1) if n%e==0)
t2=mul(th,th); t4=mul(t2,t2); t6=mul(t4,t2); t2F=mul(t2,F)
chi=lambda n:0 if n%2==0 else (1 if n%4==1 else -1)
dv=lambda n:[e for e in range(1,n+1) if n%e==0]
s=[0]+[sum(chi(n//e)*e*e for e in dv(n)) for n in range(1,N+1)]
s2=[0]+[sum(chi(e)*e*e for e in dv(n)) for n in range(1,N+1)]
# solve s = a*t6 + b*t2F using n=0,1
a=Fr(s[0]-0,1) # t6[0]=1,t2F[0]=0 -> a=s[0]
b=Fr(s[1])-a*t6[1]
ok_s=all(s[n]==a*t6[n]+b*t2F[n] for n in range(N+1))
# s2 has constant term -1/4 (L(-2,chi)/2 = -1/4? test): E = c0 + sum s2
best=None
c0=Fr(s2[1]-2*0,1)
# find c0 so that c0+sum s2 q^n in span: coefficient eq: c0 = a', s2[1] = a'*t6[1]+b'
for c0 in [Fr(x,4) for x in range(-8,9)]:
    a2=c0; b2=Fr(s2[1])-a2*t6[1]
    v=[c0]+s2[1:]
    if all(v[n]==a2*t6[n]+b2*t2F[n] for n in range(N+1)): best=(c0,a2,b2)
print("sum s(n)q^n = %s*theta^6 + %s*theta^2F  holds to q^%d: %s"%(a,b,N,ok_s))
print("c0+sum s2 q^n in span:",best)
r6ok=all(t6[n]==16*s[n]-4*s2[n] for n in range(1,N+1))
print("r6(n)=16 s(n)-4 s2(n) for n<=%d:"%N,r6ok)
