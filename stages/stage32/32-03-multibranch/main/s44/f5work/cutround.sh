#!/bin/bash
# usage: cutround.sh N  ; collects /tmp/rg_*/*.err into witness rows /home/user/s44/fast/big_cutN.pkl
N=$1; ls /tmp/rg_*/c_*.err 2>/dev/null > /tmp/errlist_$N
cat /tmp/errlist_$N | xargs -P4 -n4 python3 cutpts.py | sort -u > /tmp/wpts_$N.txt
wc -l < /tmp/wpts_$N.txt
python3 - $N <<'PY'
import pickle,subprocess,sys
N=sys.argv[1]
cls=pickle.load(open('/home/user/s44/f4p/clusters.pkl','rb'))
inp=open(f'/tmp/wpts_{N}.txt').read()
out=subprocess.run(['/home/user/s44/fast/fev','/home/user/s44/fast/ev.txt'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
rows=[]; tn=0
for l in out:
    if ' :' not in l: continue
    a,b=l.split(' :'); x=tuple(map(int,a.split())); d={int(k):int(v) for k,v in (t.split(':') for t in b.split())}
    if sum(d.values())<0: tn+=1; print('TOTNEG',x)
    if any(sum(d.get(g,0) for g in c)<0 for c in cls): rows.append((x,d))
pickle.dump(rows,open(f'/home/user/s44/fast/big_cut{N}.pkl','wb')); print('rows',len(rows),'totneg',tn)
PY
