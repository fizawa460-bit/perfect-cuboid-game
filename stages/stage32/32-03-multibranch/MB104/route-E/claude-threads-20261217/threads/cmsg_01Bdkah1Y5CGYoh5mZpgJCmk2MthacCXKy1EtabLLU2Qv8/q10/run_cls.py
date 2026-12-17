import sys,pickle; sys.path.insert(0,'/home/user/q10')
import inv as INVMOD
from inv import INV, analyze2
import cls
from cls import *
cls.analyze=analyze2
import t2
names=sys.argv[1:] or list(INV)
res={}
for nm in names:
    row={}
    for l in (3,2,'2+i','2-i'):
        ms=multisets(INV[nm],INV,l)
        if ms is None: row[l]='NOREC'; continue
        s=deduce(ms,l)
        row[l]=s if s else ('SPLIT',dict(ms[(None,0)]))
    res[nm]=row; print(nm,row,flush=True)
pickle.dump(res,open('cls_res.pkl','wb'))
