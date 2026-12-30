import itertools
# components: (leg, name, kind) kind in {'Z','s1','s2'}
def legs(t,j):
    return [(j,'Z','Z'),(j,'Y','s2')] if t=='I' else [(j,'Z','Z'),(j,'Y','s1'),(j,"Y'",'s1')]
def degseqs(m):
    if m>=5:
        return [t for t in itertools.product(range(1,m),repeat=m) if sum(t)<=2*m-2]
    if m==2: return [(1,1)]
    if m==3: return sorted(set(itertools.permutations((1,1,1))))+sorted(set(itertools.permutations((2,1,1))))
    if m==4:
        out=set()
        for ms in [(1,1,1,1),(2,1,1,1),(2,2,1,1),(3,1,1,1)]:
            out|=set(itertools.permutations(ms))
        return sorted(out)
rows={'row6':dict(D=2,tot=4),'row34':dict(D=3,tot=4)}
res={}
for t1,t2 in [('I','I'),('I','II'),('II','I'),('II','II')]:
    L1,L2=legs(t1,1),legs(t2,2)
    # matchings: injective partial maps L1->L2
    for k in range(0,min(len(L1),len(L2))+1):
        for A in itertools.combinations(range(len(L1)),k):
            for B in itertools.permutations(range(len(L2)),k):
                pairs=list(zip(A,B))
                S=[]
                for a,b in pairs: S.append(('sh',L1[a],L2[b]))
                for i,c in enumerate(L1):
                    if i not in A: S.append(('u1',c))
                for i,c in enumerate(L2):
                    if i not in B: S.append(('u2',c))
                m=len(S)
                if m<2: continue
                for ds in degseqs(m):
                    for rname,r in rows.items():
                        d1=sum(4-d for x,d in zip(S,ds) if x[0]=='u1')
                        d2=sum(4-d for x,d in zip(S,ds) if x[0]=='u2')
                        if d1>r['D'] or d2>r['D'] or d1+d2>r['tot']: verdict='count'
                        else:
                            leaf_ms=any(x[0]=='sh' and d==1 and ((x[1][2]=='Z')!=(x[2][2]=='Z')) for x,d in zip(S,ds))
                            if leaf_ms: verdict='leafMS'
                            else:
                                mm=any(x[0]=='sh' and x[1][2]=='Z' and x[2][2]=='Z' for x in S)
                                verdict='open-MM' if mm else 'open'
                        key=(t1,t2,tuple(pairs))
                        res.setdefault((rname,verdict),[]).append((t1,t2,[ (L1[a][1]+'='+L2[b][1]) for a,b in pairs],ds,[x[0] for x in S]))
for k,v in sorted(res.items()):
    print(k,len(v))
for rname in rows:
  for vv in ['open','open-MM']:
    print('=====',rname,vv)
    seen=set()
    for t1,t2,pr,ds,kinds in res.get((rname,vv),[]):
        key=(t1,t2,tuple(pr))
        print(t1,t2,pr,list(zip(kinds,ds)))

print('\n===== summary with the extra-zero principle for main-main (deg(zeta)=1) =====')
for rname in rows:
    mm=res.get((rname,'open-MM'),[])
    d1=[c for c in mm if c[3][0]==1]
    d2=[c for c in mm if c[3][0]!=1]
    print(rname,'MM total',len(mm),'deg(zeta)=1:',len(d1),'deg(zeta)>=2:',len(d2))
    for c in d2: print('   remains:',c[0],c[1],c[2],list(zip(c[4],c[3])))
    print(rname,'side-side open:',len(res.get((rname,'open'),[])))
