import sys,os,pickle,subprocess
from fractions import Fraction as Fr
from collections import defaultdict
F5=sys.argv[1]; LAT=sys.argv[2]
sys.path.insert(0,F5); import ev5
D=pickle.load(open(F5+'/pcjob/d5.pkl','rb')); G=pickle.load(open(F5+'/pcjob/groups_comb.pkl','rb'))[0][2000]
byg=defaultdict(list)
for o in D: byg[o['g']].append(o)
for arg in sys.argv[3:]:
    s,t,c1,c2,c3=map(int,arg.split(',')); c=[c1,c2,c3]
    o=subprocess.run([LAT,F5+'/sk4.txt',str(max(s,t)+2)]+[str(x) for x in c],capture_output=True,text=True).stdout
    M=defaultdict(int)
    for l in o.split('\n'):
        if l: g,a,b,v=map(int,l.split()); M[(g,a,b)]=v
    dl=Fr(0); de=Fr(0)
    for h,w in G.items():
        dl+=w*(M.get((h,s+1,t+1),0)-M.get((h,s,t),0))
        de+=w*sum((-o['w']*ev5.cnt(o,(s,t)+tuple(c)) if o['kind']=='END' else o['w']*ev5.cnt(o,(s+1,t+1)+tuple(c))) for o in byg[h])
    print(s,t,c,'lattice',dl,float(dl),'events',de,float(de),flush=True)
