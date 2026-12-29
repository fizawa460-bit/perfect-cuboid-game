# List the leafZ1 / leafZ2 configurations of row2 n=p+3 (copied enumerator r2np3.py from #1985).
import sys, importlib.util as u
s=u.spec_from_file_location('r','r2np3.py'); r=u.module_from_spec(s); s.loader.exec_module(r)
for s1 in r.sides(2):
  for s2 in r.sides(3):
    L1,L2=r.comps(1,s1),r.comps(2,s2)
    o=r.analyze(L1,L2,1,3,4,11,17,LP=True)
    for k in ('leafZ1','leafZ2'):
      for c in o.get(k,[]): print(k,tuple(s1),tuple(s2),c[1],c[2],'steiner',c[3])
