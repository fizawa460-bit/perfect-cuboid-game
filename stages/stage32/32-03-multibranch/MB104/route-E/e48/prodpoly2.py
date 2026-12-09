import sys,pickle,cypari2
from collections import defaultdict
pari=cypari2.Pari(); pari.allocatemem(4*10**9)
n=int(sys.argv[1]); DPS=int(sys.argv[2]); p=int(sys.argv[3]); widx=int(sys.argv[4]) if len(sys.argv)>4 else 0
res=pickle.load(open(f'hp{n}_{DPS}.pkl','rb'))
pari.set_real_precision(DPS-30)
groups=defaultdict(list)
W=[[1,0,0,0],[1,2,3,5],[0,1,0,0],[0,0,1,0]][widx]
for pat,c,err in res:
    cc=[pari(s.replace('j','*I')) for s in c]
    th=sum(w*v for w,v in zip(W,cc+[0]*4))
    groups[pat].append(th)
half=pari('1e-%d'%((DPS-30)//2))
sel=[tuple(map(int,t)) for t in sys.argv[5].split('_')] if len(sys.argv)>5 else None
for pat,ths in sorted(groups.items()):
    if sel is not None and pat not in sel: continue
    # dedupe
    u=[]
    for t in ths:
        if all(abs(t-s)>pari('1e-50') for s in u): u.append(t)
    P=pari(1)
    for t in u: P=P*(pari('x')-t)
    co=[P.polcoef(k) for k in range(len(u)+1)]
    rec=[]; ok=True
    for c in co:
        re=pari.bestappr(pari.real(c),pari('10^%d'%((DPS-30)//2))); im=pari.bestappr(pari.imag(c),pari('10^%d'%((DPS-30)//2)))
        if abs(re+pari('I')*im-c)>pari('1e-%d'%(DPS-60)): ok=False
        rec.append(re+pari('I')*im)
    Q=sum(r*pari('x')**k for k,r in enumerate(rec))
    hmax=max(len(str(r)) for r in rec)
    if not ok: print(pat,len(ths),len(u),'NOT RECOGNIZED',hmax); continue
    Qy=pari.substpol(Q,'I','y') if False else pari(str(Q).replace('I','y'))
    K=pari.nfinit('y^2+1')
    fa=pari.nffactor(K,Qy)
    out=[]
    for f in fa[0]:
        f=pari.lift(f)
        absp=pari.rnfequation(K,f)
        red=pari.polredbest(absp)
        nf=pari.nfinit([red,[p]])
        es=[int(pr[2]) for pr in pari.idealprimedec(nf,p)]
        out.append((int(pari.poldegree(f)),max(es)))
    print(pat,'covers',len(u),'digits',hmax,'factors(deg over Q(i), max e at p)',out,flush=True)
