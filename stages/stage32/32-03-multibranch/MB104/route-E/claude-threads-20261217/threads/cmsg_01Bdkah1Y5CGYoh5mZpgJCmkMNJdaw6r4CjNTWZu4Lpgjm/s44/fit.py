from fractions import Fraction as Fr
import itertools,sys
def divs(n): return [e for e in range(1,n+1) if n%e==0]
def chi4(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def sig(k,d): return sum(e**k for e in divs(d))
def sA(k,d): return sum(chi4(d//e)*e**k for e in divs(d))   # weight k+1, like s
def sB(k,d): return sum(chi4(e)*e**k for e in divs(d))
def solve(rows,rhs):
    # exact gaussian elimination, returns solution or None (least: requires consistency)
    n=len(rows[0]);A=[list(map(Fr,r))+[Fr(b)] for r,b in zip(rows,rhs)]
    piv=[];ri=0
    for c in range(n):
        p=next((i for i in range(ri,len(A)) if A[i][c]!=0),None)
        if p is None: continue
        A[ri],A[p]=A[p],A[ri]
        A[ri]=[x/A[ri][c] for x in A[ri]]
        for i in range(len(A)):
            if i!=ri and A[i][c]!=0:
                f=A[i][c];A[i]=[x-f*y for x,y in zip(A[i],A[ri])]
        piv.append(c);ri+=1
    for i in range(ri,len(A)):
        if A[i][n]!=0: return None
    sol=[Fr(0)]*n
    for i,c in enumerate(piv): sol[c]=A[i][n]
    return sol,len(piv)
def basis(W,twist=True):
    B=[]
    for w in range(2,W+1):
        for j in range(0,w//2+1):
            k=w-2*j  # weight of the form part
            if k>=2 and k%2==0: B.append(('d^%d*sig%d'%(j,k-1),lambda d,j=j,k=k: d**j*sig(k-1,d)))
            if twist and k>=1 and k%2==1:
                B.append(('d^%d*sA%d'%(j,k-1),lambda d,j=j,k=k: d**j*sA(k-1,d)))
                B.append(('d^%d*sB%d'%(j,k-1),lambda d,j=j,k=k: d**j*sB(k-1,d)))
        if w>=0: B.append(('d^%d'%(w//2),lambda d,w=w: d**(w//2))) if w%2==0 else None
    # dedupe
    seen=set();out=[]
    for n,f in B:
        if n not in seen: seen.add(n);out.append((n,f))
    return out
def tryfit(data,W,twist=True):
    B=basis(W,twist)
    ds=sorted(data)
    rows=[[f(d) for _,f in B] for d in ds];rhs=[data[d] for d in ds]
    r=solve(rows,rhs)
    return B,r,len(ds)
if __name__=='__main__':
    pass
