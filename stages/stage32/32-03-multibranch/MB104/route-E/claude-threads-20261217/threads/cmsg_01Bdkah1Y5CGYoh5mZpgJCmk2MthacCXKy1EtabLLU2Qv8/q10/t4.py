import sys; sys.path.insert(0,'/home/user/q10')
from t2 import *
Z=loadfull('0211'); n=len(Z)
names=['a0','a1','b0','b1','R1','R2','R3','R4']
for i,nm in enumerate(names):
    report([z[i] for z in Z],n,nm)
