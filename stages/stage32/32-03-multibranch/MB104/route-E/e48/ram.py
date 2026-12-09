import sys,pickle,cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
n=int(sys.argv[1]); DPS=int(sys.argv[2]); p=int(sys.argv[3]); maxdeg=int(sys.argv[4])
res=pickle.load(open(f'hp{n}_{DPS}.pkl','rb'))
pari.set_real_precision(DPS-20)
from collections import Counter
C=Counter(); seen={}
for k,(pat,c,err) in enumerate(res):
    cc=[s.replace('j','*I') for s in c]; th=pari('+'.join(f'{w}*({s})' for w,s in zip([1,2,3,5,7,11],cc))+'+I/7')
    key=str(pari.round(th*10**15))
    if key in seen: C['dup']+=1; continue
    found=None
    for d in range(2,maxdeg+1,2):
        P=pari.algdep(th,d)
        if pari.poldegree(P)>0 and abs(pari.subst(P,'x',th))<pari('1e-%d'%(DPS//2)):
            P=pari.factor(P)[0]
            for f in P:
                if abs(pari.subst(f,'x',th))<pari('1e-%d'%(DPS//2)): found=f;break
            break
    if found is None: C['unread']+=1; seen[key]=None; print(k,pat,'unread',flush=True); continue
    red=pari.polredbest(found); nf=pari.nfinit([red,[p]])
    es=[int(pr[2]) for pr in pari.idealprimedec(nf,p)]
    deg=int(pari.poldegree(found))
    tag=('ram' if max(es)>1 else 'unram')
    C[(pat,deg//2,tag)]+=1; seen[key]=tag
    print(k,pat,'deg/Q(i)',deg//2,'e',es,flush=True)
print(C)
