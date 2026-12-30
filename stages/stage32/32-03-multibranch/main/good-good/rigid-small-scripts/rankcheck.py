import sys,os,pickle,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from rigid3 import PAT
def F(x,cells,targets):
    O=x.reshape(3,3); r=list((O.T@O-np.eye(3))[np.triu_indices(3)])
    for (i,j),t in zip(cells,targets): r.append(O[i,j]**2-t)
    return np.array(r)
def J(x,cells,targets):
    # analytic jacobian
    O=x.reshape(3,3); rows=[]
    iu=np.triu_indices(3)
    for a,b in zip(*iu):
        g=np.zeros((3,3),dtype=complex)
        # d/dO of (O^T O)_{ab} = sum_k O_ka O_kb
        for k in range(3):
            g[k,a]+=O[k,b]; g[k,b]+=O[k,a]
        rows.append(g.flatten())
    for (i,j) in cells:
        g=np.zeros((3,3),dtype=complex); g[i,j]=2*O[i,j]; rows.append(g.flatten())
    return np.array(rows)
data=pickle.load(open('rigid3_2_3_4.pkl','rb'))
st=collections.Counter()
for name,targets,n,real,c,O in data:
    s=np.linalg.svd(J(O.flatten(),PAT[name],targets),compute_uv=False)
    iso = s[-1]>1e-6
    st[(name,'isolated' if iso else 'CURVE', 0.0 in [round(t,6) for t in targets])]+=1
for k,v in sorted(st.items()): print(k,v)
print('--- with o_ij = 0 imposed linearly ---')
def J2(x,cells,targets):
    O=x.reshape(3,3); rows=[]
    for a,b in zip(*np.triu_indices(3)):
        g=np.zeros((3,3),dtype=complex)
        for k in range(3): g[k,a]+=O[k,b]; g[k,b]+=O[k,a]
        rows.append(g.flatten())
    for (i,j),t in zip(cells,targets):
        g=np.zeros((3,3),dtype=complex); g[i,j]=1 if abs(t)<1e-12 else 2*O[i,j]; rows.append(g.flatten())
    return np.array(rows)
st=collections.Counter(); bad=[]
for name,targets,n,real,c,O in data:
    s=np.linalg.svd(J2(O.flatten(),PAT[name],targets),compute_uv=False)
    iso=s[-1]>1e-6
    st[(name,'isolated' if iso else 'CURVE')]+=1
    if not iso: bad.append((name,tuple(round(t,4) for t in targets),n,real,s[-1]))
for k,v in sorted(st.items()): print(k,v)
for b in sorted(set(b[:4] for b in bad)): print('curve:',b)
