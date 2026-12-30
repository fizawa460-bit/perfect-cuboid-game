import numpy as np, sys, pickle, itertools, glob
sys.path.insert(0,'/tmp/g2')
import refine as RF
S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
def cinv(x,an,n=10):
    crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    P=[complex(c) for c in cr_]; s=0
    for idx in itertools.combinations(range(len(P)),4):
        a,b,c,d=[P[i] for i in idx]
        lam=((a-c)*(b-d))/((a-d)*(b-c))
        jl=256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
        w=np.prod([1+0.37*ysl[i]+0.11*ysl[i]**2 for i in idx])
        s+=w/jl
    return s
for f in sorted(glob.glob(S+'/covers10/c6_*.pkl')):
    A=pickle.load(open(f,'rb')); cs=[]
    for x,an,au in A['covers']:
        try: cs.append(cinv(x,an))
        except Exception: cs.append(None)
    b=f.split('/')[-1]; pickle.dump(cs,open('/tmp/g2/cfp_'+b,'wb'))
    v=[c for c in cs if c is not None and np.isfinite(c)]
    out=[]
    for tol in (1e-9,1e-7,1e-5):
        cl=[]
        for c in v:
            if not any(abs(c-d)<=tol*max(1,abs(d)) for d in cl): cl.append(c)
        out.append(len(cl))
    print(b,len(cs),out,'target',A['target'],flush=True)
