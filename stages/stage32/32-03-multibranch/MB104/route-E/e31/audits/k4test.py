import pickle, mpmath as mp, numpy as np, sys
mp.mp.dps=60
D=pickle.load(open('/mnt/project-files/deg6near/all_6.pkl','rb'))
B=pickle.load(open('/mnt/project-files/deg6near/near66_s%s.pkl'%sys.argv[1],'rb'))
def pmul(a,b):
    r=[mp.mpc(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b,s=1):
    n=max(len(a),len(b)); a=a+[mp.mpc(0)]*(n-len(a)); b=b+[mp.mpc(0)]*(n-len(b)); return [x+s*y for x,y in zip(a,b)]
def hom(c, l0, l1):  # sum c[m] l0^m l1^(n-m), l0,l1 linear polys [const, s]
    n=len(c)-1; r=[mp.mpc(0)]
    for m in range(n+1):
        t=[mp.mpc(complex(c[m]))]
        for _ in range(m): t=pmul(t,l0)
        for _ in range(n-m): t=pmul(t,l1)
        r=padd(r,t)
    return r
Bpts=[0,None,1,-1,1j,-1j]   # guess; verify below
def pev(c,s): return sum(c[m]*s**m for m in range(len(c)))
K4=[lambda w:w, lambda w:-w, lambda w:(mp.inf if w==0 else 1/w), lambda w:(mp.inf if w==0 else -1/w)]
out=[]
for idx,(fi,qi,M,om,j,h,ii,jj) in enumerate(B[:int(sys.argv[2])]):
    p1,q1,an1,_=D['reps'][fi]; p2,q2,an2,_=D['all'][qi]; n=len(p1)-1
    Mm=[[mp.mpc(complex(x)) for x in r] for r in M]
    s=[mp.mpc(0),mp.mpc(1)]; one=[mp.mpc(1),mp.mpc(0)]
    P1=hom(p1,s,one); Q1=hom(q1,s,one)
    u0=[Mm[0][1],Mm[0][0]]; u1=[Mm[1][1],Mm[1][0]]
    P2=hom(p2,u0,u1); Q2=hom(q2,u0,u1)
    facs=[padd(pmul(P2,Q1),pmul(P1,Q2),-1), padd(pmul(P2,Q1),pmul(P1,Q2),1), padd(pmul(P1,P2),pmul(Q1,Q2),-1), padd(pmul(P1,P2),pmul(Q1,Q2),1)]
    res=[]
    for f in facs:
        while abs(f[-1])<mp.mpf(10)**-40*max(abs(x) for x in f): f=f[:-1]
        deg=len(f)-1
        rts=mp.polyroots(f[::-1],maxsteps=400,extraprec=400)
        res.append((deg, rts))
    # value check: product of factors vs F1-F2 numerator degree
    # count special-point multiplicities per factor
    def p1v(z): return pev([mp.mpc(complex(x)) for x in p1],z)/pev([mp.mpc(complex(x)) for x in q1],z)
    summary=[]
    for k,(deg,rts) in enumerate(res):
        # cluster roots
        cl=[]
        for r in rts:
            for c in cl:
                if abs(c[0]-r)<1e-6: c[1]+=1; break
            else: cl.append([r,1])
        mults=sorted([c[1] for c in cl],reverse=True)
        summary.append((deg, len(rts), mults[:6]))
    O1=[]; V1=[]
    for y in range(6):
        for z in an1[y][0]: O1.append((mp.mpc(z),y))
        for z in an1[y][1]: V1.append((mp.mpc(z),y))
    Minv=np.linalg.inv(M); O2=[];V2=[]
    def tos(z):
        v=Minv@np.array([z,1] if z is not None else [1,0],complex); return mp.mpc(v[0]/v[1])
    for y in range(6):
        for z in an2[y][0]: O2.append((tos(z),y))
        for z in an2[y][1]: V2.append((tos(z),y))
    def near(z,L): return [y for (w,y) in L if abs(w-z)<1e-6]
    jo=sum(1 for (z,y) in O1 if [yy for yy in near(z,O2) if yy//2==y//2])
    jv=sum(1 for (z,y) in V1 if [yy for yy in near(z,V2) if yy//2==y//2])
    jx=sum(1 for (z,y) in O1 if [yy for yy in near(z,V2) if yy//2==y//2])+sum(1 for (z,y) in V1 if [yy for yy in near(z,O2) if yy//2==y//2])
    perf=[]
    for k,(deg,rts) in enumerate(res):
        a=sum(1 for (z,y) in O1 if near(z,O2) and any(abs(r-z)<1e-6 for r in rts))
        v=sum(1 for (z,y) in V1 if near(z,V2) and sum(1 for r in rts if abs(r-z)<1e-5)>=2)
        perf.append((a,v))
    print('   j,jV,jx=',jo,jv,jx,' per-factor (anchors hit, shared-double hit)=',perf, ' sum anchors', sum(a for a,v in perf))
    print(idx,n,'j',j,'h',h,[ (d,nr,m) for d,nr,m in summary]); sys.stdout.flush()
