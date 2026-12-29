"""Deterministic completion: apply every fixed generator (gen_loop.fixed_set) to every known leg.
Resumable: bfs_done.pkl holds finished (leg key, generator index) pairs. usage: python bfs.py <workers> <layer size>"""
import pickle, sys, os, time
import multiprocessing as mp_
import rt, gen_loop as G
from rt import ZB
SPECS=G.fixed_set()
def job(a):
    s,gi=a; v=rt.deser(s); segs=G.segments_of([G.build(SPECS[gi])])
    for kw in (dict(maxit=3000),dict(maxit=8000,hmin=1e-13,ctol=1e-3,hmax=0.05)):
        r=v
        for zf in segs:
            r,_=rt.track(r,zf,**kw)
            if r is None: break
        if r is not None: break
    if r is None: return None
    r,ok,_=rt.newton(r,ZB,it=10,tol=1e-60)
    if not ok or min(rt.scales(r))<1e-250: return None
    return rt.ser(r)
if __name__=='__main__':
    import rt_run
    nw=int(sys.argv[1]); TARGET=int(sys.argv[2])
    sols=pickle.load(open('rt_all.pkl','rb')); done=pickle.load(open('bfs_done.pkl','rb')) if os.path.exists('bfs_done.pkl') else set()
    print('start',len(sols),'generators',len(SPECS),'done pairs',len(done),flush=True)
    t0=time.time(); fails=0; last=time.time()
    import collections
    def todo_iter():
        while True:
            keys=list(sols); fresh=False
            for k in reversed(keys):
                for g in range(len(SPECS)):
                    if (k,g) not in done and (k,g) not in inflight: fresh=True; yield (k,g)
            if not fresh: return
    inflight=set()
    with mp_.Pool(nw) as pool:
        it=todo_iter(); pend={}
        def submit():
            try: kg=next(it)
            except StopIteration: return False
            inflight.add(kg); pend[kg]=pool.apply_async(job,((sols[kg[0]],kg[1]),)); return True
        for _ in range(nw*2): submit()
        while pend and len(sols)<TARGET:
            ready=[kg for kg,p in pend.items() if p.ready()]
            if not ready: time.sleep(0.2); continue
            for kg in ready:
                r=pend.pop(kg).get(); inflight.discard(kg); done.add(kg); k,g=kg
                if r is None: fails+=1
                else:
                    kk=rt.key(rt.deser(r))
                    if kk not in sols:
                        sols[kk]=r; print('  NEW',len(sols),'from gen',SPECS[g],flush=True)
                        w=rt_run.sig(rt.deser(r))
                        if w is not None and rt.key(w) not in sols: sols[rt.key(w)]=rt.ser(w); print('  NEW sigma',len(sols),flush=True)
                        it=todo_iter()   # restart so the new legs come first
                submit()
            if time.time()-last>300:
                pickle.dump(sols,open('rt_all.pkl.tmp','wb')); os.replace('rt_all.pkl.tmp','rt_all.pkl')
                pickle.dump(done,open('bfs_done.pkl','wb')); last=time.time()
                print(f'{int(time.time()-t0)}s legs {len(sols)} pairs {len(done)} fails {fails}',flush=True)
        pool.terminate()
    pickle.dump(sols,open('rt_all.pkl.tmp','wb')); os.replace('rt_all.pkl.tmp','rt_all.pkl')
    pickle.dump(done,open('bfs_done.pkl','wb'))
    print('final',len(sols))
