import json, sys
from fractions import Fraction as Fr
from lpK2 import cands, P, h
def run(confs_file,p,top=15):
    C=json.load(open(confs_file)); res={}
    for deg in ('8','4'):
        vals=[]
        for conf in C[deg]:
            tot=Fr(0); parts=[]
            for f in conf:
                if f[0]=='int': w=h*(6-int(deg))+f[1]
                else: w=max(c0+sum(v*p[k] for k,v in co.items()) for c0,co in cands(f[0],f[1],deg=='8'))
                tot+=w; parts.append((tuple(f),str(w)))
            vals.append((tot,parts))
        vals.sort(key=lambda v:-v[0]); res[deg]=vals[0][0]
        print("deg",deg,"max",vals[0][0],float(vals[0][0]))
        for v in vals[:top]: print("  ",v[0],v[1])
    return res
if __name__=="__main__":
    p={k:Fr(v) for k,v in (a.split('=') for a in sys.argv[2:])}
    for k in P: p.setdefault(k,Fr(0))
    run(sys.argv[1],p)
