import sys,pickle
from collections import defaultdict
F5=sys.argv[1]; gid=int(sys.argv[2]); p=list(map(int,sys.argv[3:8]))
sys.path.insert(0,F5); import ev5
D=pickle.load(open(F5+'/pcjob/d5.pkl','rb')); G,_=pickle.load(open(F5+'/pcjob/groups_rat7.pkl','rb'))
s,t=p[0],p[1]; c=tuple(p[2:])
tot=0
for o in D:
    if o['g'] not in G[gid]: continue
    v=(-o['w']*ev5.cnt(o,(s,t)+c)) if o['kind']=='END' else o['w']*ev5.cnt(o,(s+1,t+1)+c)
    tot+=G[gid][o['g']]*v
print(gid,p,'ev5 Delta_G =',tot)
