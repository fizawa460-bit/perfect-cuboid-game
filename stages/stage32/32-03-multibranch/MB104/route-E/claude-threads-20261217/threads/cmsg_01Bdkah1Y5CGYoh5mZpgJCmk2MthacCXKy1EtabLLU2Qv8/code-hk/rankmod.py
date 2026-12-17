import sys
W=int(sys.argv[1]); X=int(sys.argv[2]); p=1000000007
def z(): return [0]*(X+1)
def mul(a,b):
    r=z()
    nzb=[(k,v) for k,v in enumerate(b) if v]
    for i,x in enumerate(a):
        if x:
            for k,v in nzb:
                if i+k>X: break
                r[i+k]=(r[i+k]+x*v)%p
    return r
A=z();Bt=z()
n=0
while 4*n*n<=X: A[4*n*n]+= 1 if n==0 else 2; n+=1
n=0
while (2*n+1)**2<=X: Bt[(2*n+1)**2]+=2; n+=1
sig=[0]*(X+1)
for d in range(1,X+1):
    for m in range(d,X+1,d): sig[m]+=d
E2=z();E2[0]=1
for n in range(1,X//4+1): E2[4*n]=(-24*sig[n])%p
one=z();one[0]=1
pA=[one];pB=[one]
for i in range(2*W): pA.append(mul(pA[-1],A)); pB.append(mul(pB[-1],Bt))
pE=[one]
for i in range(W//2): pE.append(mul(pE[-1],E2))
rows=[]
for w in range(W+1):
    for i in range(w//2+1):
        k=w-2*i
        for a in range(2*k+1):
            rows.append(mul(mul(pA[a],pB[2*k-a]),pE[i]))
# rank mod p, incremental, find minimal precision
piv={}  # col -> row vector
rk=0; maxcol=0
for r in rows:
    r=r[:]
    for c in range(X+1):
        if r[c]:
            if c in piv:
                pr=piv[c]; f=r[c]
                r=[(x-f*y)%p for x,y in zip(r,pr)]
            else:
                inv=pow(r[c],p-2,p); r=[x*inv%p for x in r]; piv[c]=r; rk+=1; maxcol=max(maxcol,c); break
print("W",W,"dim",len(rows),"rank",rk,"pivot columns up to x^",maxcol)
