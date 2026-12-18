import sys
from flip import wflip,bflip,dflip,key
from nb2 import elems,cs
parts=tuple(map(int,sys.argv[1].split(',')));f1,f2=map(int,sys.argv[2:4])
n,nu,E=elems(parts,f1,f2)
cls={key(*e[:4]):e[4] for e in E}
from collections import Counter
for e in E:
    if e[4]!=(True,True,False): continue
    T1pts={p for t in e[2] for p in t};T2pts={p for t in e[3] for p in t}
    a=min(T1pts&T2pts)
    r=[f(e,a) for f in (wflip,bflip,dflip)]
    print(cs(e[0]),'|',cs(e[1]),e[2],e[3],[cls.get(x,x) if x not in (None,'NOTDISJ') else x for x in r])
