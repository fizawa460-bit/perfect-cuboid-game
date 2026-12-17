import pickle,sys
sys.path.insert(0,'/home/user/k2')
exec(open('/home/user/k2/chk1111.py').read().split('Dd=')[0])
from fractions import Fraction
Dd=Dm(3)**260*Dm(2)**60
for k,S in cls.items():
    if len(S) not in (84,8): continue
    U=[]
    for s in S:
        if all(abs(float(s.r-u.r))+abs(float(s.i-u.i))>1e-40*(1+abs(float(s.r))) for u in U): U.append(s)
    c=poly(U)
    re=max(abs(v.r*Dd-(v.r*Dd).to_integral_value()) for v in c)
    print(len(S),k[1],'distinct',len(U),'Q-round',float(re),'imag',float(max(abs(v.i) for v in c)))
    pickle.dump([Fraction(int((v.r*Dd).to_integral_value()),int(Dd)) for v in c],open('/home/user/q10/n0inv_%d_%s.pkl'%(len(S),'_'.join(map(str,k[1]))),'wb'))
