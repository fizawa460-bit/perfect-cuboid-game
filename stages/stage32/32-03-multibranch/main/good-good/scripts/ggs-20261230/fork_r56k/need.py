# For rows 5/6 single orbit (a=2, N=2n+6): what growth lower bound L(j) would close each open (k,n)?
# Theorem G++ inequality: exists r with a*r<=N and L(r)*(N-a*r) + a*sum_{j<r}L(j) > k*N^2
import math
def closes(L,a,k,N):
    S=0
    for r in range(0,N//a+1):
        if a*r<=N and L(r)*(N-a*r)+a*S>k*N*N: return r
        S+=L(r)
    return None
Q=lambda j:(j+1)*(j+2)//2
cases=[(3,n) for n in (20,24,28)]+[(4,n) for n in range(20,44,4)]
print('WvdD alone:',[(k,n,closes(Q,2,k,2*n+6)) for k,n in cases])
# exponential: L(j)=max(Q(j), ceil(lam^j))
for k,n in cases:
    lo,hi=1.0,3.0
    for _ in range(50):
        mid=(lo+hi)/2
        L=lambda j,m=mid:max(Q(j),math.ceil(m**j))
        if closes(L,2,k,2*n+6) is not None: hi=mid
        else: lo=mid
    # cubic
    clo,chi=0.0,10.0
    for _ in range(50):
        mid=(clo+chi)/2
        L=lambda j,c=mid:max(Q(j),math.ceil(c*j**3))
        if closes(L,2,k,2*n+6) is not None: chi=mid
        else: clo=mid
    # effective boundary a' (real) with WvdD: need N > ~?
    print('k=%d n=%d N=%d  needs exp base >= %.4f  or cubic coeff >= %.4f'%(k,n,2*n+6,hi,chi))
# what a would close with WvdD (integer a only meaningful; report a=1 check)
print('a=1 (boundary 1 per generator) closes:',[(k,n,closes(Q,1,k,2*n+6)) for k,n in cases])
# V4*V4 free growth 3^(j+1)-2
F=lambda j:3**(j+1)-2
print('if Gamma=V4*V4 growth:',[(k,n,closes(F,2,k,2*n+6)) for k,n in cases])
