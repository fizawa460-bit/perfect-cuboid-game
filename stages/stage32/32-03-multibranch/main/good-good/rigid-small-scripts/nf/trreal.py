import sys,numpy as np
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from certify_fast import lift
from deep import gen_words
from schottky import tr
for fn in sys.argv[1:]:
  k=0
  for line in open(fn):
    line=line.strip()
    if line.startswith('#'): name=line; k=0; continue
    if not line or line=='REAL': continue
    k+=1
    v=[float(x) for x in line.split()]
    z=[complex(v[2*i],v[2*i+1]) for i in range(9)]
    O=np.array(z).reshape(3,3).T
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    ts=[tr(m)**2 for w,m in gen_words(H1,H2,O,4)]
    print(name[2:40],k,'max|Im tr^2|=%.2e'%max(abs(t.imag) for t in ts),'max|tr^2|=%.1f'%max(abs(t) for t in ts))
