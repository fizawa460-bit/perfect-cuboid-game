# 標準形 f = x N^2/D^2(N,D モニック次数 m)、条件: W | x^4 N^8 - D^8 (W = N D + 2x(N'D - N D'))
import sys, cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
n=int(sys.argv[1]); m=(n-1)//2
# 変数の優先順位: x を最優先にするため先に作る
pari('x')
ns=[f'a{k}' for k in range(m)]; ds=[f'b{k}' for k in range(m)]
for v in ns+ds: pari(v)
N=pari('x^%d'%m+''.join(f'+{ns[k]}*x^{k}' for k in range(m)))
D=pari('x^%d'%m+''.join(f'+{ds[k]}*x^{k}' for k in range(m)))
dN=pari.deriv(N,'x'); dD=pari.deriv(D,'x')
W=N*D+2*pari('x')*(dN*D-N*dD)
F=pari('x')**4*N**8-D**8
R=F % W
eqs=[R.polcoef(k,'x') for k in range(int(pari.poldegree(W,'x')))]
h=[N.polcoef(0,'x'), D.polcoef(0,'x')]
out=open(f'eq{n}.txt','w')
out.write(',\n'.join(str(e) for e in eqs)+'\n')
open(f'vars{n}.txt','w').write(','.join(ns+ds))
open(f'W{n}.txt','w').write(str(W)+'\n'+str(N)+'\n'+str(D)+'\n')
print('eqs',len(eqs),'max len',max(len(str(e)) for e in eqs))
