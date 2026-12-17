import sys; sys.path.insert(0,'/home/user/q10')
from t2 import *
typ=sys.argv[1]; Z=loadfull(typ)
if typ=='1111':
    seen=[];ZZ=[]
    for z in Z:
        if not any(abs(z[0][0]-s[0][0])+abs(z[0][1]-s[0][1])+abs(z[3][0]-s[3][0])+abs(z[3][1]-s[3][1])<Dm('1e-300') for s in seen): seen.append(z); ZZ.append(z)
    Z=ZZ
n=len(Z); print('n',n)
g=[mul(z[1],inv(z[3])) for z in Z]
mags=sorted(float((x[0]**2+x[1]**2).sqrt()) for x in g); print('|a1/b1| min/max',mags[0],mags[-1], 'count<1',sum(1 for m in mags if m<1))
co=analyze(g)
if co: print('3:',dict(sorted(newton(co,3,n).items())),'2:',dict(sorted(newton(co,2,n).items())),'2+i:',dict(sorted(newtonpi(co,(2,1),n).items())),'2-i:',dict(sorted(newtonpi(co,(2,-1),n).items())))
else: print('NOREC')
