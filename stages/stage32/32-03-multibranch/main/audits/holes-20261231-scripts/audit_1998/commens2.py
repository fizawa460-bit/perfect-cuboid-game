# Check that tau'' from different Mobius charts are GL2(Q)-related (same isogeny class), as theory says.
import numpy as np, sys, pickle, os, csv
from fractions import Fraction
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF, periods as PE, paths
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
def ratok(x,md=300,tol=1e-9):
    f=Fraction(x).limit_denominator(md); return abs(float(f)-x)<tol*max(1,abs(x))
def related(ta,tb,B=25):
    for x0 in range(-B,B+1):
        for y0 in range(-B,B+1):
            if x0==0 and y0==0: continue
            w=tb*(x0+y0*ta)
            A=np.array([[1,ta.real],[0,ta.imag]]); c=np.linalg.solve(A,[w.real,w.imag])
            if ratok(c[0]) and ratok(c[1]):
                res=max(abs(float(Fraction(v).limit_denominator(300))-v) for v in c)
                return (x0,y0,res)
    return None
R=list(csv.DictReader(open('legs.csv')))
sel=sorted(R,key=lambda r:float(r['min_point_gap']))
sel=sel[:int(sys.argv[1])]+sel[-int(sys.argv[2]):]
cache={}
for r in sel:
    fn=r['source']; ci=int(r['index'])
    if fn not in cache: cache[fn]=pickle.load(open(os.path.join(G,fn),'rb'))
    d=cache[fn]; n=d['n']; prof=d['prof']
    pr=[p for p in PAIRS if prof[p[0]]+prof[p[1]]==1][0]; others=[y for y in range(6) if y not in pr]
    x,an,au=d['covers'][ci]; crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    raw=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
    ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
    ts=[]
    for (R1,R2) in [(0.3137+0.2718j,-0.5772+1.4142j),(-0.71+0.33j,0.44-1.27j)]:
        m=lambda z: complex((z-R1)/(z-R2)); W=np.array([m(z) for z in raw]); dd=m(cr_[kd])
        ts.append(PE.complement_test(W,dd,D=1)['tau2'])
    rel=related(ts[0],ts[1])
    print(r['shape'],ci,'gap',r['min_point_gap'],'GL2(Q)-related:',rel is not None, ('resid %.1e'%rel[2]) if rel else '',flush=True)
