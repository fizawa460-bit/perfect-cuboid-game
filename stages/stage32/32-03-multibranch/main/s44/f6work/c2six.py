import subprocess,random,sys,itertools
random.seed(int(sys.argv[1])); NC=int(sys.argv[2]); CM=int(sys.argv[3])
fails=0; tot=0; worst=None
allpts=[]; cs=[]
for _ in range(NC):
    c=tuple(sorted(random.randint(1,CM) for _ in range(4)))
    W=sorted(h for h in set(2*sum(e*x for e,x in zip(sg,c))-2 for sg in itertools.product((1,-1),repeat=4)) if h>=4)
    S=max(W)+4; pts=set()
    for s in range(0,S+1,2):
        pts.add((s,0)); pts.add((0,s))
        for h in W:
            t=h-s
            if t>=2 and s>=2: pts.add((s,t))
    cs.append((c,sorted(pts)))
inp='\n'.join(f"{s} {t} "+' '.join(map(str,c)) for c,P in cs for s,t in P)
out=subprocess.run(['./fevn','ev6.txt','6'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
k=0
for c,P in cs:
    V={}
    for (s,t) in P:
        V[(s,t)]=int(out[k].split(': ')[1].split()[0]); k+=1
    acc={}
    for (x,y),v in V.items():
        if x==0 or y==0: acc[(x,y)]=acc.get((x,y),0)+v
    for (x,y),v in V.items():
        if x>=2 and y>=2:
            q=(x,0) if y<=x else (0,y); acc[q]=acc.get(q,0)+min(0,v)
    for q,a in acc.items():
        tot+=1
        if a<0: fails+=1; print('FAIL',c,q,a,flush=True)
print('6 faces claim2: c tested',NC,'axis points',tot,'fails',fails)
