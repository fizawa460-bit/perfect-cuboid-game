from fractions import Fraction as Fr
import sys
def chi(d): return 0 if d%2==0 else (1 if d%4==1 else -1)
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def c5(n):
    s=0;R=int(n**.5)+1
    for x in range(-R,R+1):
        for y in range(-R,R+1):
            if x*x+y*y==n: s+=complex(x,y)**4
    return round(s.real)//4
def feats(n):
    e1=sum(chi(d) for d in divs(n)); s1=sum(divs(n)); e3=sum(chi(d)*d*d for d in divs(n))
    s3=sum(d**3 for d in divs(n)); e5=sum(chi(d)*d**4 for d in divs(n))
    return dict(e1=e1,ne1=n*e1,nne1=n*n*e1,s1=s1,ns1=n*s1,e3=e3,ne3=n*e3,s3=s3,e5=e5,c5=c5(n))
data={}
for line in open(sys.argv[1]):
    n,a,v=map(int,line.split()); data[n]=v
ns=sorted(data); keys=list(feats(5))
rows=[[Fr(feats(n)[k]) for k in keys]+[Fr(data[n])] for n in ns]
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
print('rank',r,'incons',sum(1 for i in range(r,len(M)) if M[i][-1]!=0))
for i,c in enumerate(piv): print(keys[c],M[i][-1]*48)
