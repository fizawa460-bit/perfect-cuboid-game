# Exact (Fraction) check of the y-count weights with rational parameters; prints max per class and argmax configs.
import json
from fractions import Fraction as Fr
from lpy import ycands
p=dict(s=Fr(2,5),x=Fr(2,5),u=Fr(1,5),t=Fr(0),y1=Fr(-2),y2=Fr(8,5),y3=Fr(-1,5),z=Fr(7,10),zc=Fr(12,5))
def fanw(j,pat,bsm): return max(c0+sum(v*p[k] for k,v in co.items()) for c0,co in ycands(j,pat,bsm))
def weight(deg,conf):
    tot=Fr(0)
    for f in conf:
        tot+= Fr(6-int(deg),2) if f[0]=='int' else fanw(f[0],f[1],deg=='8')
    return tot
if __name__=='__main__':
  C=json.load(open('confsRun.json'))
  best={}
  for deg in ('8','4'):
      for conf,m,_ in C[deg]:
          w=weight(deg,conf)
          hasC=any((f[0]=='int' and f[1]>0) or (f[0]!='int' and 'C' in f[1]) for f in conf)
          shell=(deg=='8' and not hasC)
          for n in ([1]+list(range(2,m+1)) if shell else [1]):
              if n not in best or w>best[n][0]: best[n]=(w,[conf])
              elif w==best[n][0]: best[n][1].append(conf)
  for n in sorted(best):
      w,cs=best[n]; print("class",n if n>1 else "floor(all)", "max y-weight",w,"=",float(w),"#argmax",len(cs),"e.g.",cs[:3])
