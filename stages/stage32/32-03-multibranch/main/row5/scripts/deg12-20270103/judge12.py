"""次数12 の脚を判定: 70桁 Newton で解き直し → 奇数点 → E″ の格子 → 補題D の CM 点までの距離。2027-01-02"""
import sys,pickle,glob,os,time,numpy as np
D_=sys.argv[1]; N=int(sys.argv[2]); part=int(sys.argv[3]); nparts=int(sys.argv[4]); loop=int(os.environ.get('LOOP','0'))
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
sys.path.insert(0,'/tmp/fill/mp'); import mpnewton as M
from fractions import Fraction
def chi(p): return 0 if p==2 else (1 if p%4==1 else -1)
def hh(f):
    r=Fraction(f,2); x=f; d=2; ps=set()
    while d*d<=x:
        while x%d==0: ps.add(d); x//=d
        d+=1
    if x>1: ps.add(x)
    for p in ps: r*=1-Fraction(chi(p),p)
    return r
fmax=max(f for f in range(2,20000) if hh(f)<=N)
OUTF='/tmp/fill/judge12_%s_%d.csv'%(os.path.basename(D_),part)
done=set()
if os.path.exists(OUTF): done={l.split(',')[0] for l in open(OUTF)}
print('fmax',fmax,flush=True)
while True:
    files=[f for f in sorted(glob.glob(D_+'/leg_*.pkl'))[part::nparts] if os.path.basename(f) not in done]
    if not files:
        if loop: time.sleep(120); continue
        break
    for f in files:
        nm=os.path.basename(f); done.add(nm)
        try:
            D=pickle.load(open(f,'rb')); n=D['n']; S=sysfor(n,D['prof']); ys_=list(S.ys)
            u=[M.fromstr(a,b) for a,b in D['uq']]; fixed=[M.fromc(z) for z in S.fixed]; L=[M.fromc(z) for z in S.L]
            B0=homB(); W=[(M.fromc(complex(B0[y,0])),M.fromc(complex(B0[y,1]))) for y in range(6)]
            u2,nd=M.newton(u,n,ys_,fixed,L,W)
            odd=M.oddpoints(u2,n,ys_,fixed,W,[2,3,4,5])
            oddq={y:([tuple(z.s(36).split()) for z in odd[y]],0) for y in [2,3,4,5]}
            uq=[tuple(z.s(36).split()) for z in u2]
            res,mins=judge_leg(None,None,n,D['prof'],uq=uq,odd=oddq)
            ok=[z for z in res if z and z[3][0]<1e-3]; ts=[canon_tau(z[1]) for z in ok]
            if not ts: line='%s,FAIL,%.1e,,,,,'%(nm,float(nd))
            else:
                dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else float('nan')
                e=max(z[3][0] for z in ok); d=cm_dist(ts[0],fmax)
                line='%s,%d,%.1e,%.1e,%.1e,%.16g,%.16g,%.3e,%.1e'%(nm,len(ok),float(nd),e,dt,ts[0].real,ts[0].imag,d[0],mins if np.isscalar(mins) else np.min(mins))
        except Exception as ex: line='%s,ERR,%s,,,,,'%(nm,str(ex)[:60].replace(',',' '))
        open(OUTF,'a').write(line+'\n'); print(line,flush=True)
