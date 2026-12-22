import fit
from fit import *
def setup(NBn):
    global NB2,A2,E4,E2b
    NB2=NBn;fit.NB=NBn
    E2b=[1]+[(-24*sig(n,1))%P for n in range(1,NBn)]
    A2=[1]+[(24*sum(dd for dd in range(1,n+1) if n%dd==0 and dd%2))%P for n in range(1,NBn)]
    E4=[1]+[(240*sig(n,3))%P for n in range(1,NBn)]
def basis2(w):
    out=[]
    for k in range(w//2+1):
        r=w-2*k
        for j in range(r//4+1):
            i=(r-4*j)//2
            s=[1]+[0]*(NB2-1)
            for _ in range(i): s=smul(s,A2)
            for _ in range(j): s=smul(s,E4)
            for _ in range(k): s=smul(s,E2b)
            out.append(s)
    return out
def tryfit2(y,ws,neq=None):
    cols=[]
    for w in ws: cols+=basis2(w)
    return solve(cols,y,neq or len(y)),len(cols)
