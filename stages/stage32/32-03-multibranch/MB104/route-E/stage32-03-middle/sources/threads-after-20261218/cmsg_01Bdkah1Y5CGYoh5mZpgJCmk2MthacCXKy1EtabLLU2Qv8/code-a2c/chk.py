import sys
fn=sys.argv[1]
D={int(l.split()[0]):(int(l.split()[1]),int(l.split()[2])) for l in open(fn) if len(l.split())==3}
s=lambda n: sum(x for x in range(1,n+1) if n%x==0)
M=max(D)+1
g=[0]*M
for d,(al,ad) in D.items(): g[d]=ad-2*al
F=[s(n) if n%2 else 0 for n in range(M)]
q=[0]*M
for k in range(M-1):
    q[k]=g[k+1]-sum(F[j]*q[k+1-j] for j in range(2,k+2))
print(fn,'quotient:',[(k,q[k]) for k in range(M-1) if q[k]])
print(' ratio alt/adj:',[(d,round(D[d][0]/D[d][1],4)) for d in sorted(D) if D[d][1]])
