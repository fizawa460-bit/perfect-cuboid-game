"""Create layers/T<type>/ with type-specific copies of the per-layer scripts."""
import sys, os, shutil
t=sys.argv[1]; T=[int(c) for c in t]; assert sum(T)==10
d=f'layers/T{t}'; os.makedirs(d,exist_ok=True)
for f in ['rt.py','rt_run.py','gen_loop.py','rt_prof_loop.py','sigma.py','refine.py','poly_build.py','modfac.py']:
    shutil.copy(f,d)
s=open(f'{d}/rt.py').read()
act=[j for j in range(4) if T[j]>0]
s=s.replace("KS=[0,1,4,5]; ACT=[1,2,3]",f"KS={T}; ACT={act}")
s=s.replace("of type (0,1,4,5)",f"of type {tuple(T)}")
open(f'{d}/rt.py','w').write(s); print('made',d,'ACT',act)
