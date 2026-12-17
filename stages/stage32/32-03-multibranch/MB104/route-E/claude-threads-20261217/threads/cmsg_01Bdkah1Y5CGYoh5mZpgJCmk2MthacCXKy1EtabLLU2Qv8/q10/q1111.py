import sys,pickle,math; sys.path.insert(0,'/home/user/q10')
from t2 import *
getcontext().prec=440
import polyg; polyg.getcontext().prec=440
d=pickle.load(open('full1111.pkl','rb'))
Z=[[(Dm(a),Dm(b)) for a,b in z] for z in d]
q=[mul(z[1],inv(z[3])) for z in Z]
U=[]
for x in q:
    if not any(abs(x[0]-u[0])+abs(x[1]-u[1])<Dm('1e-350') for u in U): U.append(x)
print('distinct q',len(U))
mags=[float((x[0]**2+x[1]**2).sqrt()) for x in U]; print('min |q|',min(mags),'#<1',sum(m<1 for m in mags))
c=polyfrom(U); tol=Dm(10)**(-300); co=[]
for re,im in c:
    a=Fr(str(re)).limit_denominator(10**140); b=Fr(str(im)).limit_denominator(10**140)
    if abs(Dm(a.numerator)/Dm(a.denominator)-re)>tol*max(1,abs(re)) or abs(Dm(b.numerator)/Dm(b.denominator)-im)>tol*max(1,abs(im)): co=None;break
    co.append((a,b))
if co is None: print('NOREC')
else:
    n=len(U)
    print('3:',dict(sorted(newton(co,3,n).items())),'\n2:',dict(sorted(newton(co,2,n).items())),'\n2+i:',dict(sorted(newtonpi(co,(2,1),n).items())),'\n2-i:',dict(sorted(newtonpi(co,(2,-1),n).items())))
    print('maxden digits',max(len(str(a.denominator)) for a,b in co))
