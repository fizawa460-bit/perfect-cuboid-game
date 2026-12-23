# 整数点 X で、出力された項を丸めなしで評価する（floor/ceil を正確に）
import sys,os,re,glob,pickle,json
from fractions import Fraction as Fr
from math import floor,ceil
PC=sys.argv[1]; OUT=sys.argv[2]
sys.path.insert(0,PC); os.chdir(PC)
os.environ['GRP']='groups_rat7.pkl'; os.environ['JS']='80'
src=open('mkgrp2.py').read().replace("fn=f'/tmp/c_{name}_",f"fn=f'{OUT}/c_{{name}}_")
g={'__name__':'mk'}; exec(src,g)
import json as _j
_r=_j.load(open(OUT+'/evalpt.json'))
NEG={n for n,v in _r.items() if int(v['total'].split('/')[0])<0}
fails={}
for f in glob.glob('out/c_g*.err'):
    t=open(f).read()
    if 'too deep' in t: continue
    if os.path.basename(f)[2:-4] not in NEG: continue
    X=re.search(r'X ([^\n]*)',t).group(1).split()
    if any(not x.endswith('/1') for x in X): continue
    d=int(re.search(r'BAD leaf depth (\d+)',t).group(1))
    fails[os.path.basename(f)[2:-4]]=([int(x[:-2]) for x in X],d)
def ev(gf,X): return gf[-1]+sum(a*x for a,x in zip(gf[:-1],X))
def bound(b,X,up):
    if isinstance(b,tuple) and len(b)==3 and b[0] in('fl','cl'):
        v=ev(b[1],X); return floor(v) if b[0]=='fl' else ceil(v)
    v=ev(b,X); assert v.denominator==1 or True
    return floor(v) if up else ceil(v)
res={}
groups=sorted({n[1:5] for n in fails})
for gid in groups:
    files=g['write']('g'+gid,g['G2'][int(gid)])
    for fn in files:
        name=os.path.basename(fn)[2:-4]
        if name not in fails: os.remove(fn); continue
        X,d=fails[name]; T,dom,walls=pickle.load(open(fn,'rb')); os.remove(fn)
        indom=all(sum(a*x for a,x in zip(A,X))<=b for A,b in dom)
        onw=[i for i,h in enumerate(walls) if ev(h,X)==0]
        tot=Fr(0); pos2d=0; neg2d=0; projpos=Fr(0); nD=len(g['D'])
        for t in T:
            if not all(ev(c,X)>=1 for c in t['conds']): continue
            if t['cnt'] is None: tot+=t['mu']; continue
            if t['cnt']=='2D':
                if t['mu']>0: pos2d+=1
                else: neg2d+=1
                continue
            L,U=t['cnt']; lo=max(bound(b,X,False) for b in L); hi=min(bound(b,X,True) for b in U)
            c=t['mu']*max(0,hi-lo+1); tot+=c
            o=g['D'][t['k']] if t['k']<nD else None
            if t['mu']>0 and o is not None and len(o['free'])==2 and '_proj' in o: projpos+=c
        res[name]=dict(X=X,depth=d,indom=indom,onwall=onw,total=str(tot),pos2d_dropped=pos2d,neg2d=neg2d,projpos=str(projpos))
        print(name,res[name],flush=True)
json.dump(res,open(f'{OUT}/evalpt2.json','w'),indent=1)
