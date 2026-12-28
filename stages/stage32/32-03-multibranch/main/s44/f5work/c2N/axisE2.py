import os
# exact check: no 2D END event can occur at an axis point (s=0 or t=0), any class
import sys, itertools, pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from mkA import terms2, unit, add, scal, ONE, E
from pre2 import canon, feasible
tot=0
for axis in 'st':
    for r in itertools.product((0,1),repeat=4):
        sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]; S=scal(sig,2)
        dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
        Qs=(S,scal(ONE,0)) if axis=='s' else (scal(ONE,0),S)
        T=terms2(*Qs,'END',cf,-1)
        live=[t for t in T if (k:=canon(t,None)) is not None and feasible(k,dom)]
        tot+=len(live)
        if live: print(axis,r,len(live),flush=True)
print('live 2D END terms at axis points:',tot)
