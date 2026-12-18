import sys
sys.path.insert(0,'/home/user/w11/a2c')
sys.argv=[sys.argv[0],'2305843009213693951']
from fractions import Fraction as F
import fast61 as f
from direct import quots
import itertools
def content(mu): return sum(x*(x-1)//2-i*x for i,x in enumerate(mu))
rows=[];vals={'R5':[],'T':[],'R3':[]}
for d in range(7,18,2):
    m=(d-1)//2;o=f.typ(d,m)
    R5=f.typ(d,m-2);T=f.ttyp(d,2);R3=f.typ(d,m-1)
    for lam in f.parts(d):
        if f.core2(lam)!=2: continue
        co=f.chi(lam,o)
        q=quots(lam);a=sum(q[0][0]);b=sum(q[1][0]);c0=content(q[0][0]);c1=content(q[1][0])
        rows.append((a,b,c0,c1))
        for nm,X in (('R5',R5),('T',T),('R3',R3)):
            vals[nm].append(F(f.csize(d,X)*f.chi(lam,X),f.csize(d,o)*co))
mons=[(i,j,k,l) for i in range(3) for j in range(3) for k in range(3) for l in range(3) if 2*(i+j)+3*(k+l)<=6]
print(len(mons),len(rows))
def solve(A,y):
    n=len(A[0]);M=[list(r)+[v] for r,v in zip(A,y)];piv=[];row=0
    for c in range(n):
        p=next((i for i in range(row,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row];iv=1/M[row][c];M[row]=[x*iv for x in M[row]]
        for i in range(len(M)):
            if i!=row and M[i][c]!=0:
                fct=M[i][c];M[i]=[x-fct*z for x,z in zip(M[i],M[row])]
        piv.append(c);row+=1
    incons=any(all(x==0 for x in r[:-1]) and r[-1]!=0 for r in M)
    sol={piv[i]:M[i][-1] for i in range(len(piv))}
    return sol,incons,len(piv)
A=[[F(a**i*b**j*c0**k*c1**l) for (i,j,k,l) in mons] for (a,b,c0,c1) in rows]
for nm in ('T','R3','R5'):
    sol,inc,rk=solve(A,vals[nm])
    print(nm,'rank',rk,'inconsistent',inc)
    print('  ',{str(mons[c]):str(v) for c,v in sol.items() if v!=0})
