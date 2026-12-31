# For actual deg-10 legs: replicate fpx.py's complement_test, and record the denominators of the
# rational coordinates of the om1 period lattice (genuine lattice => small denominators), plus
# stability of the verdict under recomputation with a different Mobius chart.
import numpy as np, sys, pickle, os, itertools
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF, periods as PE, paths
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
def analyze(W,dd):
    per,mind=paths.all_periods(W,[np.array([1.0,-dd]),np.array([1.0])])
    p1,p2=per[:,0],per[:,1]
    lc=PE.lattice_rank2_coords(p1)
    if lc is None: return None
    co,(b1,b2)=lc
    maxden=max(max(a.denominator,b.denominator) for a,b in co)
    r=PE.complement_test(W,dd,D=1)
    return maxden,r.get('ok'),r.get('comp_CM'),r.get('tau2'),mind
def mobius(R1,R2): return lambda z: complex((z-R1)/(z-R2))
out=[]
for fn in sys.argv[1:]:
    d=pickle.load(open(os.path.join(G,fn),'rb')); n=d['n']; prof=d['prof']
    for pi,pr in enumerate(PAIRS):
        if prof[pr[0]]+prof[pr[1]]!=1: continue
        others=[y for y in range(6) if y not in pr]
        for ci,(x,an,au) in enumerate(d['covers'][:int(os.environ.get('LIM','25'))]):
            crit=[];ysl=[]
            for y in range(6):
                for c in an[y][1]: crit.append(c); ysl.append(y)
            try: a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
            except Exception: continue
            if not rs_<1e-16: continue
            raw=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
            ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
            res=[]
            for (R1,R2) in [(0.3137+0.2718j,-0.5772+1.4142j),(-0.71+0.33j,0.44-1.27j)]:
                m=mobius(R1,R2); W=np.array([m(z) for z in raw]); dd=m(cr_[kd])
                res.append(analyze(W,dd))
            out.append((fn,ci,res))
            a,b=res
            ta=a[3] if a else None; tb=b[3] if b else None
            print(fn,ci,'maxden',a and a[0],b and b[0],'ok',a and a[1],b and b[1],'CM',a and a[2],b and b[2],'mind %.1e'%(a[4] if a else -1),flush=True)
pickle.dump(out,open('dens_out.pkl','wb'))
