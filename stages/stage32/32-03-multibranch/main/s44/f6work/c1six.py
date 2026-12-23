import random,subprocess,sys
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); CM=int(sys.argv[3]); SM=int(sys.argv[4])
def walls(c):
    import itertools
    return set(2*sum(e*x for e,x in zip(sg,c))-2 for sg in itertools.product((1,-1),repeat=4))
pts=[]
while len(pts)<N:
    c=sorted(random.randint(1,CM) for _ in range(4)); s=2*random.randint(0,SM); t=2*random.randint(0,SM)
    pts.append((s,t)+tuple(c))
inp='\n'.join(' '.join(map(str,p)) for p in pts)
out=subprocess.run(['./fevn','ev6.txt','6'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
offneg=0; onneg=0; on=0
for p,l in zip(pts,out):
    v=int(l.split(': ')[1].split()[0]); s,t=p[:2]
    w=(s>=2 and t>=2 and (s+t) in walls(p[2:]))
    on+=w
    if v<0:
        if w: onneg+=1
        else: offneg+=1; print('OFFWALL NEG',p,v,flush=True)
print('points',len(pts),'onwall',on,'neg on wall',onneg,'neg off wall',offneg)
