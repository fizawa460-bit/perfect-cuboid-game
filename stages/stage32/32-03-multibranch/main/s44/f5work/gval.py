import pickle,sys,subprocess
from fractions import Fraction as Fr
G,_=pickle.load(open(sys.argv[1],'rb')); gid=int(sys.argv[2])
inp=sys.stdin.read()
out=subprocess.run(['/home/user/s44/fast/fev','/home/user/s44/fast/ev.txt'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
for l in out:
    a,b=l.split(' :'); d={int(k):int(v) for k,v in (t.split(':') for t in b.split())}
    v=sum(float(w)*d.get(h,0) for h,w in G[gid].items())
    print(a, round(v), {h:d.get(h,0) for h in G[gid]})
