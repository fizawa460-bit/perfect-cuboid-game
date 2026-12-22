import pickle,subprocess,random,sys
cls=pickle.load(open('/home/user/s44/f4p/clusters.pkl','rb'))
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
def onwall(p):
    s,t,a,b,c=p
    if s<2 or t<2: return False
    return any(s+t==2*(x*a+y*b+z*c)-2 for x in (1,-1) for y in (1,-1) for z in (1,-1))
pts=set()
while len(pts)<N:
    m=random.random()
    if m<0.5:
        # scaled small ray
        k=random.randint(3,14)
        c=sorted(random.randint(1,6) for _ in range(3)); s=2*random.randint(0,12); t=2*random.randint(0,12)
        p=(s*k,t*k,c[0]*k,c[1]*k,c[2]*k)
        # perturb
        p=tuple(max(0 if i<2 else 1,v+random.choice((-2,0,0,2))*(1 if i<2 else 0)+ (random.choice((-1,0,0,1)) if i>=2 else 0)) for i,v in enumerate(p))
    else:
        c=sorted(random.randint(1,40) for _ in range(3)); s=2*random.randint(0,110); t=2*random.randint(0,110); p=(s,t)+tuple(c)
    c=sorted(p[2:]); p=p[:2]+tuple(c)
    if p[2]<1 or onwall(p): continue
    pts.add(p)
inp='\n'.join(' '.join(map(str,x)) for x in pts)
out=subprocess.run(['./fev','ev.txt'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
rows=[]; neg=0; totneg=0
for l in out:
    a,b=l.split(' :')
    x=tuple(map(int,a.split())); d={int(k):int(v) for k,v in (t.split(':') for t in b.split())}
    if sum(d.values())<0: totneg+=1
    if any(sum(d.get(g,0) for g in c)<0 for c in cls): rows.append((x,d)); neg+=1
print('points',len(pts),'clusterneg',neg,'TOTALNEG',totneg)
pickle.dump(rows,open(f'big_{sys.argv[1]}.pkl','wb'))
