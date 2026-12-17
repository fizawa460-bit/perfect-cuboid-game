import sys
sys.argv=[sys.argv[0],'0']+sys.argv[1:]
exec(open('fit.py').read().split("data={}")[0])
from fractions import Fraction as Fr
def basisR(w2,res,pure=True):
    out=[]
    for i in range(0,w2//4+1):
        Ei=pw(E,i)
        tots=[w2-4*i] if pure else range(0,w2-4*i+1)
        for tot in tots:
            if tot<0: continue
            for b in range(0,tot+1):
                if b%4!=res: continue
                a=tot-b
                out.append(((a,b,i),mul(mul(pw(A,a),pw(Bt,b)),Ei)))
    return out
def rref(M):
    M=[r[:] for r in M];piv=[];r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r];inv=1/M[r][c];M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c];M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    return M[:r],piv
