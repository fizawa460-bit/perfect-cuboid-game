import math, sys
src=open('/home/user/work/chain22.py').read(); head=src[:src.index('L10 = log(10)')]
g={}; exec(compile(head.replace('EPS0 = 0.2\n','EPS0 = 0.13\n'),'m','exec'),g)
log=math.log; L=g['L']; K1=g['K1']; B=g['BETA']; GA=g['GAMMA']; H=g['HFAC']; AV=g['A_V']
al=2*math.pi/(2*L); sig=math.sqrt(1+al*al); r1=math.asinh(1/sig); EPS0=0.13; TAUS=5.0; SEED=4.8969
print("K1=%.4f beta=%.6f gamma=%.4f h=%.4f sigma=%.4f r1=%.4f AV=%.4f"%(K1,B,GA,H,sig,r1,AV))
def lse(*v):
    m=max(v); return m+log(sum(math.exp(x-m) for x in v))
def lsinh(x): return x-log(2)+log(1-math.exp(-2*x))
def lcoshm1(x): return x-log(2)+log(1+math.exp(-2*x)-2*math.exp(-x)) if x>1 else log(math.cosh(x)-1)
def kap(T): return 1+log(B*K1/L)+log((1+H*GA)*T+0.5)
# exact (unsimplified) direct term: beta K1 e^{1-tc}(Le^L + sinh L); rotation: h*2 beta gamma K1 Lm e^{1-tc} sinh(L+)
def direct(Lp,tc): return B*K1*math.exp(1-tc+Lp)*(Lp+math.exp(lsinh(Lp)-Lp))
def rot(Lp,Lm,tc): return H*2*B*GA*K1*Lm*math.exp(1-tc+lsinh(Lp))
def ok(T, verbose=False):
    k=kap(T); Lam=T-k; rho=(Lam-L)/2
    Lm=max(Lam,SEED)
    D=direct(Lam,T)+rot(Lam,Lm,T)               # link of length < Lam from an anchor of depth >= T
    Em=direct(Lm,T)                               # E^- (reverse step, also start depth >= T)
    c1 = D<L and Em<L
    c2 = T-Lam/2-1>=TAUS                          # link path depth
    s=rho+1
    e=direct(s,T)+rot(s,Lm,T)
    c3 = e<EPS0 and T-s-1>=TAUS                   # final transport, depth floor along it
    c4 = rho-L/2>=r1 and T>=10.78+L               # P'' start, seed depth
    if verbose: print(T,k,Lam,rho,D,Em,e,T-s-1)
    return c1 and c2 and c3 and c4
Ts=[12.0+0.01*i for i in range(200000)]
first=next(T for T in Ts if ok(T)); print("first valid T", first)
assert all(ok(T) for T in Ts if T>=first)
ok(first,True); ok(40,True)
def lNv(R): return lcoshm1(R+L/2)-log(math.cosh(L/2)-1)
def bad(la,T,k=4,floor=True,nvshift=L/2,ffac=2):
    r=(T-kap(T))/2-L
    near=log(k)+lNv(T+nvshift)
    area=log(2*math.pi)+la-log(AV)-(r-r1)/sig
    v=[near,area]
    if floor: v.append(log(sig*k*ffac*math.pi/AV)+lsinh(T))
    return lse(*v)
R0=10.78+L
def bound(const,tc,sd=19,**kw):
    lnear=log(4)+lNv(R0)
    def rhs(la):
        m=min(bad(la,first+0.05*i,**kw) for i in range(int((3*la+200)/0.05)))
        return lse(log(const),log(tc*sd)+lse(lnear,m))
    lo,hi=1.0,300.0
    for _ in range(40):
        mid=(lo+hi)/2
        if rhs(mid)>=mid: lo=mid
        else: hi=mid
    la=lo
    Tst=min((bad(la,first+0.05*i,**kw),first+0.05*i) for i in range(int((3*la+200)/0.05)))[1]
    return la/log(10),Tst
for lab,cst,tc in [("id",1,1.5),("id,tau",3,3.5),("A3",5,25/6),("S3",11,49/6)]:
    print(lab, "%.2f T*=%.2f"%bound(cst,tc), " nofloor %.2f"%bound(cst,tc,floor=False)[0],
          " tight(N_v(T),floor k pi sinh T, no lnear-dup) %.2f"%bound(cst,tc,ffac=1,nvshift=L/2)[0])
