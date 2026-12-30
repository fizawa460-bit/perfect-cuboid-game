import sys,os,pickle,collections,cmath; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from certify_fast import lift
from deep import gen_words
from schottky import tr
data=pickle.load(open(sys.argv[1],'rb')); L=int(sys.argv[2])
seen=set()
for name,tg,k,n,O,smin in data:
    if k!='complex' or smin<1e-8: continue
    kk=(name,tuple(round(x,4) for x in tg),tuple(np.round(np.abs(O.flatten()),6)))
    if kk in seen: continue
    seen.add(kk)
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    c=collections.Counter(); ex=None
    for w,m in gen_words(H1,H2,O,L):
        t=tr(m); t2=t*t
        if abs(t2.imag)>1e-7 or t2.real>4+1e-7 or t2.real< -1e-7:
            c['lox']+=1
            if ex is None: ex=(w,t2)
        elif abs(t2-4)<1e-7: c['par/id']+=1
        else: c['ell']+=1
    print(kk[0],kk[1],dict(c),'first lox',ex,flush=True)
