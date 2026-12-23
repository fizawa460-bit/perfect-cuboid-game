from numA import ev, walls
import sys
c1,c2=int(sys.argv[1]),int(sys.argv[2])
for n in [31,51,81,121,181,251,351,501]:
    c=(c1,c2,n); W=[h for h in walls(c) if h>=4]
    best=None
    for X in [n+c1, n+1, n+3, n-1, n+5]:
        if X%2: X+=1
        P=[(X,h-X) for h in W if 2<=h-X<=X]; Q=(X,0)
        res=ev([Q]+P,c)
        d=lambda r: sum(r.get(k,0) for k in ('Snf0','Snf1','Snf2'))-sum(r.get(k,0) for k in ('Enf0','Enf1','Enf2'))
        dQ=d(res[0]); dP=[d(r) for r in res[1:]]
        full=dQ+sum(min(0,x) for x in dP)
        print(c,X,'full',full,'ratio',full/max(1,-sum(min(0,x) for x in dP)),'S2-E2',res[0].get('Snf2',0)-sum(r.get('Enf2',0) for r in res[1:]),flush=True)
