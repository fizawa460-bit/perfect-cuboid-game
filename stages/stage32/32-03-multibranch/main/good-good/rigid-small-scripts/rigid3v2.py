# v2 of rigid3.py: zero entries imposed linearly (o_ij = 0), analytic Jacobian, Newton polished to 1e-14,
# isolated-solution check (Jacobian full rank), dedupe up to row/column signs, classification:
#  finite (closure <= CAP with exact-ish keys), compact (O real up to signs -> Gamma in SO(3,R)),
#  real-hyperbolic (O has entries in R or iR forming an SO(2,1) pattern), complex.
import sys,os,math,itertools,pickle,collections
import numpy as np
KS=[int(x) for x in os.environ.get('KS','2,3,4').split(',')]
CAP=int(os.environ.get('CAP','2000'))
vals=set()
for k in KS:
    for j in range(1,k):
        if math.gcd(j,k)==1:
            v=math.cos(math.pi*j/k)**2
            if v<1-1e-12: vals.add(round(v,15))
vals=sorted(vals)
PAT={'L':[(0,0),(0,1),(1,0)],'split':[(0,0),(0,1),(1,2)],'diag':[(0,0),(1,1),(2,2)]}
def F(x,cells,tg):
    O=x.reshape(3,3); r=list((O.T@O-np.eye(3))[np.triu_indices(3)])
    for (i,j),t in zip(cells,tg): r.append(O[i,j] if abs(t)<1e-14 else O[i,j]**2-t)
    return np.array(r)
def J(x,cells,tg):
    O=x.reshape(3,3); rows=[]
    for a,b in zip(*np.triu_indices(3)):
        g=np.zeros((3,3),dtype=complex)
        for k in range(3): g[k,a]+=O[k,b]; g[k,b]+=O[k,a]
        rows.append(g.flatten())
    for (i,j),t in zip(cells,tg):
        g=np.zeros((3,3),dtype=complex); g[i,j]=1 if abs(t)<1e-14 else 2*O[i,j]; rows.append(g.flatten())
    return np.array(rows)
def solve(cells,tg,tries=80,seed=0):
    rnd=np.random.default_rng(seed); out=[]
    for t in range(tries):
        x=rnd.normal(size=9)+1j*rnd.normal(size=9)
        for it in range(100):
            f=F(x,cells,tg)
            if np.linalg.norm(f)<1e-15: break
            dx=np.linalg.lstsq(J(x,cells,tg),-f,rcond=None)[0]; x=x+dx
        if np.linalg.norm(F(x,cells,tg))<1e-13:
            s=np.linalg.svd(J(x,cells,tg),compute_uv=False)
            out.append((x.reshape(3,3), s[-1]))
    return out
def rot(u): u=np.array(u,dtype=complex); return 2*np.outer(u,u)-np.eye(3)
def closure(gens,cap):
    I=np.eye(3,dtype=complex); key=lambda A: tuple(np.round(A,7).flatten())
    seen={key(I)}; fr=[I]
    while fr:
        nf=[]
        for A in fr:
            for g in gens:
                B=A@g; k=key(B)
                if k not in seen:
                    seen.add(k); nf.append(B)
                    if len(seen)>cap: return None
        fr=nf
    return len(seen)
def kind(O):
    if np.max(np.abs(O.imag))<1e-11: return 'compact'
    # SO(2,1) pattern: some row/col scaling by i makes it real
    re=np.abs(O.imag)<1e-11; im=np.abs(O.real)<1e-11
    if np.all(re|im): return 'real-hyperbolic'
    return 'complex'
if __name__=='__main__':
    out=[]
    for name,cells in PAT.items():
        it=itertools.combinations_with_replacement(vals,3) if name=='diag' else itertools.product(vals,repeat=3)
        for tg in it:
            seen=set()
            for O,smin in solve(cells,list(tg)):
                key=tuple(np.round(np.abs(O.flatten()),8))
                if key in seen: continue
                seen.add(key)
                if np.any(np.abs(np.abs(O)-1)<1e-9): out.append((name,tg,'H1∩H2≠1',None,O,smin)); continue
                gens=[rot(e) for e in np.eye(3)]+[rot(O[:,j]) for j in range(3)]
                n=closure(gens,CAP)
                out.append((name,tg,'finite' if n else kind(O),n,O,smin))
    st=collections.Counter((o[0],o[2],'isolated' if o[5]>1e-8 else 'curve') for o in out)
    for k,v in sorted(st.items()): print(k,v)
    pickle.dump(out,open('rigid3v2_%s.pkl'%'_'.join(map(str,KS)),'wb'))
