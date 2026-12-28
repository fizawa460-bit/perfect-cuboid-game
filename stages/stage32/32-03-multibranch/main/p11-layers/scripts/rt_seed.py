"""Convert y-system seeds (sols.pkl: N(5),D(5) coeffs, y(10) grouped [-1 | i x4 | -i x5]) to root coordinates."""
import pickle, sys
import rt
from rt import acb, arb, acb_poly, ctx, M, ZB
X=acb_poly([0,1])
def conv(w):
    old=ctx.prec; ctx.prec=1600
    w=[acb(arb(a),arb(b)) for a,b in w]
    N=acb_poly(list(w[:M])+[acb(1)]); D=acb_poly(list(w[M:2*M])+[acb(1)]); y=w[2*M:]
    r=N.roots(tol=arb(2)**-1200); s=D.roots(tol=arb(2)**-1200)
    grp={1:[0],2:[1,2,3,4],3:[5,6,7,8,9]}; v=list(r)+list(s)
    for j in rt.ACT:
        A=acb_poly([1])
        for i in grp[j]: A=A*(X-y[i])
        L=X*N*N-ZB[j]*D*D
        B,rem=divmod(L,A*A)
        beta=B.roots(tol=arb(2)**-1200) if B.degree()>1 else [-B[0]/B[1]]
        v+= [y[i] for i in grp[j]] + list(beta)
    ctx.prec=old
    return [x.mid() for x in v]
if __name__=='__main__':
    sols=pickle.load(open('sols.pkl','rb')); out={}
    for n,(k,w) in enumerate(sols.items()):
        try: v=conv(w)
        except Exception as e: print('conv fail',n,e); continue
        v2,ok,it=rt.newton(v,ZB,it=12,tol=1e-60)
        sc=min(rt.scales(v2))
        print(n,'newton',ok,it,'min scale %.2e'%sc,flush=True)
        if ok: out[rt.key(v2)]=rt.ser(v2)
    pickle.dump(out,open('rt_sols.pkl','wb')); print('seeds',len(out))
