import subprocess,itertools,sys
from collections import defaultdict
SK,K,RM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
def typ(e):
    u,v=sorted(e, key=lambda c:(c not in 'ab',c))
    if u in 'ab' and v in 'ab': return u+v
    if u in 'ab': return u+'j'
    return 'jj' if u==v else 'jk'
L=[l.split() for l in open(SK)]
types=sorted({typ(e) for l in L for e in l[1:]})
for ty in types:
    fn=f'mk_{ty}.txt'
    with open(fn,'w') as f:
        for l in L:
            for i,e in enumerate(l[1:]):
                if typ(e)==ty: f.write(' '.join([l[0]]+l[1:]+[e])+'\n')
    stat=defaultdict(lambda:[0,0]); ex=[]
    for r in itertools.combinations_with_replacement(range(1,RM+1),K):
        o=subprocess.run(['./ccountr',fn,str(K),str(SM)]+list(map(str,r)),capture_output=True,text=True).stdout.split()
        C=defaultdict(int)
        for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
        par=sum(r)%2
        for s in range(SM+1):
            for t in range(SM+1):
                if (s+t)%2!=par or (s%2==0 and t%2==0): continue
                P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1))
                k='odd-odd' if s%2 and t%2 else 'mixed'; stat[k][0]+=1; stat[k][1]+=P<0
                if P<0 and len(ex)<3: ex.append((r,s,t,P))
    print(ty, dict(stat), ex)
