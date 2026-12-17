import numpy as np,sys,pickle
sys.path.insert(0,'/home/user/k2')
from decimal import getcontext, Decimal as Dm
P=int(sys.argv[2]); getcontext().prec=P
import hp; hp.getcontext().prec=P
from hp import *
typ=sys.argv[1]; bl=[-1,-1,1j,-1j] if typ=='0211' else [1,-1,1j,-1j]
d=pickle.load(open('full%s.pkl'%typ,'rb'))
def Jhp2(z,blc):
    n=len(z); f0=F(z,blc); M=np.zeros((n,n),complex); h=C(Dm('1e-%d'%(P//2-20)))
    for k in range(n):
        zz=list(z); zz[k]=zz[k]+h; f1=F(zz,blc)
        for j in range(n): M[j,k]=complex(float((f1[j].r-f0[j].r)/h.r),float((f1[j].i-f0[j].i)/h.r))
    return M
out=[]
for z0 in d:
    z=[C(Dm(a),Dm(b)) for a,b in z0]; blc=[cv(b) for b in bl]
    for it in range(80):
        f=F(z,blc); res=max(max(abs(v.r),abs(v.i)) for v in f)
        if res<Dm(10)**(-(P-20)): break
        Mi=np.linalg.inv(Jhp2(z,blc))
        dz=[sum((cv(Mi[k,j])*f[j] for j in range(len(z))),C(Dm(0))) for k in range(len(z))]
        z=[z[k]-dz[k] for k in range(len(z))]
    out.append([(str(v.r),str(v.i)) for v in z])
print(float(res),it)
pickle.dump(out,open('full%s_%d.pkl'%(typ,P),'wb'))
