# per-structure diagonal running sums
import subprocess,sys
EV,NX,SK,SM=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); cs=[tuple(map(int,x.split(','))) for x in sys.argv[5:]]
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); Ln=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: Ln.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(Ln); pts+=Ln
out=subprocess.run(['./fevng',EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={}
for p,l in zip(pts,out):
    val[p]={int(x.split(':')[0]):int(x.split(':')[1]) for x in l.split('|')[1].split()}
badstr={}; negpt=set()
for Ln in lines:
    run={}
    for p in Ln:
        for g,v in val[p].items():
            if v<0: negpt.add(g)
            run[g]=run.get(g,0)+v
            if run[g]<0: badstr.setdefault(g,(p,run[g]))
print(SK.split('/')[-1],'structures with some negative Δ_G here',len(negpt),'structures with a negative running sum',len(badstr),list(badstr.items())[:5])
