import sys; sys.path.insert(0,'/home/user/q10')
from t2 import *
Z=loadfull('0211')
vals=[z[0] for z in Z]
co=analyze(vals)
print('rec', co is not None)
c=co[-1]; print(c)
for l in (2,3): print(l,newton(co,l,40))
