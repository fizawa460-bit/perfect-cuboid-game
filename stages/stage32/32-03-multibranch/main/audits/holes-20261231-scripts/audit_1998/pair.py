import numpy as np, sys, pickle, os, itertools
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
d=pickle.load(open(os.path.join(G,'c6_015444.pkl'),'rb')); n=d['n']; prof=d['prof']; print('prof',prof,'ncovers',len(d['covers']))
PAIRS=[(0,1),(2,3),(4,5)]
pr=[p for p in PAIRS if prof[p[0]]+prof[p[1]]==1][0]; others=[y for y in range(6) if y not in pr]
def jl(a,b,c,dd):
    l=((a-c)*(b-dd))/((a-dd)*(b-c)); return 256*(l*l-l+1)**3/(l*l*(l-1)**2)
for ci in (125,590):
    x,an,au=d['covers'][ci]; crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    raw=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
    ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
    j15=sorted([jl(*s) for s in itertools.combinations(raw,4)],key=lambda z:(z.real,z.imag))
    print(ci,'L0 pts',np.round(raw,6),'d',np.round(cr_[kd],6))
    print('  j15 first',np.round(j15[:3],4))
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
F={}
for ci in (125,590):
    x,an,au=d['covers'][ci]; crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    raw=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
    ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
    m=lambda z: complex((z-R1)/(z-R2)); W=[m(z) for z in raw]; dd=m(cr_[kd])
    j15=sorted([jl(*s) for s in itertools.combinations(W,4)],key=lambda z:(round(z.real,4),round(z.imag,4)))
    j20=sorted([jl(dd,*s) for s in itertools.combinations(W,3)],key=lambda z:(round(z.real,4),round(z.imag,4)))
    F[ci]=np.concatenate([j15,j20]); print(ci,'crit list',np.round(crit,4),'kd',kd)
v,u=F[125],F[590]
print('max rel diff j15',np.max(np.abs(v[:15]-u[:15])/(1+np.abs(u[:15]))),'j20',np.max(np.abs(v[15:]-u[15:])/(1+np.abs(u[15:]))))
print('j20 sets equal as multisets?', all(min(abs(a-b)/(1+abs(b)) for b in u[15:])<1e-6 for a in v[15:]))
