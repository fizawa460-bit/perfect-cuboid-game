# 負の候補点を元の数え方で数え直す: (a) 格子の直接数え上げ latc2, (b) ev5.py の事象からの数え上げ（d5.pkl）
import sys,os,json,pickle,subprocess
from fractions import Fraction as Fr
from collections import defaultdict
F5=sys.argv[1]; OUT=sys.argv[2]
sys.path.insert(0,F5); import ev5
D=pickle.load(open(F5+'/pcjob/d5.pkl','rb')); G,_=pickle.load(open(F5+'/pcjob/groups_rat7.pkl','rb'))
byg=defaultdict(list)
for o in D: byg[o['g']].append(o)
r=json.load(open(OUT+'/evalpt2.json'))
neg={n:v for n,v in r.items() if int(v['total'].split('/')[0])<0}
cache={}
def lat(s,t,c):
    key=(max(s,t)+2,)+tuple(c)
    if key not in cache:
        o=subprocess.run([OUT+'/latc2',F5+'/sk4.txt',str(key[0])]+[str(x) for x in c],capture_output=True,text=True).stdout
        M=defaultdict(int)
        for l in o.split('\n'):
            if l: g,a,b,v=map(int,l.split()); M[(g,a,b)]=v
        cache[key]=M
    return cache[key]
res={}
for n,v in sorted(neg.items()):
    gid=int(n[1:5]); rr=[int(ch) for ch in n[-5:]]; X=v['X']
    sig=2*X[0]+rr[0]; tau=2*X[1]+rr[1]; c=[2*X[2+i]+rr[2+i] for i in range(3)]
    s,t=2*sig,2*tau
    M=lat(s,t,c)
    dl=Fr(0); de=Fr(0); per={}
    for h,w in G[gid].items():
        a=M.get((h,s+1,t+1),0)-M.get((h,s,t),0)
        b=sum((-o['w']*ev5.cnt(o,(s,t)+tuple(c)) if o['kind']=='END' else o['w']*ev5.cnt(o,(s+1,t+1)+tuple(c))) for o in byg[h])
        dl+=w*a; de+=w*b
        if a or b: per[h]=(a,b)
    onw=(s+t) in {2*(p*c[0]+q*c[1]+u*c[2])-2 for p in (1,-1) for q in (1,-1) for u in (1,-1)} and s>0 and t>0
    res[n]=dict(stc=[s,t]+c,lattice=str(dl),events=str(de),agree=(dl==de),onwall=onw,per=per)
    print(n,s,t,c,'lattice',dl,'events',de,'onwall',onw,flush=True)
json.dump(res,open(OUT+'/direct.json','w'),indent=1,default=str)
