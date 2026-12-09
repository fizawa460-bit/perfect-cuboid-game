import sys,pickle,cypari2
pari=cypari2.Pari(); pari.allocatemem(10*10**9)
name=sys.argv[1]; DPS=int(sys.argv[2]); p=int(sys.argv[3]); widx=int(sys.argv[4]) if len(sys.argv)>4 else 0
res=pickle.load(open(f'h7_{name}_{DPS}.pkl','rb'))
pari.set_real_precision(DPS-30)
W=[[1,0,0,0,0,0],[1,2,3,5,7,11],[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]][widx]
import os
ths=[]
for c,err in res:
    cc=[pari(s.replace('j','*I')) for s in c]
    ths.append(sum(w*v for w,v in zip(W,cc)))
seen={}; u=[]
for t in ths:
    key=(str(pari.round(pari.real(t)*pari('10^60'))),str(pari.round(pari.imag(t)*pari('10^60'))))
    if key not in seen: seen[key]=1; u.append(t)
def tree(L):
    if len(L)==1: return pari('x')-L[0]
    m=len(L)//2; return tree(L[:m])*tree(L[m:])
P=tree(u)
co=[P.polcoef(k) for k in range(len(u)+1)]
E=[int(v) for v in os.environ.get('SEXP','300,1300,900,1800').split(',')]
S=pari(2)**E[0]*pari(3)**E[1]*pari(5)**E[2]*pari(7)**E[3]
rec=[]; ok=True; worst=-10**9
for c in co:
    z=S*c; re=pari.round(pari.real(z)); im=pari.round(pari.imag(z))
    err=abs(re+pari('I')*im-z)
    if err!=0: worst=max(worst,float(pari.log(err)/pari.log(10)))
    if err>pari('1e-200'): ok=False
    rec.append((re+pari('I')*im)/S)
print('worst log10 rounding residual',worst,'S digits',len(str(S)),flush=True)
hmax=max(len(str(r)) for r in rec)
print(name,'refined',len(res),'distinct',len(u),'recognized',ok,'max digits',hmax,flush=True)
if not ok: sys.exit()
Q=sum(r*pari('x')**k for k,r in enumerate(rec)); open(f'poly7_{name}_w{widx}.gp','w').write(str(Q))
