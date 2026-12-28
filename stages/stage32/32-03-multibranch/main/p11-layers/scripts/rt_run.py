"""Collect all legs of p=11 type (0,1,4,5) by monodromy loops in root coordinates. Resumable (rt_all.pkl).
Usage: python rt_run.py <hours> <workers>"""
import pickle, sys, time, os, random
import multiprocessing as mp_
import rt, rt_prof_loop as L, gen_loop as G
from rt import ZB
def job(a):
    s,seed,amp,nh=a; v=rt.deser(s)
    rr=random.Random(seed)
    use_g=True
    if use_g: segs=G.make_word(rr,segments=True)
    else: lp=L.make_loop(rr,amp,nh)
    for attempt in range(2):
        kw=dict(maxit=3000) if attempt==0 else dict(maxit=8000,hmin=1e-13,ctol=1e-3,hmax=0.05)
        if use_g:
            r=v
            for zf in segs:
                r,it=rt.track(r,zf,**kw)
                if r is None: break
        else:
            r,it=rt.track(v,lp,**kw)
        if r is not None: break
    if r is None: return None
    r,ok,_=rt.newton(r,ZB,it=10,tol=1e-60)
    if not ok or min(rt.scales(r))<1e-250: return None
    return rt.ser(r)
def sig(v):
    M=rt.M; r=v[:M]; sd=v[M:2*M]; C=1
    for x in sd: C*=x*x
    for x in r: C/=x*x
    C=C.conjugate()
    w=[(C/x.conjugate()).mid() for x in list(sd)+list(r)+list(v[2*M:])]
    w,ok,_=rt.newton(w,ZB,it=10,tol=1e-60)
    return w if ok else None
if __name__=='__main__':
    hours=float(sys.argv[1]); nw=int(sys.argv[2]); t0=time.time(); fn='rt_all.pkl'
    sols=pickle.load(open(fn if os.path.exists(fn) else 'rt_sols.pkl','rb'))
    print('start',len(sols),flush=True)
    rng=random.Random(int(time.time())); tot=0; fails=0; stall=0
    with mp_.Pool(nw) as pool:
        while time.time()-t0<hours*3600:
            keys=list(sols); recent=keys[-150:]
            batch=[(sols[rng.choice(recent if rng.random()<0.0 else keys)],rng.randrange(10**9),rng.choice([0.3,0.7,1.2,2.0,3.0]),rng.choice([1,2,3])) for _ in range(nw*4)]
            for r in pool.imap_unordered(job,batch):
                tot+=1
                if r is None: fails+=1; continue
                k=rt.key(rt.deser(r))
                if k in sols: stall+=1
                else:
                    sols[k]=r; stall=0
                    w=sig(rt.deser(r))
                    if w is not None:
                        kk=rt.key(w)
                        if kk not in sols: sols[kk]=rt.ser(w)
            pickle.dump(sols,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn)
            print(f'{int(time.time()-t0)}s legs {len(sols)} loops {tot} fails {fails} stall {stall}',flush=True)
            if len(sols)>=1100: break
    print('final',len(sols),flush=True)
