import numpy as np, sys, pickle, os, csv
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF, periods as PE, paths
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
R=list(csv.DictReader(open('legs.csv')))
sel=sorted(R,key=lambda r:float(r['min_point_gap']))[:int(sys.argv[1])]
cache={}
for r in sel:
    fn=r['source']; ci=int(r['index'])
    if fn not in cache: cache[fn]=pickle.load(open(os.path.join(G,fn),'rb'))
    d=cache[fn]; n=d['n']; prof=d['prof']
    if ci>=len(d['covers']): print(fn,ci,'index out of range',len(d['covers'])); continue
    pr=[p for p in PAIRS if prof[p[0]]+prof[p[1]]==1][0]
    others=[y for y in range(6) if y not in pr]
    x,an,au=d['covers'][ci]
    crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    raw=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
    ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
    outs=[]
    for (R1,R2) in [(0.3137+0.2718j,-0.5772+1.4142j),(-0.71+0.33j,0.44-1.27j),(1.9-0.4j,-0.2+0.9j)]:
        m=lambda z: complex((z-R1)/(z-R2)); W=np.array([m(z) for z in raw]); dd=m(cr_[kd])
        per,mind=paths.all_periods(W,[np.array([1.0,-dd]),np.array([1.0])])
        lc=PE.lattice_rank2_coords(per[:,0])
        md=max(max(a.denominator,b.denominator) for a,b in lc[0]) if lc else None
        rr=PE.complement_test(W,dd,D=1)
        outs.append((md,rr.get('ok'),rr.get('comp_CM')))
    print(r['shape'],ci,'gap',r['min_point_gap'],'rs %.1e'%rs_,outs,flush=True)
