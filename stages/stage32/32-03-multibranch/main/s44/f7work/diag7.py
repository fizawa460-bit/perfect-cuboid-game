import subprocess,itertools,sys,json,os
CM,SM,NP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
from multiprocessing import Pool
OUT='diag7.jsonl'
def work(c):
    o=subprocess.run(['./ccount2','sk6.txt','5',str(SM+1)]+list(map(str,c)),capture_output=True,text=True).stdout.split('\n')
    C={}
    for l in o:
        if l: s,t,v=l.split(); C[(int(s),int(t))]=int(v)
    D=lambda s,t: C[(s+1,t+1)]-C[(s,t)]
    neg=[];zer=[];dneg=0;npts=0
    for d in range(-SM,SM+1,2):
        s,t=max(d,0),max(-d,0); acc=0; nz=False
        while s<=SM and t<=SM:
            v=D(s,t); acc+=v; npts+=1; dneg+=v<0; nz=nz or v!=0
            if acc<0: neg.append((s,t,acc))
            elif acc==0 and nz: zer.append((s,t))
            s+=2;t+=2
    return {'c':c,'points':npts,'delta_neg':dneg,'running_neg':neg[:20],'n_running_neg':len(neg),'running_zero':zer[:20],'n_zero':len(zer)}
if __name__=='__main__':
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT): done.add(tuple(json.loads(l)['c']))
    todo=[c for c in itertools.combinations_with_replacement(range(1,CM+1),5) if c not in done]
    todo.sort(key=sum)
    with Pool(NP) as p, open(OUT,'a') as f:
        for r in p.imap_unordered(work,todo):
            f.write(json.dumps(r)+'\n'); f.flush()
    R=[json.loads(l) for l in open(OUT)]
    print('c sets',len(R),'running sums',sum(r['points'] for r in R),'negative',sum(r['n_running_neg'] for r in R),'zero',sum(r['n_zero'] for r in R),'Delta<0 points',sum(r['delta_neg'] for r in R))
