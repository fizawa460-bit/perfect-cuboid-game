# deg zeta=1 MM count (ROW346-WW-NP4 "数え"), general r. Requires all sides shared, each adjacent (via Steiner only) to the central room.
import itertools,ast,sys,collections
R=int(sys.argv[1]); rows=sys.argv[2:]
def crange(e): return [0] if e==1 else list(range(e-1,2*e-1))
def isprime(p): return p>2 and all(p%q for q in range(2,int(p**.5)+1))
def base(p,row):
    if row=='row6': return 2*p+2*R-2-(p+R)//2-(p-1)
    return 2*p+2*R-2-(p+R)//2-(p-1)//2
def worst(sides,row):
    best=None
    for cs in itertools.product(*[[(c1,c2) for c1 in crange(a) for c2 in crange(b)] for a,b in sides]):
        T=0;D1=D2=0
        for (a,b),(c1,c2) in zip(sides,cs):
            s1=4*a+1-c1; s2=4*b+1-c2
            T+= 4 if (a,b)==(1,1) else min(s1,s2)
            D1+=c1; D2+=c2
        need=T-(2 if row=='row6' else 1)+min(D1,D2)
        if best is None or need>best[0]: best=(need,cs,T,D1,D2)
    return best
for row in rows:
    print(row)
    res=collections.Counter()
    for line in open('shapes_%s_%d.txt'%(row,R)):
        v,s1,s2,edges,S,ns=ast.literal_eval(line)
        if v!='open-MM': continue
        z=[i for i,x in enumerate(S) if x[1]=='Z/Z'][0]
        if S[z][3]!=1: continue
        ok=all(x[0]=='sh' for x in S)
        sides=tuple(sorted(x[2] for x in S if x[1]!='Z/Z'))
        if not ok:
            print('  NOT all shared:',S); continue
        b=worst(sides,row)
        pm=[p for p in range(3,400) if isprime(p) and base(p,row)>b[0]][0]
        res[(sides,pm,b[0],b[2])]+=1
    for k,v in sorted(res.items(),key=lambda t:-t[0][1]): print('  ',v,'sides',k[0],'need>',k[2],'T',k[3],'-> p>=',k[1])
