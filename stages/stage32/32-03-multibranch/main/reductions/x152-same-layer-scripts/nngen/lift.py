# Check on certified n=4,5 legs: with f = P/Q, the Wronskian W = P'Q - PQ' is prop. to prod over double points,
import sys; sys.path.insert(0,"/tmp/gg2/fork_cert")
# and P*Q*(P^4-Q^4) = c * A * D^2 (A = prod over odd points, D = prod over double points).  Hence
# f^*(dz/w) = const * Q dt / sqrt(A) for E: w^2 = z(z^4-1)  (so X_f -> E is unramified, degree n).
import pickle, numpy as np
BV=[0,np.inf,1,-1,1j,-1j]
def poly_from_roots(rs):
    p=np.array([1.0+0j])
    for r in rs:
        if np.isfinite(r): p=np.convolve(p,[1,-r])
    return p
def check(o):
    c=np.array(o['c']); mult=np.array(o['mult']); lab=np.array(o['lab'])
    # move infinity away: random Mobius on source
    a=0.37+0.61j
    t=np.array([1/(x-a) if np.isfinite(x) else 0 for x in c])
    R=lambda b: [t[i] for i in range(len(t)) for _ in range(mult[i]) if lab[i]==b]
    P0=poly_from_roots(R(0)); Qinf=poly_from_roots(R(1)); P1=poly_from_roots(R(2))
    # P = al*P0, Q = Qinf, with P - Q prop to P1: solve al by least squares on coefficients: al*P0 - Qinf = be*P1
    n=len(P0)-1
    M=np.stack([P0,-P1],1); al,be=np.linalg.lstsq(M,Qinf,rcond=None)[0]
    P=al*P0; Q=Qinf
    res1=np.linalg.norm(al*P0-be*P1-Qinf)/np.linalg.norm(Qinf)
    W=np.polysub(np.polymul(np.polyder(P),Q),np.polymul(P,np.polyder(Q)))
    D=poly_from_roots([t[i] for i in range(len(t)) if mult[i]==2])
    A=poly_from_roots([t[i] for i in range(len(t)) if mult[i]==1])
    # W prop D ?
    k=np.trim_zeros(W,'f'); r2=np.linalg.norm(k/k[0]-D/D[0])/np.linalg.norm(D)
    lhs=np.polymul(np.polymul(P,Q),np.polysub(np.polymul(np.polymul(P,P),np.polymul(P,P)),np.polymul(np.polymul(Q,Q),np.polymul(Q,Q))))
    rhs=np.polymul(A,np.polymul(D,D)); lhs=np.trim_zeros(lhs,'f')
    r3=np.linalg.norm(lhs/lhs[0]-rhs/rhs[0])/np.linalg.norm(rhs)
    return res1,r2,r3,len(A)-1,len(D)-1
for m in (4,5):
    S=pickle.load(open(f'/tmp/gg2/fork_gapB/spts{m}.pkl','rb'))
    out=[check(o) for o in S[:40]]
    print(m, 'max residuals (fibre fit, W~D, PQ(P^4-Q^4)~AD^2):', [f'{max(x[i] for x in out):.1e}' for i in range(3)], 'degA,degD', out[0][3:])
