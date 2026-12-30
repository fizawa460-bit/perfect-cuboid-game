"""Like refine_from.py, but keeps only b4: refined_<D0>.pkl (full legs) -> b4_<D1>.pkl. Resumable.
usage: python refine_b4.py <D0> <D1> <workers>"""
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
    b=-sum(v[5:10])
    return k,(b.real.mid().str(d1,radius=False),b.imag.mid().str(d1,radius=False))
if __name__=='__main__':
    d0=int(sys.argv[1]); d1=int(sys.argv[2]); nw=int(sys.argv[3]); fn=f'b4_{d1}.pkl'
    assert d1<=2*d0-200
    src=pickle.load(open(f'refined_{d0}.pkl','rb'))
    done=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    todo=[(k,s,d1) for k,s in src.items() if k not in done]
    del src
    print('todo',len(todo),'done',len(done),flush=True)
    with mp_.Pool(nw) as pool:
        for n,(k,r) in enumerate(pool.imap_unordered(work,todo,chunksize=4)):
            if r is None: print('FAIL',flush=True); continue
            done[k]=r
            if n%200==0:
                pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('refined',len(done),flush=True)
    pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('final',len(done))
