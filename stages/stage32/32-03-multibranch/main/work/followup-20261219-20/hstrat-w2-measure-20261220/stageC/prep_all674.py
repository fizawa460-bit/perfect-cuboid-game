#!/usr/bin/env python3
"""Combine existing polished legs + regroup/swap-found legs, dedup by a1
tol 1e-6, write legs_all674.npy and gp refinement shards."""
import numpy as np
from twist_hunt import load_system
from mono_own import theta_of

GROUPS=[(1,1),(-1,1),(-1j,1),(1j,3)]
def poly_coeffs(a,b,zeta):
    N=np.array([a[2],a[1],a[0],1],complex)
    D=np.array([b[2],b[1],b[0],1],complex)
    P=np.zeros(8,complex); P[1:]+=np.convolve(N,N); P[:7]-=zeta*np.convolve(D,D)
    return P
def aux_init(a,b,zeta,prof):
    P=poly_coeffs(a,b,zeta); roots=np.roots(P[::-1])
    remaining=list(range(7)); doubles=[]
    for _ in range(prof):
        best=min(((abs(roots[i]-roots[j]),i,j) for ii,i in enumerate(remaining) for j in remaining[ii+1:]))
        _,i,j=best; doubles.append((roots[i]+roots[j])/2)
        remaining.remove(i); remaining.remove(j)
    singles=[roots[i] for i in remaining]
    if prof==3:
        return [singles[0],-sum(doubles),
                doubles[0]*doubles[1]+doubles[0]*doubles[2]+doubles[1]*doubles[2],
                -doubles[0]*doubles[1]*doubles[2]]
    return [doubles[0]]

S,U,L=load_system('mono_sols_111333_polished.npy')
found=np.load('regroup_new_sols.npy')
legs=[]; src=[]
for name,UU in [('ex',U),('fd',found)]:
    for u in UU:
        th=theta_of(S,u)
        if th is not None:
            legs.append(th); src.append(name)
keep=[]
for i,v in enumerate([l[1] for l in legs]):
    if all(abs(v-legs[k][1])>1e-6 for k in keep): keep.append(i)
legs=np.array([legs[i] for i in keep]); src=[src[i] for i in keep]
print('combined distinct a1',len(legs),'found',src.count('fd'))
np.save('legs_all674.npy',legs)
with open('legs_all674_src.txt','w') as f:
    for i,s in enumerate(src): f.write(f'{i} {s}\n')
tpl=open('refine_111333_template.gp').read()
NSHARD=12
for shard in range(NSHARD):
    idxs=list(range(shard,len(legs),NSHARD))
    lines=[]
    for k,i in enumerate(idxs):
        leg=legs[i]
        a=[leg[0],leg[1],leg[2]]; b=[leg[3],leg[4],leg[5]]
        vals=list(leg)
        for zeta,prof in GROUPS:
            vals+=aux_init(a,b,zeta,prof)
        lines.append(f'init[{k+1}]=['+','.join(
            f'({z.real:.17g}+{z.imag:.17g}*I)' for z in vals)+']~;')
    gp=(tpl.replace('__NLEG__',str(len(idxs)))
           .replace('__INIT__','\n'.join(lines))
           .replace('__IDXS__',','.join(str(i) for i in idxs))
           .replace('__SHARD__',str(shard))
           .replace('refined_111333_','refined_all674_'))
    open(f'refine_all674_{shard}.gp','w').write(gp)
print('shards written')
