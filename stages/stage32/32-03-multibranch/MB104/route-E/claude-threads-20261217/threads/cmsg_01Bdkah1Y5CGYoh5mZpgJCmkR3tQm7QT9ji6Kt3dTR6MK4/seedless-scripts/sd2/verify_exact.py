# Exact check (Fractions) of the per-bad-vertex constants with the rational parameters found by lpK3.py.
# Run after confs.py / confsS.py (they write confs.json / confsS.json).
import lpK3, json
from fractions import Fraction as Fr
def run(f,p):
    C=json.load(open(f)); out={}
    for deg in ('8','4'):
        mx=Fr(-99); arg=None
        for conf in C[deg]:
            tot=Fr(0)
            for fn in conf:
                if fn[0]=='int': tot+=Fr(3,2)*(6-int(deg))+fn[1]
                else: tot+=max(c0+sum(v*p[k] for k,v in co.items()) for c0,co in lpK3.cands(fn[0],fn[1],deg=='8'))
            if tot>mx: mx,arg=tot,conf
        out[deg]=(mx,arg)
    return out
p0=dict(s=Fr(1,2),x=Fr(7,9),u=Fr(1,4),t=Fr(3,14),y1=Fr(-1),y2=Fr(5,3),y3=Fr(1,3),z=Fr(23,24),zc=Fr(11,6))
pS=dict(s=Fr(4,9),x=Fr(16,27),u=Fr(2,9),t=Fr(2,3),y1=Fr(-2,3),y2=Fr(14,9),y3=Fr(4,9),z=Fr(1),zc=Fr(16,9))
print("without (S):",run('confs.json',p0))
print("with (S):   ",run('confsS.json',pS))
