"""Slides of one critical value of a CM leg from i to -1 along random polygonal paths (various windings)."""
import pickle, sys, time, random, os
import multiprocessing as mp_
import mpmath as mpm
import fslide, rt, rt_seed, rt_run
from fslide import acb, arb
from slide import crit_poly, fromroots, pval
WP=[0.5,-0.5,0.5j,-0.5j,2,-2,2j,-2j,1.5+1.5j,-1.5+1.5j,-1.5-1.5j,1.5-1.5j,0.3+0.3j,-0.3-0.3j,0.3-0.3j,-0.3+0.3j]
def A(z): return acb(arb(repr(z.real)),arb(repr(z.imag)))
def prep():
    mpm.mp.dps=200
    res=pickle.load(open('cm12_NDroots.pkl','rb')); Im=mpm.mpc(0,1); out=[]
    for k in range(12):
        Nr,Dr=res[k]; N=fromroots(Nr); D=fromroots(Dr)
        y=mpm.polyroots(list(reversed(crit_poly(N,D))),maxsteps=500,extraprec=800)
        c=[yy*pval(N,yy)**2/pval(D,yy)**2 for yy in y]
        gi=[i for i in range(10) if abs(c[i]-Im)<1e-10]
        w=[fslide.A(N[i]) for i in range(5)]+[fslide.A(D[i]) for i in range(5)]+[fslide.A(yy) for yy in y]
        out.append((rt.ser(w),gi,[1 if abs(c[i]-Im)<1e-10 else -1 for i in range(10)]))
    return out
def job(a):
    wser,gi,sg,js,seed=a
    fslide.ctx.prec=800
    w=rt.deser(wser); rng=random.Random(seed)
    c0=[fslide.I if s==1 else -fslide.I for s in sg]
    pts=[1j]+[rng.choice(WP) for _ in range(rng.randrange(1,5))]+[-1]
    cur=list(c0)
    for p,q in zip(pts[:-1],pts[1:]):
        nxt=list(cur); nxt[gi[js]]=A(q)
        w=fslide.track(w,cur,nxt,5,10,maxit=3000)
        if w is None: return None
        cur=nxt
    w,_=fslide.newton(w,cur,5,10,it=12,tol=1e-200)
    y=w[10:]; order=[gi[js]]+[i for i in gi if i!=gi[js]]+[i for i in range(10) if i not in gi]
    w2=list(w[:10])+[y[i] for i in order]
    try:
        v=rt_seed.conv(rt.ser(w2))
    except Exception: return None
    rt.ctx.prec=500
    v,ok,_=rt.newton(v,rt.ZB,it=12,tol=1e-60)
    return rt.ser(v) if ok else None
if __name__=='__main__':
    n=int(sys.argv[1]); nw=int(sys.argv[2])
    base=prep(); sols=pickle.load(open('rt_all.pkl','rb')); print('start',len(sols),flush=True)
    rng=random.Random(int(time.time()))
    tasks=[(b[0],b[1],b[2],rng.randrange(5),rng.randrange(10**9)) for b in [rng.choice(base) for _ in range(n)]]
    new=0; done=0; fail=0
    with mp_.Pool(nw) as pool:
        for r in pool.imap_unordered(job,tasks):
            done+=1
            if r is None: fail+=1; continue
            k=rt.key(rt.deser(r))
            if k not in sols:
                sols[k]=r; new+=1; print('  NEW',len(sols),flush=True)
                w=rt_run.sig(rt.deser(r))
                if w is not None and rt.key(w) not in sols: sols[rt.key(w)]=rt.ser(w); print('  NEW sigma',len(sols),flush=True)
                pickle.dump(sols,open('rt_all.pkl.tmp','wb')); os.replace('rt_all.pkl.tmp','rt_all.pkl')
            if done%50==0: print('done',done,'fail',fail,'legs',len(sols),flush=True)
    print('final',len(sols),'new',new,'fail',fail)
