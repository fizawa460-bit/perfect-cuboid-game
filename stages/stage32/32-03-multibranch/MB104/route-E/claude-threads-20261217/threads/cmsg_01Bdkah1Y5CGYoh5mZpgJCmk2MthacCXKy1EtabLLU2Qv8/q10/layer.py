import pickle
from decimal import Decimal as D
r8=[(-0.009129313796162939,-0.06103498799902831),(-0.009129313796162939,0.06103498799902831),(-0.004661557883806887,0),(8.869899012021120e-05,-1.2281856441835154e-04),(8.869899012021120e-05,1.2281856441835154e-04),(0.02885229789314093,-0.07694125827347504),(0.02885229789314093,0.07694125827347504),(0.6050381917096105,0)]
d=pickle.load(open('full0211.pkl','rb'))
lab=[]
for z in d:
    a=complex(float(D(z[0][0])),float(D(z[0][1])))
    m=min(abs(a-complex(*r))/max(abs(a),1e-30) for r in r8)
    lab.append(8 if m<1e-8 else 32)
print(lab.count(8),lab.count(32)); pickle.dump(lab,open('layer0211.pkl','wb'))
