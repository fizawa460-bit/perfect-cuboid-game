from fractions import Fraction as Fr
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 120  # x-precision
def z(): return [Fr(0)]*(B+1)
def mul(a,b):
    r=z()
    for i,x in enumerate(a):
        if x:
            for k in range(B+1-i):
                if b[k]: r[i+k]+=x*b[k]
    return r
A=z();Bt=z()
n=0
while 4*n*n<=B:
    A[4*n*n]+= 1 if n==0 else 2; n+=1
n=0
while (2*n+1)**2<=B:
    Bt[(2*n+1)**2]+=2; n+=1
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
E2=z(); E2[0]=Fr(1)
for n in range(1,B//4+1): E2[4*n]=Fr(-24*sig(n))
powA=[None]*12; powB=[None]*12
powA[0]=z(); powA[0][0]=Fr(1); powB[0]=powA[0][:]
for i in range(1,12): powA[i]=mul(powA[i-1],A); powB[i]=mul(powB[i-1],Bt)
def M(k): return [mul(powA[a],powB[2*k-a]) for a in range(2*k+1)]
def rank(rows):
    rows=[r[:] for r in rows]; rk=0; col=0; ncol=len(rows[0]) if rows else 0
    piv=[]
    for col in range(ncol):
        p=None
        for i in range(rk,len(rows)):
            if rows[i][col]!=0: p=i;break
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]
        for i in range(len(rows)):
            if i!=rk and rows[i][col]!=0:
                f=rows[i][col]/rows[rk][col]
                rows[i]=[x-f*y for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def inspan(rows,v):
    return rank(rows+[v])==rank(rows)
if __name__=="__main__":
    F3=z()
    for k in range(B//4+1):
        if 4*k+3<=B: F3[4*k+3]=Fr(sig(4*k+3),4)
    print("F0(3) in M2(Gamma(4)) span:",inspan(M(2),F3))
    # build V: weight w<=5, E2^i * M_{w-2i}
    V=[]
    for w in range(0,6):
        for i in range(0,w//2+1):
            Ei=powA[0][:]
            for _ in range(i): Ei=mul(Ei,E2)
            for f in M(w-2*i): V.append(mul(f,Ei))
    print("dim V candidates",len(V),"rank at precision",B,":",rank(V))
