"""Raise the precision of already refined legs: refined_<D0>.pkl -> refined_<D1>.pkl by one Newton step at D1 digits
(quadratic convergence: D1 <= 2*D0 - margin), then a residual check. Resumable. usage: python refine_from.py <D0> <D1> <workers>"""
import pickle, sys, os
import multiprocessing as mp_
import rt
from rt import ctx, arb, acb
def work(a):
    k,s,d1=a
    target=int(d1*3.33)+64; ctx.prec=target+64
    v=[acb(arb(x),arb(y)) for x,y in s]
    F,J=rt.eqs_J(v,rt.ZB)
    dv=J.solve(rt.acb_mat([[-f] for f in F])); v=[(x+dv[i,0].mid()).mid() for i,x in enumerate(v)]
    F,_=rt.eqs_J(v,rt.ZB,needJ=False)
    if max(abs(f).mid() for f in F) > arb(2)**(-target+200): return k,None
    return k,[(x.real.mid().str(d1,radius=False),x.imag.mid().str(d1,radius=False)) for x in v]
if __name__=='__main__':
    d0=int(sys.argv[1]); d1=int(sys.argv[2]); nw=int(sys.argv[3]); fn=f'refined_{d1}.pkl'
    assert d1<=2*d0-200
    src=pickle.load(open(f'refined_{d0}.pkl','rb'))
    done=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    todo=[(k,s,d1) for k,s in src.items() if k not in done]
    print('todo',len(todo),'done',len(done),flush=True)
    with mp_.Pool(nw) as pool:
        for n,(k,r) in enumerate(pool.imap_unordered(work,todo,chunksize=4)):
            if r is None: print('FAIL',flush=True); continue
            done[k]=r
            if n%100==0:
                pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('refined',len(done),flush=True)
    pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('final',len(done))
