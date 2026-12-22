import pickle,subprocess,random,sys
cls=pickle.load(open('/home/user/s44/f4p/clusters.pkl','rb'))
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
def onwall(p):
    s,t,a,b,c=p
    if s<2 or t<2: return False
    return any(s+t==2*(x*a+y*b+z*c)-2 for x in (1,-1) for y in (1,-1) for z in (1,-1))
pts=set()
while len(pts)<N:
    K=random.choice((300,1000,3000))
    dirn=[random.randint(0,4) for _ in range(5)]   # ray direction
    base=[random.randint(0,6) for _ in range(5)]
    p=[base[i]+K*dirn[i] for i in range(5)]
    p[0]=2*p[0]; p[1]=2*p[1]
    c=sorted(max(1,x) for x in p[2:]); p=tuple(p[:2])+tuple(c)
    if onwall(p): continue
    pts.add(p)
inp='\n'.join(' '.join(map(str,x)) for x in pts)
out=subprocess.run(['./fev','ev.txt'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
rows=[]; totneg=0
for l in out:
    a,b=l.split(' :')
    x=tuple(map(int,a.split())); d={int(k):int(v) for k,v in (t.split(':') for t in b.split())}
    if sum(d.values())<0: totneg+=1; print('TOTNEG',x)
    if any(sum(d.get(g,0) for g in c)<0 for c in cls): rows.append((x,d))
print('points',len(pts),'clusterneg',len(rows),'TOTALNEG',totneg)
pickle.dump(rows,open(f'big_L{sys.argv[1]}.pkl','wb'))
