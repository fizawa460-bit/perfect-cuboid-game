import numpy as np, sys, pickle, os, csv
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF, periods as PE, paths
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
def red(t):
    if t.imag<0: t=-t
    for _ in range(200):
        t=complex(t.real-round(t.real),t.imag)
        if abs(t)<1: t=-1/t
        else: break
    return t
def jj(t):
    t=red(t); q=np.exp(2j*np.pi*t); nn=np.arange(1,80)
    s3=np.array([sum(d**3 for d in range(1,k+1) if k%d==0) for k in nn]); s5=np.array([sum(d**5 for d in range(1,k+1) if k%d==0) for k in nn])
    E4=1+240*np.sum(s3*q**nn); E6=1-504*np.sum(s5*q**nn); return 1728*E4**3/(E4**3-E6**2), t
R=list(csv.DictReader(open('legs.csv')))
order=sys.argv[1]
sel=sorted(R,key=lambda r:float(r['min_point_gap']))
sel=sel[:int(sys.argv[2])] if order=='small' else sel[-int(sys.argv[2]):]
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
    js=[]
    for (R1,R2) in [(0.3137+0.2718j,-0.5772+1.4142j),(-0.71+0.33j,0.44-1.27j),(1.9-0.4j,-0.2+0.9j)]:
        m=lambda z: complex((z-R1)/(z-R2)); W=np.array([m(z) for z in raw]); dd=m(cr_[kd])
        rr=PE.complement_test(W,dd,D=1)
        if rr.get('tau2') is not None: js.append(jj(rr['tau2']))
    jv=[j for j,t in js]; tv=[t for j,t in js]
    spread=max(abs(a-b)/max(1,abs(a)) for a in jv for b in jv)
    tsp=max(abs(a-b) for a in tv for b in tv)
    print(r['shape'],ci,'gap',r['min_point_gap'],'tau_red %.10f%+.10fi'%(tv[0].real,tv[0].imag),'tau spread %.1e'%tsp,'j rel spread %.1e'%spread,flush=True)
