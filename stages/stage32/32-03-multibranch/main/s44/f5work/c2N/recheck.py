# recheck stored failing leaves with integer rounding of the leaf constraints (sound for integer parameters)
import sys,pickle
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exact2d import handelman, cg_round, cg_empty
fn=sys.argv[1]; n=int(sys.argv[2])
f=pickle.load(open(fn,'rb'))
left=[(c,F) for c,F in f if not (cg_empty(c,n) or handelman(F,cg_round(c,n),n))]
print(fn,'fails',len(f),'left after rounding',len(left))
if left: pickle.dump(left,open(fn+'.left','wb'))
