import numpy as np, sys, itertools
from collections import defaultdict
L=int(sys.argv[1])
def pm(a,b):
    r=np.zeros(len(a)+len(b)-1,dtype=np.int64)
    for i,x in enumerate(a):
        r[i:i+len(b)]=(r[i:i+len(b)]+x*b)%L
    return r
def build(sgn):
    out=[]
    lin=np.array([1,(-sgn)%L])  # z-1 for sgn=+1? sgn=+1 -> z-1
    for a1,a0,b0 in itertools.product(range(L),repeat=3):
        A=np.array([1,a1,a0]);B=np.array([1,b0])
        A2=pm(A,A);A4=pm(A2,A2);X=pm(pm(lin,A4),pm(B,B))
        out.append(((a1,a0,b0),X))
    return out
Xs=build(1)   # (z-1)a^4b^2
Ys=build(-1)  # (z+1)C^4D^2
G=defaultdict(list)
for k,Y in Ys: G[(Y[1],Y[2])].append((k,Y))
inv2=pow(2,L-2,L)
def isqr(x): return x%L==0 or pow(x%L,(L-1)//2,L)==1
res=[]
for k,X in Xs:
    for k2,Y in G.get((X[1],X[2]),[]):
        Pp=(X-Y)%L  # len 12, Pp[0]=0,Pp[1]=Pp[2]=0
        lam=Pp[3]
        if lam==0: continue
        il=pow(int(lam),L-2,L)
        r=(Pp[3:]*il)%L  # monic deg 8
        q=[1,0,0,0,0]
        for t in range(1,5):
            s=(r[t]-sum(q[j]*q[t-j] for j in range(1,t)))%L
            q[t]=(s*inv2)%L
        qq=pm(np.array(q),np.array(q))
        if np.all((qq-r)%L==0):
            res.append((k,k2,int(lam),q))
# filter degeneracy: a and C share a root (resultant 0), etc. Use gcd test via resultant numeric mod L
def polygcd_deg(f,g):
    f=[int(x)%L for x in f];g=[int(x)%L for x in g]
    def trim(p):
        while p and p[0]==0: p=p[1:]
        return p
    f=trim(f);g=trim(g)
    while g:
        # f mod g
        while len(f)>=len(g) and f:
            c=f[0]*pow(g[0],L-2,L)%L
            for i in range(len(g)): f[i]=(f[i]-c*g[i])%L
            f=trim(f)
        f,g=g,f
    return len(f)-1
good=[]
for (a1,a0,b0),(c1,c0,d0),lam,q in res:
    N1=pm(pm(np.array([1,L-1]),np.array([1,a1,a0])),np.array([1,b0]))
    N2=pm(pm(np.array([1,1]),np.array([1,c1,c0])),np.array([1,d0]))
    # distinct roots in N1 and N2, coprime N1,N2, coprime with q
    def sqfree(p):
        dp=np.array([(len(p)-1-i)*p[i] for i in range(len(p)-1)])%L
        return polygcd_deg(p,dp)==0
    if not(sqfree(N1) and sqfree(N2)): continue
    if polygcd_deg(N1,N2)>0: continue
    if polygcd_deg(np.array(q),pm(N1,N2))>0: continue
    if not sqfree(np.array(q)): continue
    c=pow(2*lam,L-2,L)
    sym=(c1==(-a1)%L and c0==a0 and d0==(-b0)%L)
    good.append((c,sym,isqr(-c)))
from collections import Counter
print(L,len(res),len(good),Counter((s,sq) for c,s,sq in good), sorted(set(c for c,s,sq in good)))
cub=[86806489,56499619,-10320453,531441]
rts=[x for x in range(L) if sum(cc*pow(x,3-i,L) for i,cc in enumerate(cub))%L==0]
print("cubic roots",rts)
for (a1,a0,b0),(c1,c0,d0),lam,q in res:
    c=pow(2*lam,L-2,L)
    if c in rts: print("hit",(a1,a0,b0),(c1,c0,d0),q)
