import subprocess,sys,re
from collections import Counter
EV,NX,SK,SM,MODE=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]; cs=[tuple(map(int,x.split(','))) for x in sys.argv[6:]]
L=[l.split() for l in open(SK)]; E=[Counter(l[1:]) for l in L]
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); Ln=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: Ln.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(Ln); pts+=Ln
out=subprocess.run(['./fevng',EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
val={p:{int(x.split(':')[0]):int(x.split(':')[1]) for x in l.split('|')[1].split()} for p,l in zip(pts,out)}
rows=[]
for Ln in lines:
    run={}
    for p in Ln:
        for g,v in val[p].items(): run[g]=run.get(g,0)+v
        if any(v<0 for v in run.values()): rows.append(dict(run))
X=sorted(set(g for r in rows for g,v in r.items() if v<0))
Y=[g for g in range(len(L)) if g not in X]
def near(x,y): return sum((E[x]-E[y]).values())==1 and sum((E[y]-E[x]).values())==1
pairs=[(x,y) for x in X for y in Y if (MODE=='all' or near(x,y))]
print('negative structures',len(X),'rows',len(rows),'allowed pairs',len(pairs))
byx={}
for x,y in pairs: byx.setdefault(x,[]).append(y)
lp=['min: '+' + '.join(f'w_{x}_{y}' for x,y in pairs)+';']
infeas=0
for k,r in enumerate(rows):
    for x,v in r.items():
        if v<0:
            terms=[f'{r[y]} w_{x}_{y}' for y in byx.get(x,[]) if r.get(y,0)>0]
            if not terms: infeas+=1; continue
            lp.append(f'c{k}_{x}: '+' + '.join(terms)+f' >= {-v};')
for y in Y:
    t=[f'w_{x}_{y}' for x,yy in pairs if yy==y]
    if t: lp.append(f'cap_{y}: '+' + '.join(t)+' <= 1;')
print('negative entries with no allowed payer',infeas)
open('pair5.lp','w').write('\n'.join(lp)+'\n')
o=subprocess.run(['lp_solve','-S3','pair5.lp'],capture_output=True,text=True).stdout
print(o.strip().split('\n')[0][:200])
sol=[(a,float(b)) for a,b in re.findall(r'^(w_\d+_\d+)\s+(\S+)',o,re.M) if float(b)>1e-9]
print('nonzero weights',len(sol),'distinct weight values',sorted(set(round(b,4) for a,b in sol))[:12])
