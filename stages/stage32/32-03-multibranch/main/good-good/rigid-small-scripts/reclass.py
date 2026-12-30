import pickle,numpy as np,collections,sys
sys.argv=['x']
import importlib.util
spec=importlib.util.spec_from_file_location('r3','rigid3v2.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
d=pickle.load(open('rigid3v2_2_3_4_5_6.pkl','rb'))
PAT=r3.PAT
out=[]; st=collections.Counter()
for name,tg,k,n,O,smin in d:
    if k in ('complex','real-hyperbolic') and smin>1e-8:
        x=O.flatten().astype(complex)
        cells=PAT[name]
        for it in range(60):
            f=r3.F(x,cells,list(tg))
            if np.linalg.norm(f)<1e-16: break
            x=x+np.linalg.lstsq(r3.J(x,cells,list(tg)),-f,rcond=None)[0]
        O2=x.reshape(3,3)
        res=np.linalg.norm(r3.F(x,cells,list(tg)))
        if np.max(np.abs(O2.imag))<1e-9:
            O2=O2.real.astype(complex)
        gens=[r3.rot(e) for e in np.eye(3)]+[r3.rot(O2[:,j]) for j in range(3)]
        nn=r3.closure(gens,5000)
        k2='finite' if nn else r3.kind(O2)
        out.append((name,tg,k2,nn,O2,smin)); st[(k,k2)]+=1
    else:
        out.append((name,tg,k,n,O,smin))
print(st)
pickle.dump(out,open('rigid3v2_23456_fixed.pkl','wb'))
