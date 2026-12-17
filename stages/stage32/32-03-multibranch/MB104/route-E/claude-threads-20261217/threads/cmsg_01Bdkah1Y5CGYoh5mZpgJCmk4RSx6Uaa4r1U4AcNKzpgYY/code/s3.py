X=1200
def mul(a,b):
    r=[0]*(X+1); nb=[(k,v) for k,v in enumerate(b) if v]
    for i,x in enumerate(a):
        if x:
            for k,v in nb:
                if i+k>X: break
                r[i+k]+=x*v
    return r
A=[0]*(X+1);Bt=[0]*(X+1)
n=0
while 4*n*n<=X: A[4*n*n]+=1 if n==0 else 2; n+=1
n=0
while (2*n+1)**2<=X: Bt[(2*n+1)**2]+=2; n+=1
sig=[0]*(X+1)
for d in range(1,X+1):
    for m in range(d,X+1,d): sig[m]+=d
F1=[sig[n] if n%4==1 else 0 for n in range(X+1)];F3=[sig[n] if n%4==3 else 0 for n in range(X+1)]
A2=mul(A,A);B2=mul(Bt,Bt);f=mul(A,Bt);f3=mul(mul(f,f),f)
print("F1=A^3Bt/2:",[2*x for x in F1]==mul(mul(A2,A),Bt))
print("F3=ABt^3/2:",[2*x for x in F3]==mul(A,mul(B2,Bt)))
S3=[a+b for a,b in zip(mul(A2,F3),mul(B2,F1))]
print("S3=(A Bt)^3:",S3==f3)
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
sv=[0]*(X+1)
for e in range(1,X+1):
    for m in range(e,X+1,e): sv[m]+=chi(m//e)*e*e
print("coeff of (A Bt)^3 = s(d) on d=3 mod 4, 0 elsewhere:",all(f3[d]==(sv[d] if d%4==3 else 0) for d in range(X+1)))
g=[sum(chi(e) for e in range(1,n+1) if n%e==0) if n%4==1 else 0 for n in range(X+1)]
print("A Bt = 2*sum_{n=1 mod 4}(sum_{e|n}chi4(e)) x^n:",f==[2*x for x in g])
