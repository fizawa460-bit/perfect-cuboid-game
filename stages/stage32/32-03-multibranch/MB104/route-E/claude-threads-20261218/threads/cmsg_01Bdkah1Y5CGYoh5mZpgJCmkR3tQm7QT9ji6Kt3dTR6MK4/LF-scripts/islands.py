import numpy as np, math, sys
from hyp import *
from hull2 import build
x=float(sys.argv[1]); LQ=int(sys.argv[2]); Rg=float(sys.argv[3]); N=int(sys.argv[4])
P=list(np.load("cfg.npy"))
q=np.array([0,0,1.])
Qn=np.array([W@q for W in build(P,LQ)])
Qn=Qn[Qn[:,2]<math.cosh(Rg+x+1)]
rmax=math.tanh(Rg/2)  # Poincare disk radius
xs=np.linspace(-rmax,rmax,N)
X,Y=np.meshgrid(xs,xs)
R2=X**2+Y**2
inside=R2<rmax**2
# hyperboloid coords
den=1-R2
hx=2*X/den; hy=2*Y/den; hz=(1+R2)/den
ch=math.cosh(x)
inB=np.zeros_like(X,dtype=bool)
for o in Qn:
    ip=-(hx*o[0]+hy*o[1]-hz*o[2])
    inB|= ip<ch
comp=inside & ~inB
# label components
from collections import deque
lab=-np.ones(X.shape,int); c=0; touches=[]; sizes=[]
for i in range(N):
    for j in range(N):
        if comp[i,j] and lab[i,j]<0:
            dq=deque([(i,j)]); lab[i,j]=c; t=False; s=0
            while dq:
                a,b=dq.popleft(); s+=1
                if R2[a,b]>(rmax*0.985)**2: t=True
                for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
                    aa,bb=a+da,b+db
                    if 0<=aa<N and 0<=bb<N and comp[aa,bb] and lab[aa,bb]<0:
                        lab[aa,bb]=c; dq.append((aa,bb))
            touches.append(t); sizes.append(s); c+=1
print("components",c,"bounded(not touching rim):",[(k,sizes[k]) for k in range(c) if not touches[k]][:20])
