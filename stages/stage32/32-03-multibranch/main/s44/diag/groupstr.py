import subprocess,sys,pickle
EV,NX,SK,SM,MODE=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]; cs=[tuple(map(int,x.split(','))) for x in sys.argv[6:]]
L=[l.split() for l in open(SK)]
def key(e):
    if MODE=='core': return tuple(sorted(x for x in e if 'a' not in x and 'b' not in x))
    if MODE=='nab': return (sum(1 for x in e if 'a' in x), sum(1 for x in e if 'b' in x), tuple(sorted(x for x in e if 'a' not in x and 'b' not in x)))
    if MODE=='afaces': return (tuple(sorted(x for x in e if 'a' in x)), tuple(sorted(x for x in e if 'b' in x)))
K=[key(l[1:]) for l in L]; hasab=[('ab' in l[1:]) for l in L]
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); Ln=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: Ln.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(Ln); pts+=Ln
out=subprocess.run(['./fevng',EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={}
for p,l in zip(pts,out):
    d={}
    for x in l.split('|')[1].split():
        g,v=map(int,x.split(':'))
        if not hasab[g]: d[K[g]]=d.get(K[g],0)+v
    val[p]=d
bad={}
for Ln in lines:
    run={}
    for p in Ln:
        for k,v in val[p].items():
            run[k]=run.get(k,0)+v
            if run[k]<0: bad.setdefault(k,(p,run[k]))
ng=len(set(K[g] for g in range(len(L)) if not hasab[g]))
print(SK.split('/')[-1],MODE,'groups (no a-b)',ng,'groups with a negative running sum',len(bad),list(bad.items())[:2])
