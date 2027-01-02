# independent re-computation of the numbers in GGS-GAMMA-GROWTH (theorem G++, G-flat, lemma C'')
Q=lambda j:(j+1)*(j+2)//2
S=lambda r:r*(r+1)*(r+2)//6   # sum_{j<r} Q(j)
def closes(N,k,a):
    return any(Q(r)*(N-a*r)+a*S(r)>k*N*N for r in range(0,N//a+1))
# rows 3,4: N=2n+5, a=1 ; rows 5,6 one orbit: N=2n+6, a=2 ; two orbits: N>=n+3, a=1
bad34=[(k,n) for k in range(1,40) for n in range(max(3*k-4,1),1500) if not closes(2*n+5,k,1)]
bad56=[(k,n) for k in range(1,20) for n in range(max(12*k-4,1),1500) if not closes(2*n+6,k,2)]
print('rows3,4: counterexamples to "n>=3k-4 closes":',bad34[:5])
print('rows5,6: counterexamples to "n>=12k-4 closes":',bad56[:5])
# closed forms
print('a=1: N>=6k-3 closes?', all(closes(N,k,1) for k in range(1,60) for N in range(6*k-3,6*k+200)))
print('a=2: N>=24k-2 closes?', all(closes(N,k,2) for k in range(1,30) for N in range(24*k-2,24*k+200)))
# k<=8 rows 3,4 all n>=20 (multiples of 4) ; k<=2 rows5,6 all n>=20
print('rows3,4 k<=8, n>=20:', all(closes(2*n+5,k,1) for k in range(1,9) for n in range(20,3000,4)))
print('rows5,6 k<=2, n>=20:', all(closes(2*n+6,k,2) for k in range(1,3) for n in range(20,3000,4)))
# lemma C'': two components, a=1, N>=n+3: n>=6k-6
print("C'': n>=6k-6 closes with N=n+3:", all(closes(n+3,k,1) for k in range(1,40) for n in range(max(6*k-6,1),2000)))
# G-flat table: smallest r with Q(r)(N-r)+S(r) > kappa*N^2, N=2n+5
for n in (20,24,32,48,100):
    N=2*n+5; r0=min(r for r in range(N+1) if Q(r)*(N-r)+S(r)>N*N)
    kmax=max(k for k in range(1,200) if closes(N,k,1))
    print('G-flat n=%d N=%d r0=%d lambda=%d  G++ max k=%d'%(n,N,r0,2*r0+1,kmax))
N=45; print('n=20 kappa->min r:',{kap:min([r for r in range(N+1) if Q(r)*(N-r)+S(r)>kap*N*N] or [None]) for kap in (1,2,4,8,9)})
