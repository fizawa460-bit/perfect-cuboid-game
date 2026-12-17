from fractions import Fraction as Fr
import sys
def chi(d): return 0 if d%2==0 else (1 if d%4==1 else -1)
def divs(n): return [d for d in range(1,n+1) if n%d==0]
GI={}
def gauss(n):
    if n not in GI:
        R=int(n**.5)+1; GI[n]=[complex(x,y) for x in range(-R,R+1) for y in range(-R,R+1) if x*x+y*y==n]
    return GI[n]
def ck(n,k):
    if k%4==1: return round(sum(a**(k-1) for a in gauss(n)).real)//4
    return round(sum(a**(k-1) for a in gauss(n) if int(a.real)%2==1 and int(a.imag)%2==0).real)//2
def feats(n,W):
    F={}
    for k in range(1,W+1,2):
        ek=sum(chi(d)*d**(k-1) for d in divs(n))
        for j in range(0,(W-k)//2+1): F['n%d e%d'%(j,k)]=n**j*ek
    for k in range(3,W+1,2):
        c=ck(n,k)
        for j in range(0,(W-k)//2+1): F['n%d c%d'%(j,k)]=n**j*c
    return F
data={}
for line in open(sys.argv[1]):
    n,a,v=map(int,line.split()); data[n]=v
W=int(sys.argv[2]); hold=int(sys.argv[3]) if len(sys.argv)>3 else 0
ns=sorted(data); keys=list(feats(5,W)); fit=ns[:len(ns)-hold]
rows=[[Fr(feats(n,W)[k]) for k in keys]+[Fr(data[n])] for n in fit]
def rref(M):
    M=[r[:] for r in M];piv=[];r=0
    for c in range(len(M[0])-1):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r];inv=1/M[r][c];M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c];M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    return M,piv,r
M,piv,r=rref(rows)
print('unknowns',len(keys),'points',len(fit),'rank',r,'incons',sum(1 for i in range(r,len(M)) if M[i][-1]!=0))
if r==len(keys):
    sol={keys[c]:M[i][-1] for i,c in enumerate(piv)}
    for k in keys:
        if sol[k]: print(' ',k,sol[k])
    for n in ns[len(ns)-hold:]:
        f=feats(n,W); print('check',n,data[n],sum(sol[k]*f[k] for k in keys))
