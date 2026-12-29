"""One leg missing: find its b4 = r from integrality of the top coefficients of prod(T - b4).
c1 = -(S_known + r) must lie in (1/D1) Z[i];  e2 = e2_known + r*S_known must lie in (1/D2) Z[i]."""
import pickle, math
from flint import acb, arb, ctx, fmpz
ctx.prec=500
sols=pickle.load(open("rt_all.pkl","rb")); VV=[[acb(arb(a),arb(c)) for a,c in s] for s in sols.values()]; b=[-sum(v[5:10]) for v in VV]
S=sum(b); P2=sum(x*x for x in b); E2=(S*S-P2)/2
print('known',len(b))
def nearint(x,D,tol=1e-40):
    y=x*D; return float(abs(y.real-y.real.mid().floor().mid()-0.5*0) .mid())  # placeholder
def dist(x):
    a=x.real.mid(); c=x.imag.mid()
    return max(float(abs(a-(a+0.5).floor()).mid()),float(abs(c-(c+0.5).floor()).mid()))
R=45.0; hits=[]
for D1 in [1,2,3,4,6,9,12,18,27,33,99]:
    D2=fmpz(2)**8*fmpz(3)**12*fmpz(5)**6*fmpz(7)**6*fmpz(11)**6
    # S_all = m/D1 with m Gaussian integer, r = S_all - S
    cr=S; lo_re=int(math.floor((float(cr.real.mid())-R)*D1)); hi_re=int(math.ceil((float(cr.real.mid())+R)*D1))
    lo_im=int(math.floor((float(cr.imag.mid())-R)*D1)); hi_im=int(math.ceil((float(cr.imag.mid())+R)*D1))
    for mr in range(lo_re,hi_re+1):
        for mi in range(lo_im,hi_im+1):
            r=acb(mr,mi)/D1-S
            if float(abs(r).mid())>R: continue
            if dist((E2+r*S)*D2)<1e-60: hits.append((D1,mr,mi,r))
    print('D1',D1,'hits',len(hits),flush=True)
    if hits: break
for h in hits: print(h[0],h[1],h[2],h[3].str(30))
pickle.dump([(h[0],h[1],h[2]) for h in hits],open('complete1.pkl','wb'))
