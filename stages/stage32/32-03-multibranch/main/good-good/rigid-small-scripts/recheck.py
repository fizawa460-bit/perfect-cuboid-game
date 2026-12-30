import sys,os,pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from certify_fast import analyze, lift, words, fixmu
from schottky import loxodromic
data=pickle.load(open('rigid3_2_3_4.pkl','rb'))
import collections; st=collections.Counter(); seen=set()
for name,targets,n,real,c,O in data:
    if n or real or np.any(np.abs(np.abs(O**2)-1)<1e-8): continue
    H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
    H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
    r=analyze(H1,H2,L=4,trials=1)
    if r[1]: continue
    key=c
    if key in seen: continue
    seen.add(key)
    # elementary test: fixed points of loxodromic words up to length 4
    W=[(w,m) for w,m in words([H1,H2],4) if loxodromic(m) and abs(m[1][0])>1e-10]
    pts=[]
    for w,m in W:
        pp,pm,mu=fixmu(m); pts+= [pp,pm]
    distinct=[]
    for p in pts:
        if all(abs(p-q)>1e-6 for q in distinct): distinct.append(p)
    r6=analyze(H1,H2,L=6,trials=2)
    print(name,[round(t,3) for t in targets],'loxo words',len(W),'distinct fixed pts',len(distinct),'L6:',r6,flush=True)
