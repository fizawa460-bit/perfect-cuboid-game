"""VERIFY-V2: subset-sum kill table from the independently computed local data (round2_local.py / localdeg.wl).
D_l orbits = local factor degrees; I_l orbits = f copies of e; P_l orbits = l-part of e (deg / l-part copies)."""
import itertools
LOC = {
 'Q16': {'N':16,'good':[6],
   2:[(2,1,2),(6,1,6),(8,1,8)], 3:[(3,3,1),(4,1,4),(9,1,9)], 5:[(6,6,1),(10,1,10)], 7:[(2,2,1),(14,14,1)]},
 'Q21': {'N':21,'good':[2,7],
   2:[(1,1,1),(4,1,4),(16,1,16)], 3:[(1,1,1),(2,1,2),(3,1,3),(6,1,6),(9,1,9)], 5:[(2,2,1),(7,7,1),(12,1,12)]},
 'Q28': {'N':28,'good':[1,11],
   2:[(4,2,2),(8,1,8),(16,1,16)], 3:[(2,1,2),(2,2,1),(4,1,4),(4,2,2),(7,7,1),(9,1,9)], 5:[(3,1,3),(7,7,1),(8,8,1),(10,1,10)], 7:[(1,1,1),(11,11,1),(16,1,16)]},
}
def ss(o):
    s={0}
    for d in o: s|={v+d for v in list(s)}
    return s
def lpart(e,l):
    r=1
    while e%l==0: e//=l; r*=l
    return r
for name,B in LOC.items():
    N=B['N']; SY=sorted(ss(B['good'])-{0})
    print(name,'S_Y=',SY)
    srcs={}
    for l in [k for k in B if isinstance(k,int)]:
        D=[d for d,f,e in B[l]]
        I=[e for d,f,e in B[l] for _ in range(f)]
        P=[lpart(e,l) for d,f,e in B[l] for _ in range(d//lpart(e,l))]
        for lab,o in (('D',D),('I',I),('P',P)):
            srcs['%s_%d'%(lab,l)]=o
            surv=sorted(set(SY)&ss(o))
            print('  %s_%d orbits=%s survivors=%s %s'%(lab,l,sorted(o,reverse=True),surv,'KILLS' if not surv else ''))
    ks=list(srcs)
    for a,b in itertools.combinations(ks,2):
        s=sorted(set(SY)&ss(srcs[a])&ss(srcs[b]))
        if not s and (set(SY)&ss(srcs[a])) and (set(SY)&ss(srcs[b])):
            print('  pair',a,'+',b,'kills')
