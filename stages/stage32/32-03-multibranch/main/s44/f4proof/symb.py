import itertools, pickle, math
from fractions import Fraction as Fr
G=pickle.load(open('chainv.pkl','rb'))
# params x=(s,t,c1,c2); rhs for faces a,b,r0,r1 under perm pi
def rhs(pi):  # returns 4 linear forms (coeff over s,t,c1,c2,const)
    R=[[1,0,0,0,0],[0,1,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
    R[2][2+pi[0]]=2; R[3][2+pi[1]]=2
    return [[Fr(v) for v in r] for r in R]
def solve(M,R):
    # M: 4 x k rational, R: 4 linear forms; returns ('uniq', [forms]) or ('line', y0forms, kappa) or ('none',reason) ; plus consistency forms (must be 0)
    k=len(M[0]); A=[list(map(Fr,M[i]))+[None] for i in range(4)]
    aug=[ (list(map(Fr,M[i])), [Fr(v) for v in R[i]]) for i in range(4)]
    rows=[ [r[0][:], r[1][:]] for r in aug]
    piv=[]; ri=0
    for c in range(k):
        p=next((i for i in range(ri,4) if rows[i][0][c]!=0),None)
        if p is None: continue
        rows[ri],rows[p]=rows[p],rows[ri]
        f=rows[ri][0][c]; rows[ri][0]=[a/f for a in rows[ri][0]]; rows[ri][1]=[a/f for a in rows[ri][1]]
        for i in range(4):
            if i!=ri and rows[i][0][c]!=0:
                g=rows[i][0][c]
                rows[i][0]=[a-g*b for a,b in zip(rows[i][0],rows[ri][0])]
                rows[i][1]=[a-g*b for a,b in zip(rows[i][1],rows[ri][1])]
        piv.append(c); ri+=1
    cons=[rows[i][1] for i in range(ri,4) if any(rows[i][1])]  # must equal 0
    free=[c for c in range(k) if c not in piv]
    return piv,free,rows[:ri],cons
def events(m,E,v,pi,fix):
    # fix: indices of edges set to 1; returns solution description
    U=[i for i in range(len(E)) if i not in fix]
    M=[[0]*len(U) for _ in range(4)]
    R=rhs(pi)
    for j,i in enumerate(U):
        u,w=E[i]; M[u][j]+=1; M[w][j]+=1
    for i in fix:
        u,w=E[i]; R[u][4]-=1; R[w][4]-=1
    piv,free,rows,cons=solve(M,R)
    return U,piv,free,rows,cons
def evalform(f,x): return f[0]*x[0]+f[1]*x[1]+f[2]*x[2]+f[3]*x[3]+f[4]
def count(desc,x,minval=1):
    U,piv,free,rows,cons=desc
    for c in cons:
        if evalform(c,x)!=0: return 0
    if not free:
        for r in rows:
            val=evalform(r[1],x)
            if val.denominator!=1 or val<1: return 0
        return 1
    nf=len(free); n=0
    vals=[(evalform(r[1],x), [r[0][f] for f in free]) for r in rows]
    B=int(max(x))+2
    for yf in itertools.product(range(1,B+1),repeat=nf):
        ok=all(((v-sum(c*y for c,y in zip(cs,yf))).denominator==1 and v-sum(c*y for c,y in zip(cs,yf))>=1) for v,cs in vals)
        n+=ok
    return n
def C(x):
    tot=0
    for m,E,v in G:
        for pi in ((0,1),(1,0)):
            tot+=m*count(events(m,E,v,pi,()),x)
    return tot
if __name__=="__main__":
    import subprocess
    for c in ((2,5),(1,1),(3,3),(1,4)):
        out=subprocess.run(['./latc','sk3.txt','20',str(c[0]),str(c[1])],capture_output=True,text=True).stdout
        L={tuple(map(int,l.split()[:2])):int(l.split()[2]) for l in out.split('\n') if l}
        bad=0
        for s in range(21):
            for t in range(21):
                if C((s,t)+c)!=L.get((s,t),0): bad+=1
        print(c,"mismatch",bad)
