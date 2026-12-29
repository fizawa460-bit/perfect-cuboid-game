"""Build the exact Z[i] polynomial G = L * prod_legs (T - b4(leg)) from refined legs.
Usage: python poly_build.py <digits> [layer size: missing roots are recovered by complete_m.py]   -> G_b4.json (coeff lists, ascending; real and imaginary parts as integers), L."""
import pickle, json, sys, math
import flint
from flint import acb, arb, acb_poly, fmpz, ctx
D=int(sys.argv[1]); ctx.prec=int(D*3.33)+64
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
def near_int(x,margin):
    for part in (x.real,x.imag):
        m=part.mid(); f=(m+0.5).floor()
        if abs(m-f)>arb(10)**(-margin): return False
    return True
def digits(x):
    a=abs(x).mid()
    return 0 if a<1 else int(float(a.log())/2.302585)+1
def integral(L,margin=200):
    for i in range(n+1):
        x=P[i]*L
        if digits(x)>D-400: raise RuntimeError('precision too small for L at coefficient %d (%d digits)'%(i,digits(x)))
        if not near_int(x,margin): return False
    return True
PR=[2,3,5,7,11]; E={2:800,3:5300,5:2450,7:2450,11:2450}
def Lof(E):
    L=fmpz(1)
    for p in PR: L*=fmpz(p)**E[p]
    return L
if not integral(Lof(E)): print('not integral with start exponents',E); sys.exit(1)
for p in PR:
    lo,hi=0,E[p]
    while lo<hi:
        mid=(lo+hi)//2; E2=dict(E); E2[p]=mid
        if integral(Lof(E2)): hi=mid
        else: lo=mid+1
    E[p]=lo; print('exponent of',p,lo,flush=True)
L=Lof(E); e=E[11]; f=E[2]
print('L =',' * '.join('%d^%d'%(p,E[p]) for p in PR),'digits',len(str(L)),flush=True)
re=[];im=[];worst=0.0
for i in range(n+1):
    x=P[i]*L
    a=(x.real.mid()+0.5).floor().mid().unique_fmpz(); b=(x.imag.mid()+0.5).floor().mid().unique_fmpz()
    worst=max(worst,float(abs(x.real-a).mid()),float(abs(x.imag-b).mid()))
    re.append(int(a)); im.append(int(b))
print('max distance to Gaussian integers: %.1e'%worst)
print('digits of largest coefficient:',max(len(str(abs(v))) for v in re+im))
json.dump({'what':'L*prod(T-b4) over p=11 type (0,1,4,5) legs','L':{str(p):E[p] for p in PR},'re':[str(v) for v in re],'im':[str(v) for v in im]},open('G_b4.json','w'))
