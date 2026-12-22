import sys
sys.path.insert(0,'/home/user/w11/a2c')
sys.argv=[sys.argv[0],'2305843009213693951']
from fractions import Fraction as F
import fast61 as f
from direct import quots
from fitR5 import solve,content
rows=[];vals={'R2':[],'R4':[],'T0':[]}
for d in range(6,19,2):
    k=d//2;o=f.typ(d,k)
    R2=f.typ(d,k-1);R4=f.typ(d,k-2);T0=tuple([4]+[2]*(k-2))
    for lam in f.parts(d):
        if f.core2(lam)!=0: continue
        co=f.chi(lam,o)
        q=quots(lam);a=sum(q[0][0]);b=sum(q[1][0]);c0=content(q[0][0]);c1=content(q[1][0])
        if len(rows)==0: print('charges',q[0][1],q[1][1])
        rows.append((a,b,c0,c1))
        for nm,X in (('R2',R2),('R4',R4),('T0',T0)):
            vals[nm].append(F(f.csize(d,X)*f.chi(lam,X),f.csize(d,o)*co))
mons=[(i,j,k,l) for i in range(3) for j in range(3) for k in range(3) for l in range(3) if 2*(i+j)+3*(k+l)<=6]
print(len(mons),len(rows))
A=[[F(a**i*b**j*c0**k*c1**l) for (i,j,k,l) in mons] for (a,b,c0,c1) in rows]
for nm in ('T0','R2','R4'):
    sol,inc,rk=solve(A,vals[nm])
    print(nm,'rank',rk,'inconsistent',inc)
    print('  ',{str(mons[c]):str(v) for c,v in sol.items() if v!=0})
