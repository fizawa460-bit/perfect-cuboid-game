import sys,pickle; sys.path.insert(0,'/home/user/q10')
import t2
from t2 import *
getcontext().prec=1300
import polyg; polyg.getcontext().prec=1300
def rec3(x,tol):
    f=Fr(str(x)).limit_denominator(10**600)
    return f if abs(Dm(f.numerator)/Dm(f.denominator)-x)<tol else None
def analyze2(vals):
    c=polyfrom(vals); tol=Dm(10)**(-1150); co=[]
    for re,im in c:
        a=rec3(re,tol*max(1,abs(re))); b=rec3(im,tol*max(1,abs(im)))
        if a is None or b is None: return None
        co.append((a,b))
    return co
t2.analyze=analyze2
d=pickle.load(open('full0211_1300.pkl','rb'))
Z=[[(Dm(a),Dm(b)) for a,b in z] for z in d]
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def sc(c,x): return (c*x[0],c*x[1])
one=(Dm(1),Dm(0)); I=(Dm(0),Dm(1))
def Nv(z,r): return add(add(mul(r,r),mul(z[1],r)),z[0])
def Dv(z,r): return add(add(mul(r,r),mul(z[3],r)),z[2])
INV={}
INV['a0']=[z[0] for z in Z]; INV['a1']=[z[1] for z in Z]; INV['b0']=[z[2] for z in Z]; INV['b1']=[z[3] for z in Z]
INV['R3']=[z[6] for z in Z]; INV['R4']=[z[7] for z in Z]
INV['R12']=[mul(z[4],z[5]) for z in Z]; INV['S12']=[add(z[4],z[5]) for z in Z]
INV['dN']=[sub(mul(z[1],z[1]),sc(4,z[0])) for z in Z]; INV['dD']=[sub(mul(z[3],z[3]),sc(4,z[2])) for z in Z]
# Res(N,D) for monic quadratics: (a0-b0)^2 - (a1-b1)(a0 b1 - a1 b0)
INV['Res']=[sub(mul(sub(z[0],z[2]),sub(z[0],z[2])),mul(sub(z[1],z[3]),sub(mul(z[0],z[3]),mul(z[1],z[2])))) for z in Z]
INV['a1mb1']=[sub(z[1],z[3]) for z in Z]
INV['DR3']=[Dv(z,z[6]) for z in Z]; INV['DR4']=[Dv(z,z[7]) for z in Z]
INV['NR3']=[Nv(z,z[6]) for z in Z]
if __name__=='__main__': pickle.dump({k:[(str(a),str(b)) for a,b in v] for k,v in INV.items()},open('inv0211.pkl','wb'))
