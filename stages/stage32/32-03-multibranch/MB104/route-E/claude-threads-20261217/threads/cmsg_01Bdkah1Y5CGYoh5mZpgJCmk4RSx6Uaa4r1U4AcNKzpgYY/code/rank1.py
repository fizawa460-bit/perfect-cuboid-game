# independent: rank and last pivot of V_{<=W} = sum_{k+2i<=W} M_k * E2(x^4)^i, M_k spanned by A^a Bt^(2k-a)
import sys
W=int(sys.argv[1]); X=int(sys.argv[2]); RES=int(sys.argv[3]); p=2305843009213693951
def mul(a,b):
    r=[0]*(X+1); nb=[(k,v) for k,v in enumerate(b) if v]
    for i,x in enumerate(a):
        if x:
            for k,v in nb:
                if i+k>X: break
                r[i+k]=(r[i+k]+x*v)%p
    return r
A=[0]*(X+1);Bt=[0]*(X+1)
n=0
while 4*n*n<=X: A[4*n*n]+=1 if n==0 else 2; n+=1
n=0
while (2*n+1)**2<=X: Bt[(2*n+1)**2]+=2; n+=1
sig=[0]*(X+1)
for d in range(1,X+1):
    for m in range(d,X+1,d): sig[m]+=d
E=[0]*(X+1);E[0]=1
for n in range(1,X//4+1): E[4*n]=(-24*sig[n])%p
one=[1]+[0]*X
pA=[one];pB=[one];pE=[one]
for i in range(2*W): pA.append(mul(pA[-1],A)); pB.append(mul(pB[-1],Bt))
for i in range(W//2): pE.append(mul(pE[-1],E))
# weight-k monomials independent? check per k
rows=[]
for w in range(W+1):
    for i in range(w//2+1):
        k=w-2*i
        for a in range(2*k+1):
          if (2*k-a)%4==RES: rows.append(mul(mul(pA[a],pB[2*k-a]),pE[i]))
piv={};rk=0;maxc=0
for r in rows:
    r=r[:]
    while True:
        c=next((c for c in range(X+1) if r[c]),None)
        if c is None: break
        if c in piv:
            f=r[c]; pr=piv[c]; r=[(x-f*y)%p for x,y in zip(r,pr)]
        else:
            iv=pow(r[c],p-2,p); piv[c]=[x*iv%p for x in r]; rk+=1; maxc=max(maxc,c); break
print("W",W,"generators",len(rows),"rank",rk,"last pivot x^",maxc)
