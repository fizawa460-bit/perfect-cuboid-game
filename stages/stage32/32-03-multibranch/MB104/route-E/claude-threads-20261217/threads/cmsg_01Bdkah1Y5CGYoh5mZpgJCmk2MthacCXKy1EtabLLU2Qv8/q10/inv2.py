import sys,pickle; sys.path.insert(0,'/home/user/q10')
from decimal import Decimal as Dm, getcontext
getcontext().prec=1300
from polyg import mul
getcontext().prec=1300
d=pickle.load(open('full0211_1300.pkl','rb'))
Z=[[(Dm(a),Dm(b)) for a,b in z] for z in d]
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def Nv(z,r): return add(add(mul(r,r),mul(z[1],r)),z[0])
def Dv(z,r): return add(add(mul(r,r),mul(z[3],r)),z[2])
INV=pickle.load(open('inv0211.pkl','rb'))
new={}
new['NR4']=[Nv(z,z[7]) for z in Z]
new['DR12']=[mul(Dv(z,z[4]),Dv(z,z[5])) for z in Z]
new['NR12']=[mul(Nv(z,z[4]),Nv(z,z[5])) for z in Z]
new['R34']=[sub(z[6],z[7]) for z in Z]
new['R12d2']=[mul(sub(z[4],z[5]),sub(z[4],z[5])) for z in Z]
new['R1234']=[mul(mul(sub(z[4],z[6]),sub(z[5],z[6])),mul(sub(z[4],z[7]),sub(z[5],z[7]))) for z in Z]
new['R3m1']=[mul(sub(z[6],(Dm(1),Dm(0))),sub(z[7],(Dm(1),Dm(0)))) for z in Z]  # crit pts over i,-i minus 1? not special-pt diff; test
for k,v in new.items(): INV[k]=[(str(a),str(b)) for a,b in v]
pickle.dump(INV,open('inv0211.pkl','wb')); print('ok')
