# Lemma N filter: in each leg, no own side lies strictly on the path from the leg's main to another own side.
import ast,sys,collections
def comps_of(S):
    # returns for each terminal i the list of (leg, kind) it holds
    res=[]
    for t,nm,e,dg in S:
        if t=='sh':
            a,b=nm.split('/'); res.append([(1,a),(2,b)])
        else: res.append([(int(t[1]),nm)])
    return res
def path(adj,a,b):
    prev={a:None};st=[a]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in prev: prev[y]=x; st.append(y)
    P=[];x=b
    while x is not None: P.append(x); x=prev[x]
    return P[::-1]
def nest_ok(c):
    s1,s2,edges,pairs,S,ns=c
    m=len(S); adj=collections.defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    C=comps_of(S)
    for leg in (1,2):
        own=[i for i in range(m) if any(l==leg for l,_ in C[i])]
        z=[i for i in own if (leg,'Z') in C[i]][0]
        sides=[i for i in own if i!=z]
        for y in sides:
            P=path(adj,z,y)
            if any(q in sides for q in P[1:-1]): return False
    return True
if __name__=='__main__':
    f=sys.argv[1]; cnt=collections.Counter()
    out=open(sys.argv[2],'w') if len(sys.argv)>2 else None
    for line in open(f):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line)
        mm=any(x[1]=='Z/Z' for x in c[4])
        z1=[x for x in c[4] if x[1]=='Z/Z']
        key=('MM' if mm else 'nonMM')+(('-deg%d'%z1[0][3]) if mm else '')
        ok=nest_ok(c); cnt[(key,ok)]+=1
        if ok and out: out.write(line)
    for k in sorted(cnt): print(k,cnt[k])
