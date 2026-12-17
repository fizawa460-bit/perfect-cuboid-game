import pickle,sys
sys.path.insert(0,'/home/user/q10')
from decimal import Decimal as D, getcontext
import inv as INVMOD
from inv import analyze2
getcontext().prec=1300
INV=pickle.load(open('inv0211.pkl','rb')); lab=pickle.load(open('layer0211.pkl','rb'))
key=sys.argv[1] if len(sys.argv)>1 else 'a0'
res={}
for L in (32,8):
    vals=[(D(INV[key][k][0]),D(INV[key][k][1])) for k in range(40) if lab[k]==L]
    co=analyze2(vals)
    if co is None: print(L,'NOREC'); continue
    assert all(b==0 for a,b in co), 'nonreal'
    res[L]=[a for a,b in co]
pickle.dump(res,open('layerpoly_%s.pkl'%key,'wb'))
print({L:len(c) for L,c in res.items()})
