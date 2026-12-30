"""Build the exact Z[i] polynomial G = L * prod_legs (T - b4(leg)) from refined legs.
Usage: python poly_build.py <digits> [layer size: missing roots are recovered by complete_m.py]   -> G_b4.json (coeff lists, ascending; real and imaginary parts as integers), L."""
import pickle, json, sys, math
import flint
from flint import acb, arb, acb_poly, fmpz, ctx
D=int(sys.argv[1]); ctx.prec=int(D*3.33)+64
import os
if os.path.exists(f'b4_{D}.pkl'):
    c=[acb(arb(a),arb(b)) for a,b in pickle.load(open(f'b4_{D}.pkl','rb')).values()]; print('legs (b4 only)',len(c),flush=True)
else:
    legs=pickle.load(open(f'refined_{D}.pkl','rb')); print('legs',len(legs),flush=True)
    c=[]
    for s in legs.values():
        v=[acb(arb(a),arb(b)) for a,b in s]
        c.append(-sum(v[5:10]))          # b4 = -(sum of roots of D)
import os
if os.path.exists('complete1.pkl'):
    # one leg was not tracked; its b4 is fixed by S_all = m/D1 (complete1.py): r = S_all - sum(known)
    (D1,mr,mi),=pickle.load(open('complete1.pkl','rb'))
    r=acb(mr,mi)/D1-sum(c); c.append(r); print('added inferred root',r.str(20),flush=True)
TARGET=int(sys.argv[2]) if len(sys.argv)>2 else len(c)
if len(c)<TARGET:
    import complete_m
    rts=complete_m.recover([x.mid() for x in c],TARGET-len(c))
    if rts is None: print('could not recover the missing roots'); sys.exit(1)
    c+=list(rts); print('added',len(rts),'roots recovered by LLL (complete_m.py)',flush=True)
P=acb_poly.from_roots(c)
n=P.degree(); print('degree',n,flush=True)
PR=[2,3,5,7,11]
# starting exponents scaled by the degree (p=11 1100 layers: per root about 0.065, 1.45, 0.45, 0.45, 1.1), with margin
RATE={2:0.08,3:1.6,5:0.52,7:0.52,11:1.2}; MUL=float(os.environ.get('LMUL','1')); E={p:int(RATE[p]*n*MUL)+30 for p in PR}
if os.environ.get('LSTART'): E.update({int(a):int(b) for a,b in (t.split(':') for t in os.environ['LSTART'].split(','))})
print('start exponents',E,flush=True)
L0=fmpz(1)
for p in PR: L0*=fmpz(p)**E[p]
# one pass: round L0*coefficient to Gaussian integers, checking the distance and that the size leaves room
BIG=arb(10)**(D-400); EPS=arb(10)**(-200)
re=[];im=[];worst=arb(0)
for i in range(n+1):
    x=P[i]*L0
    for part,out in ((x.real,re),(x.imag,im)):
        m=part.mid()
        if abs(m)>BIG: raise RuntimeError('precision too small for L at coefficient %d'%i)
        f=(m+0.5).floor().mid(); d=abs(m-f)
        if d>EPS: print('not integral with start exponents',E,'at coefficient',i); sys.exit(1)
        if d>worst: worst=d
        out.append(f.unique_fmpz())
print('integral with start exponents; worst distance',worst.str(3),flush=True)
# exact part: the smallest L is L0 divided by p^k, k = min over all coefficients of v_p (rational primes; for 2 the
# Gaussian prime (1+i) could allow a half step, but we keep L rational)
def minval(vals,p,cap):
    # smallest p-adic valuation among the nonzero values, at most cap; one big modulus test per value,
    # and a binary search only when the running minimum drops
    k=cap
    for v in vals:
        if v==0 or k==0: continue
        if v % (p**k) == 0: continue
        lo,hi=0,k-1
        while lo<hi:
            mid=(lo+hi+1)//2
            if v % (p**mid)==0: lo=mid
            else: hi=mid-1
        k=lo
    return k
for p in PR:
    k=minval([int(a) for a in re]+[int(b) for b in im],p,E[p])
    E[p]-=k; q=fmpz(p)**k
    re=[a//q for a in re]; im=[b//q for b in im]
    print('exponent of',p,E[p],flush=True)
L=fmpz(1)
for p in PR: L*=fmpz(p)**E[p]
e=E[11]; f=E[2]
print('L =',' * '.join('%d^%d'%(p,E[p]) for p in PR),'digits',len(str(L)),flush=True)
re=[int(a) for a in re]; im=[int(b) for b in im]
print('max distance to Gaussian integers (at the start exponents): %s'%worst.str(3))
print('digits of largest coefficient:',max(len(str(abs(v))) for v in re+im))
json.dump({'what':'L*prod(T-b4) over p=11 layer '+os.path.basename(os.getcwd())+' legs','L':{str(p):E[p] for p in PR},'re':[str(v) for v in re],'im':[str(v) for v in im]},open('G_b4.json','w'))
