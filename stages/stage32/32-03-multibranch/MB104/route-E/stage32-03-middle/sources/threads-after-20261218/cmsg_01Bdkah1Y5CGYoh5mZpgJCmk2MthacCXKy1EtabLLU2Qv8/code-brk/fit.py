from rr import *
import itertools
D=load('t42.txt');NN=len(D)
def sdiv(num,den):
    inv0=pow(den[0],P-2,P);out=[]
    for k in range(len(num)):
        out.append((num[k]-sum(den[j]*out[k-j] for j in range(1,k+1)))*inv0%P)
    return out
def br(m): return sdiv([D[n][mons.index(m)] for n in range(NN)],[D[n][0] for n in range(NN)])
def fr(x):
    return x.numerator*pow(x.denominator,P-2,P)%P
NB=NN
def smul(a,b):
    c=[0]*NB
    for i,x in enumerate(a):
        if x:
            for j in range(NB-i): c[i+j]=(c[i+j]+x*b[j])%P
    return c
def sig(n,k): return sum(dd**k for dd in range(1,n+1) if n%dd==0)
th=[0]*NB
for k in range(-10,11):
    if k*k<NB: th[k*k]+=1
th2=smul(th,th)
F4=[(sig(n,1) if n%2 else 0) for n in range(NB)]
E2=[1]+[(-24*sig(n,1))%P for n in range(1,NB)]
def basis(w,sg=1):
    out=[]
    for k in range(w//2+1):
        for j in range((w-2*k)//2+1):
            i=w-2*k-2*j
            s=[1]+[0]*(NB-1)
            for _ in range(i): s=smul(s,th2)
            for _ in range(j): s=smul(s,F4)
            for _ in range(k): s=smul(s,E2)
            if sg==-1: s=[x if n%2==0 else (-x)%P for n,x in enumerate(s)]
            out.append(s)
    return out
def solve(cols,y,neq):
    # solve sum c_i cols_i[n]=y[n] for n<neq mod P; return residual count on rest
    n=len(cols);M=[[cols[i][r] for i in range(n)]+[y[r]] for r in range(neq)]
    piv=[];row=0
    for c in range(n):
        p=next((i for i in range(row,len(M)) if M[i][c]),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row];iv=pow(M[row][c],P-2,P);M[row]=[x*iv%P for x in M[row]]
        for i in range(len(M)):
            if i!=row and M[i][c]:
                f=M[i][c];M[i]=[(x-f*z)%P for x,z in zip(M[i],M[row])]
        piv.append(c);row+=1
    incons=sum(1 for r in M[row:] if r[-1])
    sol=[0]*n
    for i,c in enumerate(piv): sol[c]=M[i][-1]
    return sol,incons,len(piv)
def tryfit(y,ws,sg=1,neq=None):
    cols=[]
    for w in ws: cols+=basis(w,sg)
    neq=neq or NB
    return solve(cols,y,neq),len(cols)
