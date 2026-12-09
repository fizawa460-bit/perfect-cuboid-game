# ②′ の確認: 不分岐の根(Q_q の点)で標準形の全係数を 7 進で求め、標数 7 で非退化(良い還元)か判定
import sys,pickle,cypari2
pari=cypari2.Pari(); pari.allocatemem(8*10**9)
name=sys.argv[1]; DPS=int(sys.argv[2]); g=int(sys.argv[3]); K=int(sys.argv[4])
E=[int(v) for v in sys.argv[5].split(',')]
p=7; n=7; m=3
S=pari(2)**E[0]*pari(3)**E[1]*pari(5)**E[2]*pari(7)**E[3]
pari.set_real_precision(DPS-30)
res=pickle.load(open(f'h7_{name}_{DPS}.pkl','rb'))
C=[[pari(s.replace('j','*I')) for s in c] for c,err in res]   # n0,n1,n2,d0,d1,d2
TI=int(sys.argv[6]) if len(sys.argv)>6 else 1
th=[c[TI] for c in C]
x=pari('x')
def tree(L):
    if len(L)==1: return x-L[0]
    h=len(L)//2; return tree(L[:h])*tree(L[h:])
P=tree(th)
mind=min(abs(th[a]-th[b]) for a in range(len(th)) for b in range(a))
print('n entries',len(th),'min distance',float(mind),flush=True)
def rec(poly,deg):
    out=0; worst=-10**9
    for k in range(deg+1):
        z=S*poly.polcoef(k); re=pari.round(pari.real(z)); im=pari.round(pari.imag(z))
        e=abs(re+pari('I')*im-z)
        if e!=0: worst=max(worst,float(pari.log(e)/pari.log(10)))
        out+= (re+pari('I')*im)/S*x**k
    return out,worst
Pr,w=rec(P,len(th)); print('P residual',w,flush=True)
Qs=[]
for k in [j for j in range(6) if j!=TI]:
    Q=0
    for j,t in enumerate(th):
        Q+=C[j][k]*pari.divrem(P,x-t)[0]
    Q=pari.simplify(Q)
    Qr,w=rec(Q,len(th)-1); print('Q',k,'residual',w,flush=True); Qs.append((k,Qr))
pickle.dump((str(Pr),[(k,str(q)) for k,q in Qs]),open(f'gq_{name}.pkl','wb'))
# 7 進
T=pari.ffinit(p,g,'t'); T=pari.lift(T)  # Z 係数のモニック
Pc=pari(str(Pr).replace('I','(-I)')); Nq=pari.simplify(Pr*Pc/pari.gcd(Pr,Pc))
Nq=Nq*pari.denominator(pari.content(Nq)); Nq=Nq/pari.content(Nq)
iota=pari.polrootspadic(x**2+1,[T,p],K)
# 整数の傾き s の線分ごとに残差多項式の単根を F_q で取り、7^s·r から Newton で持ち上げる
d=int(pari.poldegree(Nq)); cs=[Nq.polcoef(k) for k in range(d+1)]
pts=sorted((k,int(pari.valuation(c,p))) for k,c in enumerate(cs) if c!=0)
h=[]
for q in pts:
    while len(h)>=2 and (h[-1][1]-h[-2][1])*(q[0]-h[-2][0])>=(q[1]-h[-2][1])*(h[-1][0]-h[-2][0]): h.pop()
    h.append(q)
print('deg Nq',d,'hull',h,flush=True)
F=pari.ffgen(pari.Mod(1,p)*T,'t')
dN=pari.deriv(Nq,'x'); rts=[]
for (x1,y1),(x2,y2) in zip(h,h[1:]):
    if (y1-y2)%(x2-x1): continue
    sv=(y1-y2)//(x2-x1)
    res_poly=sum(pari.Mod(cs[k]*pari(p)**(sv*k-(y1+sv*x1)),p)*x**(k-x1) for k in range(x1,x2+1) if cs[k]!=0 and int(pari.valuation(cs[k],p))+sv*k==y1+sv*x1)
    # F_49 上で因数分解し、単純な既約因子ごとに根を1つだけ取る(同じ因子の根はフロベニウスで共役)
    T2=pari('t^2+1') if False else None
    fa=pari.factormod(pari.lift(res_poly),[T,p]); rr=[]
    seen=set()
    for j in range(len(fa[0])):
        if int(fa[1][j])!=1: continue
        f=fa[0][j]; rr.append(-f.polcoef(0)/f.polcoef(1))
    # 同じ F_49 既約因子の根をまとめる: 根 r の最小多項式(F_49 上)で代表を1つに
    fa49=pari.factormod(pari.lift(res_poly),[pari('t^2+1'),p])
    reps=[]
    for j in range(len(fa49[0])):
        if int(fa49[1][j])!=1: continue
        phi=pari.lift(fa49[0][j])
        # phi の係数は t(=i) の多項式。T の世界での i の値で写す
        iq=pari.polrootsmod(pari('x^2+1'),[T,p])[0]
        phiT=pari.subst(phi,'t',pari.lift(pari.lift(iq))) if False else None
        reps.append(int(pari.poldegree(phi)))
    print('   F_49 simple factor degrees',reps,flush=True)
    # 代表: 各 F_q 根について、すでに取った根の Frobenius(q=49 乗)像なら飛ばす
    chosen=[]
    for r0 in rr:
        dup=False
        for c0 in chosen:
            y=c0
            for _ in range(80):
                y=y**49
                if y==r0: dup=True; break
                if y==c0: break
            if dup: break
        if not dup: chosen.append(r0)
    rr=chosen
    print('slope',sv,'segment',x2-x1,'residual roots in F_q',len(rr),flush=True)
    for r0 in rr:
        z=pari.lift(pari.lift(pari.Mod(1,p)*r0)) if False else pari.lift(pari.lift(r0))
        th=pari.Mod(pari(p)**sv*(z+pari(f"O({p}^{K})")),T)
        for it in range(14):
            th=th-pari.subst(Nq,'x',th)/pari.subst(dN,'x',th)
        print('  lifted: v Nq(th)=',pari.valuation(pari.subst(Nq,'x',th),p),'v th',pari.valuation(th,p),'prec',pari.padicprec(pari.lift(th).polcoef(0),p),flush=True)
        if pari.valuation(pari.subst(Nq,'x',th),p) > K//2: rts.append(th)
        else: print('  NOT CONVERGED, dropped',flush=True)
Pu=pari(str(Pr).replace('I','u')); Qsu=[(k,pari(str(q).replace('I','u'))) for k,q in Qs]
dP=pari.deriv(Pu,'x')
good=0; bad=0; out=[]
for r in rts:
    vv=[]
    for io in iota:
        vv.append(int(pari.valuation(pari.subst(pari.subst(Pu,'u',io),'x',r),p)))
    print('v P(theta) for two i:',vv,flush=True)
    for io in [iota[0] if vv[0]>vv[1] else iota[1]]:
        ev=lambda pol: pari.substpol(pari.subst(pol,'x',r),'I',io) if False else pari.subst(pari.subst(pol,'u',io),'x',r)
        co={TI:r}
        for k,Q in Qsu: co[k]=ev(Q)/ev(dP)
        vals={k:int(pari.valuation(v,p)) for k,v in co.items()}
        Nz=x**3+co[2]*x**2+co[1]*x+co[0]; Dz=x**3+co[5]*x**2+co[4]*x+co[3]
        Wz=Nz*Dz+2*x*(pari.deriv(Nz,'x')*Dz-Nz*pari.deriv(Dz,'x'))
        rz=(x**4*Nz**8-Dz**8)%Wz
        print('   7-adic identity residual valuations',[int(pari.valuation(rz.polcoef(k),p)) for k in range(6)],flush=True)
        integral=all(v>=0 for v in vals.values())
        info=(vals,integral)
        if integral:
            red=lambda v: pari.Mod(1,p)*pari.lift(pari.truncate(pari.lift(v))) if False else v
            # 標数 7 へ: 各係数を F_q の元へ
            F=pari.ffgen(pari.Mod(1,p)*T,'t')
            def toff(v):
                L=pari.lift(v)   # Q_p[t] の多項式
                return sum(pari.truncate(L.polcoef(j))%p*F**j for j in range(int(pari.poldegree(L,'t'))+1)) if pari.poldegree(L,'t')>=0 else 0*F
            a=[toff(co[k]) for k in (0,1,2)]; b=[toff(co[k]) for k in (3,4,5)]
            N=x**3+a[2]*x**2+a[1]*x+a[0]; D=x**3+b[2]*x**2+b[1]*x+b[0]
            W=N*D+2*x*(pari.deriv(N,'x')*D-N*pari.deriv(D,'x'))
            Fp=x**4*N**8-D**8
            diag=dict(div=(Fp%W==0),N0=N.polcoef(0)!=0,D0=D.polcoef(0)!=0,gNDdeg=int(pari.poldegree(pari.gcd(N,D))),gWND=int(pari.poldegree(pari.gcd(W,N*D))),gWW=int(pari.poldegree(pari.gcd(W,pari.deriv(W,'x')))),degW=int(pari.poldegree(W)))
            print('   diag',diag,flush=True)
            ok=(Fp%W==0) and N.polcoef(0)!=0 and D.polcoef(0)!=0 and pari.poldegree(pari.gcd(N,D))==0 \
               and pari.poldegree(pari.gcd(W,N*D))==0 and pari.poldegree(pari.gcd(W,pari.deriv(W,'x')))==0 \
               and pari.poldegree(pari.gcd(N,pari.deriv(N,'x')))==0 and pari.poldegree(pari.gcd(D,pari.deriv(D,'x')))==0
            if ok:
                R=Fp/W**2; ok=pari.poldegree(pari.gcd(R,pari.deriv(R,'x')))==0 and pari.poldegree(pari.gcd(R,W))==0
            info=(vals,integral,'GOOD' if ok else 'degenerate')
            good+=ok; bad+= (not ok)
        else: bad+=1
        out.append(info); break
print(name,'unramified roots checked',len(out),'good',good,'not good',bad)
for o in out[:20]: print(o)
