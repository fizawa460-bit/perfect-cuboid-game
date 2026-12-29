import ast,collections,sys
R=[ast.literal_eval(l.strip()) for l in open('out_row34_3_adj.log') if l.startswith('((')]
mm=[r for r in R if any(x[1]=='Z/Z' for x in r[4])]
def analyze(r):
    s1,s2,edges,pairs,S,ns=r
    m=len(S); N=m+ns
    adj=collections.defaultdict(set)
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    def LP(i):
        k,name,t,d=S[i]
        if name=='Z/Z': return d<=2
        return k=='sh' and t==(1,1) and d<=2
    cells=[]
    for i in range(m): cells.append(('clean',frozenset([i])))
    seen=set()
    for a,b in edges:
        if a<m and b<m: cells.append(('edge',frozenset([a,b])))
    for x in range(m,N):
        if x in seen: continue
        comp=set();st=[x];bd=set()
        while st:
            y=st.pop()
            if y in comp: continue
            comp.add(y)
            for z in adj[y]:
                if z<m: bd.add(z)
                else: st.append(z)
        seen|=comp
        cells.append(('steiner',frozenset(bd)))
    bad=[c for c in cells if not any(LP(i) for i in c[1])]
    return bad
res=collections.Counter(); rem=[]
for r in mm:
    bad=analyze(r)
    z=[x for x in r[4] if x[1]=='Z/Z'][0][3]
    if not bad and z<=2: res['closed-h']+=1
    else:
        res['remain']+=1; rem.append((r,bad))
print(res)
pc=collections.Counter()
for r,bad in rem:
    s1,s2,edges,pairs,S,ns=r
    z=[x for x in S if x[1]=='Z/Z'][0][3]
    desc=tuple(sorted((x[0],x[2],x[3]) for x in S if x[1]!='Z/Z'))
    bd=tuple(sorted((c[0],tuple(sorted((S[i][0],S[i][2],S[i][3]) for i in c[1]))) for c in bad))
    pc[(s1,s2,z,desc,ns,bd)]+=1
for k,v in sorted(pc.items(),key=lambda kv:(kv[0][2],-kv[1])): print(v,k)
c=collections.Counter()
for r,bad in rem:
    z=[x for x in r[4] if x[1]=='Z/Z'][0][3]
    allsh=all(x[0]=='sh' and (x[1]=='Z/Z' or x[2]==(1,1)) for x in r[4])
    c[(z,allsh)]+=1
print('remaining by (deg zeta, all-shared deg1 sides):',c)
c2=collections.Counter()
for r in mm:
    if r not in [x[0] for x in rem]:
        c2[[x for x in r[4] if x[1]=='Z/Z'][0][3]]+=1
print('closed-h by deg zeta',c2)
