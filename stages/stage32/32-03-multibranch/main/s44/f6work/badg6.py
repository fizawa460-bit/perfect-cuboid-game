import random,subprocess,sys,itertools
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); CM=int(sys.argv[3]); SM=int(sys.argv[4])
def walls(c): return set(2*sum(e*x for e,x in zip(sg,c))-2 for sg in itertools.product((1,-1),repeat=4))
pts=[]
while len(pts)<N:
    c=sorted(random.randint(1,CM) for _ in range(4)); s=2*random.randint(1,SM); t=2*random.randint(1,SM)
    if s+t in walls(c): continue
    pts.append((s,t)+tuple(c))
out=subprocess.run(['./fevng','ev6.txt','6'],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
bad={}; totneg=0
for p,l in zip(pts,out):
    tot=int(l.split(': ')[1].split()[0]); totneg+=tot<0
    for x in l.split('|')[1].split():
        g,v=map(int,x.split(':'))
        if v<0: bad[g]=bad.get(g,0)+1
print('points',len(pts),'total negative',totneg,'bad structures',len(bad))
import pickle; pickle.dump(bad,open(f'bad6_{sys.argv[1]}.pkl','wb'))
