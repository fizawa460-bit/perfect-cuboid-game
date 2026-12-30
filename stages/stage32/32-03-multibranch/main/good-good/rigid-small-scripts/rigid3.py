# (V4,V4) rigid configurations: three cells of O (= <e_i,f_j>) carry finite-order products, O_ij^2 = cos^2(pi j/k).
# Patterns of 3 cells up to row/column permutation and transpose: 'row' (one full row: F6/F11), 'L' (two in row 0,
# one below one of them), 'split' (two in row 0, one in row 1 in the third column), 'diag'.
# For angles with k in KS (all j coprime to k, j/k < 1/2 up to cos^2 symmetry, and k=2 giving 0), solve the
# 9x9 polynomial system (O^T O = I, three squared entries) by Newton from random complex starts, dedupe up to
# signs/permutations of frames, and classify Gamma = <H1,H2>: finite (closure <= CAP), real-compact, or
# loxodromic-containing (then a ping-pong free pair is searched in pingpong.py).
import cmath, math, random, itertools, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
KS=[int(x) for x in os.environ.get('KS','2,3,4,5,6').split(',')]
CAP=int(os.environ.get('CAP','400'))
vals=set()
for k in KS:
    for j in range(1,k):
        if math.gcd(j,k)==1:
            v=math.cos(math.pi*j/k)**2
            if v<1-1e-12: vals.add(round(v,12))
vals=sorted(vals)
PAT={'L':[(0,0),(0,1),(1,0)],'split':[(0,0),(0,1),(1,2)],'diag':[(0,0),(1,1),(2,2)]}
def residual(x,cells,targets):
    O=x.reshape(3,3)
    r=list((O.T@O-np.eye(3))[np.triu_indices(3)])
    for (i,j),t in zip(cells,targets): r.append(O[i,j]**2-t)
    return np.array(r)
def jac(x,cells,targets,h=1e-7):
    f0=residual(x,cells,targets); J=np.zeros((len(f0),9),dtype=complex)
    for k in range(9):
        e=np.zeros(9,dtype=complex); e[k]=h
        J[:,k]=(residual(x+e,cells,targets)-f0)/h
    return J
def solve(cells,targets,tries=60,seed=0):
    rnd=np.random.default_rng(seed); sols=[]
    for t in range(tries):
        x=rnd.normal(size=9)+1j*rnd.normal(size=9)
        for it in range(80):
            f=residual(x,cells,targets)
            if np.linalg.norm(f)<1e-13: break
            J=jac(x,cells,targets)
            dx=np.linalg.lstsq(J,-f,rcond=None)[0]; x=x+dx
        if np.linalg.norm(residual(x,cells,targets))<1e-10:
            sols.append(x.reshape(3,3))
    return sols
def canon(O):
    # invariant up to signs of rows/columns: squared entries matrix, up to nothing else (cells fixed)
    return tuple(np.round(O**2,6).flatten())
def rot_pi(u):
    u=np.array(u,dtype=complex); return 2*np.outer(u,u)-np.eye(3)
def closure(gens,cap):
    seen={}; I=np.eye(3,dtype=complex); fr=[I]
    def key(A): return tuple(np.round(A,5).flatten())
    seen[key(I)]=1
    while fr:
        nf=[]
        for A in fr:
            for g in gens:
                B=A@g; k=key(B)
                if k not in seen:
                    seen[k]=1; nf.append(B)
                    if len(seen)>cap: return None
        fr=nf
    return len(seen)
if __name__=='__main__':
    out=[]
    for name,cells in PAT.items():
        for targets in itertools.combinations_with_replacement(vals,3) if name=='diag' else itertools.product(vals,repeat=3):
            sols=solve(cells,list(targets))
            seen=set()
            for O in sols:
                c=canon(O)
                if c in seen: continue
                seen.add(c)
                gens=[rot_pi(e) for e in np.eye(3)]+[rot_pi(O[:,j]) for j in range(3)]
                n=closure(gens,CAP)
                real=np.allclose(O.imag,0,atol=1e-9) or np.allclose((O**2).imag,0,atol=1e-9) and np.all((O**2).real>-1e-9)
                out.append((name,targets,n,real,c,O))
    import collections
    st=collections.Counter((o[0],'finite' if o[2] else ('compact-infinite' if o[3] else 'loxodromic?')) for o in out)
    for k,v in sorted(st.items()): print(k,v)
    import pickle; pickle.dump(out,open('rigid3_%s.pkl'%'_'.join(map(str,KS)),'wb'))
