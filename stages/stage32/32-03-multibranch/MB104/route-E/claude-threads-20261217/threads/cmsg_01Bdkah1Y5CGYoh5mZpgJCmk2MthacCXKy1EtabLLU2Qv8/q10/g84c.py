import sys,pickle
sys.path.insert(0,'/home/user/k2'); import os; os.chdir('/home/user/k2')
src=open('npk.py').read().split('for g,S in K.items():')[0]
exec(src)
out={}
for g,S in K.items():
    U=[]
    for s in S:
        if all(abs(float(s.r-u.r))+abs(float(s.i-u.i))>1e-30*(1+abs(float(s.r))) for u in U): U.append(s)
    print(g,len(S),'distinct',len(U))
    if g in (8,84):
        c=poly(U); out[g]=[rat(v) for v in c]
        print(' worst',max(abs((v.r*Dd)-(v.r*Dd).to_integral_value()) for v in c), 'imag',float(max(abs(v.i) for v in c)))
pickle.dump(out,open('/home/user/q10/poly1111_q2.pkl','wb'))
