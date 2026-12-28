# group LP: w[X<-Y] in [0,1] for Y a one-label neighbour of X; group_X = (1 - sum_Z w[Z<-X]) R_X + sum_Y w[X<-Y] R_Y >= 0 at every row
import subprocess,sys,re
from collections import Counter
EV,NX,SK,SM=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); cs=[tuple(map(int,x.split(','))) for x in sys.argv[5:]]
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
        rows.append(dict(run))
X=sorted(set(g for r in rows for g,v in r.items() if v<0))
active=sorted(set(g for r in rows for g in r))
def near(x,y): return sum((E[x]-E[y]).values())<=2
nb={x:[y for y in active if y!=x and near(x,y)] for x in active}
pairs=[(x,y) for x in active for y in nb[x]]
print('negative structures',len(X),'active',len(active),'neighbour pairs',len(pairs),'rows',len(rows),flush=True)
# only groups that can go negative need constraints: group_X for all X in active (losing weight can make a nonneg structure's group... still >=0 since it only scales by (1-sum) >=0 and adds others' values (may be negative))
lp=['min: '+' + '.join(f'w_{x}_{y}' for x,y in pairs)+';']
seen=set(); k=0
for r in rows:
    for x in active:
        coef={}
        if r.get(x,0)!=0: coef[f'R{x}']=r[x]
        terms=[]
        const=r.get(x,0)
        for z in nb[x]:   # z takes from x: w_z_x
            if r.get(x,0)!=0: terms.append((f'w_{z}_{x}',-r[x]))
        for y in nb[x]:
            if r.get(y,0)!=0: terms.append((f'w_{x}_{y}',r[y]))
        if const>=0 and all(t[1]>=0 for t in terms): continue
        key=(x,const,tuple(sorted(terms)))
        if key in seen: continue
        seen.add(key); k+=1
        lp.append(f'g{k}: '+(' + '.join(f'{c} {v}' for v,c in terms) if terms else '0 w_dummy')+f' >= {-const};')
for x in active:
    t=[f'w_{z}_{x}' for z in nb[x]]
    if t: lp.append(f'cap{x}: '+' + '.join(t)+' <= 1;')
print('constraints',k,flush=True)
open('flip5c.lp','w').write('\n'.join(lp)+'\n')
o=subprocess.run(['lp_solve','-S3','flip5c.lp'],capture_output=True,text=True,timeout=3000).stdout
print(o.strip().split('\n')[0][:200])
sol=[(a,float(b)) for a,b in re.findall(r'^(w_\d+_\d+)\s+(\S+)',o,re.M) if float(b)>1e-9]
print('nonzero',len(sol),'values',sorted(set(round(b,4) for a,b in sol))[:15])
import pickle; pickle.dump(sol,open('flip5c_sol.pkl','wb'))
