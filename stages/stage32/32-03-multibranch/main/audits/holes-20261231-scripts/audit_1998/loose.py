# Recheck tiny-gap legs with a looser rationality tolerance (tol 1e-7, maxden 300), since their
# period accuracy (~1e-10..1e-9) is at/below the original in_field tolerance 1e-10.
import numpy as np, sys, pickle, os, csv
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF, periods as PE, paths
_orig=PE.in_field
PE.in_field=lambda z,D,maxden=300,tol=1e-7: _orig(z,D,maxden=300,tol=1e-7)
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
R=list(csv.DictReader(open('legs.csv')))
sel=[r for r in R if float(r['min_point_gap'])<float(sys.argv[1])]
print('legs',len(sel),flush=True)
cache={}; ncm=0; nbad=0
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
    R1,R2=0.3137+0.2718j,-0.5772+1.4142j
    m=lambda z: complex((z-R1)/(z-R2)); W=np.array([m(z) for z in raw]); dd=m(cr_[kd])
    rr=PE.complement_test(W,dd,D=1)
    if not rr.get('ok'): nbad+=1
    if rr.get('comp_CM'): ncm+=1; print('CM?',r['shape'],ci,r['min_point_gap'],flush=True)
print('done legs',len(sel),'CM under loose tol',ncm,'not ok',nbad)
