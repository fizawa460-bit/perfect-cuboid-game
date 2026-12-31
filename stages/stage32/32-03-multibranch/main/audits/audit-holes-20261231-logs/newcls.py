import sys,os,itertools,numpy as np
import importlib.util
os.environ['KS']='2,3,4,5,6'
spec=importlib.util.spec_from_file_location('r3','/home/claude/perfect-cuboid-game/stages/stage32/32-03-multibranch/main/good-good/rigid-small-scripts/rigid3v2.py')
r3=importlib.util.module_from_spec(spec); sys.argv=['x']; spec.loader.exec_module(r3)
c5=(3+5**.5)/8; c5b=(3-5**.5)/8
T={'0.0':0.0,'0.0955':c5b,'0.25':0.25,'0.5':0.5,'0.6545':c5,'0.75':0.75}
targets=[('L',[0.25,0.75,0.25]),('L',[0.5,0.5,0.25]),('split',[0.0,c5,c5]),('split',[0.25,0.75,0.25]),('split',[0.5,0.5,0.25]),('split',[0.75,0.25,0.0]),('split',[0.75,0.25,c5]),('diag',[c5b,0.25,c5])]
def canon(O): return np.sort(np.round(np.abs(O.flatten()),5))
for name,tg in targets:
    cells=r3.PAT[name]
    def cl(sols,tol):
        reps=[]
        for O,smin in sols:
            if smin<1e-8: continue
            k=np.round(np.abs(O.flatten()),5)
            if not any(np.max(np.abs(k-r[0]))<tol for r in reps): reps.append((k,O,smin))
        return reps
    a=cl(r3.solve(cells,tg,tries=80,seed=0),1e-4); b=cl(r3.solve(cells,tg,tries=1000,seed=1),1e-4)
    new=[r for r in b if not any(np.max(np.abs(r[0]-q[0]))<1e-4 for q in a)]
    print(name,[round(t,4) for t in tg],'classes80',len(a),'classes1000',len(b),'new',len(new))
    for k,O,smin in new:
        gens=[r3.rot(e) for e in np.eye(3)]+[r3.rot(O[:,j]) for j in range(3)]
        n=r3.closure(gens,2000)
        hh=np.any(np.abs(np.abs(O)-1)<1e-9)
        print('   new: smin=%.1e'%smin,'kind',('H1∩H2' if hh else ('finite %d'%n if n else r3.kind(O))))
