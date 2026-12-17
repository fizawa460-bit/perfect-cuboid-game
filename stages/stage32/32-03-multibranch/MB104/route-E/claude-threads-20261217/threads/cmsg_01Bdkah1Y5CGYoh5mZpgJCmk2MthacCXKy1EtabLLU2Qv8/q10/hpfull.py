import numpy as np,sys,pickle
sys.path.insert(0,'/home/user/k2')
from decimal import getcontext, Decimal as Dm
getcontext().prec=440
from hp import *
import hp
hp.getcontext().prec=440
def Jhp2(z,blc):
    n=len(z); f0=F(z,blc); M=np.zeros((n,n),complex); h=C(Dm('1e-190'))
    for k in range(n):
        zz=list(z); zz[k]=zz[k]+h; f1=F(zz,blc)
        for j in range(n): M[j,k]=complex(float((f1[j].r-f0[j].r)/h.r),float((f1[j].i-f0[j].i)/h.r))
    return M
typ=sys.argv[1]
if typ=='0211':
    P=list(np.load('clean0211.npy')); bl=[-1,-1,1j,-1j]; Z0=[list(g) for g in P]
else:
    P=np.load('clean1111m.npy'); bl=[1,-1,1j,-1j]
    from clean1111 import full
    Z0=[list(full(g[:4])) for g in P]
out=[]
for idx,z0 in enumerate(Z0):
    z=[cv(v) for v in z0]; blc=[cv(b) for b in bl]
    for it in range(40):
        Mi=np.linalg.inv(Jhp2(z,blc)); f=F(z,blc)
        res=max(max(abs(v.r),abs(v.i)) for v in f)
        if res<Dm('1e-420'): break
        dz=[sum((cv(Mi[k,j])*f[j] for j in range(len(z))),C(Dm(0))) for k in range(len(z))]
        z=[z[k]-dz[k] for k in range(len(z))]
    out.append([(str(v.r),str(v.i)) for v in z]); print(idx,float(res),flush=True)
pickle.dump(out,open('/home/user/q10/full%s.pkl'%typ,'wb'))
