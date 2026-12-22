import subprocess, itertools, pickle, sys
from collections import defaultdict
S=int(sys.argv[1]); CM=int(sys.argv[2]); PART=int(sys.argv[3]); NP=int(sys.argv[4])
def onwall(s,t,c):
    W={2*(a*c[0]+b*c[1]+d*c[2])-2 for a in (1,-1) for b in (1,-1) for d in (1,-1)}
    return s+t in W and s>0 and t>0
rows=[]
for c in list(itertools.combinations_with_replacement(range(1,CM+1),3))[PART::NP]:
    out=subprocess.run(['/home/user/s44/f4/latc2','/home/user/s44/f4/sk4.txt',str(S+2)]+[str(x) for x in c],capture_output=True,text=True).stdout
    M=defaultdict(int)
    for l in out.split('\n'):
        if l: g,s,t,v=map(int,l.split()); M[(g,s,t)]=v
    gs=sorted({k[0] for k in M})
    for s in range(0,S+1,2):
        for t in range(0,S+1,2):
            if onwall(s,t,c): continue
            d={}
            for g in gs:
                v=M.get((g,s+1,t+1),0)-M.get((g,s,t),0)
                if v: d[g]=v
            if any(v<0 for v in d.values()): rows.append(((s,t)+c,d))
    pickle.dump(rows,open(f'dense_{S}_{CM}_{PART}.pkl','wb'))
print(len(rows))
