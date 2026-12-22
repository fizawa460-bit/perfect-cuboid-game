import sys
sys.path.insert(0,'/home/user/w11/a2c')
sys.argv=[sys.argv[0],'2305843009213693951']
from fractions import Fraction as F
import fast61 as f
from direct import quots
from fitR5 import solve,content
def csq(mu): return sum((j-i)**2 for i,x in enumerate(mu) for j in range(x))
for core in (1,0):
    rows=[];vals={'K2':[],'D22':[]}
    for d in range(6+core,20+core,2):
        k=d//2;o=f.typ(d,k)
        K2=tuple([2]+[1]*(d-2));D22=tuple([2,2]+[1]*(d-4))
        for lam in f.parts(d):
            if f.core2(lam)!=(2 if core else 0): continue
            q=quots(lam);a=sum(q[0][0]);b=sum(q[1][0]);c0=content(q[0][0]);c1=content(q[1][0]);s0=csq(q[0][0]);s1=csq(q[1][0])
            rows.append((a,b,c0,c1,s0,s1))
            dm=f.dim(lam)
            for nm,X in (('K2',K2),('D22',D22)):
                vals[nm].append(F(f.csize(d,X)*f.chi(lam,X),dm))
    mons=[(i,j,k,l,m,o) for i in range(5) for j in range(5) for k in range(3) for l in range(3) for m in range(2) for o in range(2) if 2*(i+j)+3*(k+l)+4*(m+o)<=8 and (m+o)<=1]
    A=[[F(a**i*b**j*c0**k*c1**l*s0**m*s1**o) for (i,j,k,l,m,o) in mons] for (a,b,c0,c1,s0,s1) in rows]
    print('core',core,len(mons),len(rows))
    for nm in ('K2','D22'):
        sol,inc,rk=solve(A,vals[nm])
        print(nm,'rank',rk,'inconsistent',inc)
        print('  ',{str(mons[c]):str(v) for c,v in sol.items() if v!=0})
