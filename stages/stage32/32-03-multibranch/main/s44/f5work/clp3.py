import pickle, glob, subprocess, sys
from collections import defaultdict, Counter
rows=[]
for f in sorted(glob.glob('/home/user/s44/f4p/dense_26_9_*.pkl'))+sorted(glob.glob('/home/user/s44/fast/big_*.pkl')): rows+=pickle.load(open(f,'rb'))
cls=pickle.load(open('/home/user/s44/f4p/clusters.pkl','rb'))
bs=set(g for c in cls for g in c)
K=int(sys.argv[1])
need=[]  # (cluster idx, row) where cluster sum negative
fq=defaultdict(Counter)
for x,d in rows:
    for ci,c in enumerate(cls):
        v=sum(d.get(g,0) for g in c)
        if v<0:
            need.append((ci,v,d))
            for h,u in d.items():
                if h not in bs and u>0: fq[ci][h]+=u/(-v)
import os
FIX=pickle.load(open(os.environ['FIX'],'rb')) if os.environ.get('FIX') else {}
cand={ci:[h for h,_ in fq[ci].most_common(K)] for ci in range(len(cls))}
for ci,m in FIX.items(): cand[ci]=list(m.keys())
need=[q for q in need if q[0] not in FIX]
var=[(ci,h) for ci in cand for h in cand[ci]]; pid={p:i for i,p in enumerate(var)}
lines=[]; seen=set()
for ci,v,d in need:
    t=tuple((d[h],pid[(ci,h)]) for h in cand[ci] if d.get(h,0)>0)
    if not t: print("UNCOVERABLE",ci,v); continue
    mx=max(-v,max(c for c,i in t))
    key=(ci,v,t)
    if key in seen: continue
    seen.add(key)
    lines.append(" + ".join(f"{c/mx:.12g} x{i}" for c,i in t)+f" >= {-v/mx:.12g};")
byh=defaultdict(list)
for (ci,h),i in pid.items(): byh[h].append(i)
for h,l in byh.items(): lines.append(" + ".join(f"x{i}" for i in l)+" <= 1;")
for ci,m in FIX.items():
    for h,v in m.items(): lines.append(f"x{pid[(ci,h)]} = {float(v):.12g};")
open('clp3.lp','w').write("min: "+" + ".join(f"x{i}" for i in range(len(var)))+";\n"+"\n".join(f"c{i}: {l}" for i,l in enumerate(lines))+"\n")
print("vars",len(var),"cons",len(lines),flush=True)
out=subprocess.run(['lp_solve','-S4','-s4','clp3.lp'],capture_output=True,text=True).stdout
print(out[:200])
val={}
for l in out.split('\n'):
    p=l.split()
    if len(p)==2 and p[0].startswith('x'): val[int(p[0][1:])]=float(p[1])
pickle.dump((cls,var,val),open('clp3_sol.pkl','wb'))
print("nonzero",sum(1 for v in val.values() if v>1e-9))
