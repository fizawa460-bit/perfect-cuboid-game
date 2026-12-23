import random,subprocess,sys,itertools
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); CM=int(sys.argv[3])
pts=[]
while len(pts)<N:
    c=sorted(random.randint(1,CM) for _ in range(4))
    W=sorted(h for h in set(2*sum(e*x for e,x in zip(sg,c))-2 for sg in itertools.product((1,-1),repeat=4)) if h>=4)
    if not W: continue
    h=random.choice(W); s=2*random.randint(1,h//2-1); t=h-s
    if t>=2: pts.append((s,t)+tuple(c))
inp='\n'.join(' '.join(map(str,p)) for p in pts)
out=subprocess.run(['./fevn','ev6.txt','6'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
neg=[(int(l.split(': ')[1].split()[0]),p) for p,l in zip(pts,out) if int(l.split(': ')[1].split()[0])<0]
print('wall points',len(pts),'negative',len(neg)); print(sorted(neg)[:8])
