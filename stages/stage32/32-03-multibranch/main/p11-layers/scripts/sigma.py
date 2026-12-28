"""Anti-holomorphic symmetry x -> 1/conj(x) (values on the unit circle are preserved, 0<->inf):
leg (r,s,alpha,beta) -> (C/conj(s), C/conj(r), C/conj(alpha), C/conj(beta)), C = conj(prod s^2/prod r^2)."""
import pickle, rt
from rt import ZB, M
sols=pickle.load(open('rt_all.pkl','rb')); print('before',len(sols))
new=0; same=0; bad=0
for k,s in list(sols.items()):
    v=rt.deser(s); r=v[:M]; sd=v[M:2*M]
    C=1
    for x in sd: C*=x*x
    for x in r: C/=x*x
    C=C.conjugate()
    w=[C/x.conjugate() for x in sd]+[C/x.conjugate() for x in r]+[C/x.conjugate() for x in v[2*M:]]
    w=[x.mid() for x in w]
    w,ok,_=rt.newton(w,ZB,it=10,tol=1e-60)
    if not ok: bad+=1; continue
    kk=rt.key(w)
    if kk==k: same+=1
    elif kk in sols: pass
    else: sols[kk]=rt.ser(w); new+=1
print('sigma: new',new,'fixed',same,'bad',bad,'after',len(sols))
pickle.dump(sols,open('rt_all.pkl','wb'))
