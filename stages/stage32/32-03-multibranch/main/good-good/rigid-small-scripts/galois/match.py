import json,pickle,glob,collections
D=pickle.load(open('/home/claude/klein/certsig.pkl','rb'))
def find(nm,tg,sg):
    tgk=tuple(round(x/1e4,4) for x in tg)
    best=None
    for (n2,t2,s2),v in D.items():
        if n2!=nm: continue
        if any(abs(a-b)>2e-4 for a,b in zip(t2,tgk)): continue
        if len(s2)==len(sg) and all(abs(a-b)<=2 for a,b in zip(s2,sg)):
            ints=[x for x in v if isinstance(x,int)]
            r=min(ints) if ints else v[0]
            if best is None or (isinstance(r,int) and (not isinstance(best,int) or r<best)): best=r
    return best
out=[]
for f in sorted(glob.glob('/home/claude/klein/gal/b*.json')):
    for nm,tg,classes in json.load(open(f)):
        for rsig,conj in classes:
            res=[find(nm,t2,s2) for t2,s2 in conj]
            ints=[r for r in res if isinstance(r,int)]
            out.append((nm,tuple(tg),tuple(rsig),min(ints) if ints else (res if conj else 'totally real')))
C=collections.Counter()
for o in out:
    r=o[3]
    C['all' if isinstance(r,int) and r<=7 else 'n<=9' if isinstance(r,int) and r<=11 else 'big' if isinstance(r,int) else str(r)[:40]]+=1
print(C)
pickle.dump(out,open('/home/claude/klein/gal/out.pkl','wb'))
for o in out:
    if not isinstance(o[3],int) and o[3]!='totally real': print(o)
