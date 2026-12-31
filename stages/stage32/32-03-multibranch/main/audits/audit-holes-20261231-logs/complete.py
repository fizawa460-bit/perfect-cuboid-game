# Completeness check for rigid3v2: re-solve every target with many more random Newton starts and compare the classes
# (key = rounded |O| entries, as rigid3v2) with the 80-start run.
import sys,os,itertools,numpy as np,pickle
sys.path.insert(0,'/home/claude/perfect-cuboid-game/stages/stage32/32-03-multibranch/main/good-good/rigid-small-scripts')
os.environ['KS']='2,3,4,5,6'
import importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/claude/perfect-cuboid-game/stages/stage32/32-03-multibranch/main/good-good/rigid-small-scripts/rigid3v2.py')
r3=importlib.util.module_from_spec(spec); sys.argv=['x']; spec.loader.exec_module(r3)
part=int(sys.argv[1]) if len(sys.argv)>1 else 0
P=int(os.environ.get('NPART','4')); T=int(os.environ.get('TRIES','1000'))
jobs=[]
for name,cells in r3.PAT.items():
    it=itertools.combinations_with_replacement(r3.vals,3) if name=='diag' else itertools.product(r3.vals,repeat=3)
    for tg in it: jobs.append((name,cells,tg))
jobs=jobs[part::P]
def keys(sols):
    out={}
    for O,smin in sols:
        if smin<1e-8: continue
        k=tuple(np.round(np.abs(O.flatten()),8))
        out[k]=O
    return out
for name,cells,tg in jobs:
    a=keys(r3.solve(cells,list(tg),tries=80,seed=0))
    b=keys(r3.solve(cells,list(tg),tries=T,seed=1))
    new=[k for k in b if k not in a]
    print(name,[round(t,4) for t in tg],len(a),len(b),len(new),flush=True)
