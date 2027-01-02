# Polish a stored leg in quad precision with exact target values (label 1 = infinity, labels 2..5 in {1,-1,i,-i}), using qtrack.c with one vertex (Newton only).
import pickle,subprocess,sys
from decimal import Decimal as Dm,getcontext
getcontext().prec=60
exec(open('controls.py').read().split("def jq")[0])
import numpy as np
D='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/fill10/'
n=10
def polyroots_dm(co):   # Durand-Kerner in Decimal-complex (co low->high), start from numpy roots
    deg=len(co)-1
    z=[Cx(Dm(str(float(r.real))),Dm(str(float(r.imag)))) for r in np.roots([complex(float(c.a),float(c.b)) for c in reversed(co)])]
    for it in range(60):
        mx=Dm(0)
        for i in range(deg):
            v=Cx(0)
            for c in reversed(co): v=v*z[i]+c
            den=co[-1]
            for j in range(deg):
                if j!=i: den=den*(z[i]-z[j])
            dz=v/den; z[i]=z[i]-dz; mx=max(mx,dz.ab())
        if mx<Dm('1e-40'): break
    return z
def ev(c,co):
    s=Cx(0)
    for a in reversed(co): s=s*c+a
    return s
def leg_input(d):
    u=[Cx(Dm(a),Dm(b)) for a,b in d['uq']]; p=u[:n+1]; q=u[n+1:2*n+2]; cs=u[2*n+2:]
    # critical polynomial P'Q-PQ' (degree <= 2n-2)
    dp=[p[i]*i for i in range(1,n+1)]; dq=[q[i]*i for i in range(1,n+1)]
    W=[Cx(0)]*(2*n)
    for i in range(n):
        for j in range(n+1):
            W[i+j]=W[i+j]+dp[i]*q[j]-p[j]*dq[i]
    while W and W[-1].ab()<Dm('1e-30'): W.pop()
    rts=polyroots_dm(W)
    # the 3 fixed critical points = roots not matching stored ones
    fixed=[r for r in rts if min((r-c).ab() for c in cs)>Dm('1e-9')]
    if len(fixed)!=3: return None,'fixed %d (deg %d)'%(len(fixed),len(W)-1)
    allc=fixed+cs
    T={2:None}; targ=[Cx(1),Cx(-1),Cx(0,1),Cx(0,-1)]
    ys=[]; err=Dm(0)
    for c in allc:
        P,Q=ev(c,p),ev(c,q)
        if Q.ab()<Dm('1e-8')*P.ab(): ys.append(1); continue
        w=P/Q; k=min(range(4),key=lambda k:(w-targ[k]).ab()); err=max(err,(w-targ[k]).ab()); ys.append(('t',k))
    return (p,q,fixed,cs,ys,err),None
if __name__=='__main__':
    f=sys.argv[1]; d=pickle.load(open(D+f,'rb'))
    r,e=leg_input(d); print(f,e if e else 'max |f(c)-target| %.1e'%float(r[5]), [y for y in r[4]] if r else '')

def leg_input2(d):
    u=[Cx(Dm(a),Dm(b)) for a,b in d['uq']]; p=u[:n+1]; q=u[n+1:2*n+2]; cs=u[2*n+2:]
    dp=[p[i]*i for i in range(1,n+1)]; dq=[q[i]*i for i in range(1,n+1)]
    W=[Cx(0)]*(2*n)
    for i in range(n):
        for j in range(n+1): W[i+j]=W[i+j]+dp[i]*q[j]-p[j]*dq[i]
    while W and W[-1].ab()<Dm('1e-30'): W.pop()
    rts=polyroots_dm(W)
    rem=list(rts)
    for c in cs:
        k=min(range(len(rem)),key=lambda k:(rem[k]-c).ab()); rem.pop(k)
    fixed=rem
    if len(fixed)!=3: return None,'fixed %d deg %d'%(len(fixed),len(W)-1)
    targ=[Cx(1),Cx(-1),Cx(0,1),Cx(0,-1)]; ys=[]; err=Dm(0)
    for c in fixed+cs:
        P,Q=ev(c,p),ev(c,q)
        if Q.ab()<Dm('1e-6')*P.ab(): ys.append(1); continue
        w=P/Q; k=min(range(4),key=lambda k:(w-targ[k]).ab()); err=max(err,(w-targ[k]).ab()); ys.append(2+k)
    return (u,fixed,ys,err),None
def s(z): return '%s %s'%(z.a,z.b)
def polish(d):
    r,e=leg_input2(d)
    if e: return None,e
    u,fixed,ys,err=r
    j=max(range(2*n+2),key=lambda i:u[i].ab()); L=[Cx(0)]*(2*n+2); L[j]=Cx(1)/u[j]
    lines=['%d %d'%(n,len(ys)),' '.join(map(str,ys))]+[s(c) for c in fixed]+[s(x) for x in L]
    lines+=['1',' '.join(s(w) for w in [Cx(0),Cx(1),Cx(1),Cx(-1),Cx(0,1),Cx(0,-1)]),'1']+[s(x) for x in u]
    _pr=subprocess.run([__import__('os').environ.get('QT','./qtrack')],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=dict(__import__('os').environ,QDBG='1')); out=_pr.stdout.split('\n')
    _dl=[l for l in _pr.stderr.split('\n') if l.startswith('init df')]
    dl=float(_dl[-1].split()[-1]) if _dl else -1
    st=out[0].split()[0]
    if st!='1': return None,'newton failed (err %.1e)'%float(err)
    unew=[Cx(Dm(a),Dm(b)) for a,b in (l.split() for l in out[1:1+len(u)])]
    k=1+len(u); odd={}
    while k<len(out) and out[k].startswith('label'):
        pr=out[k].split(); y=int(pr[1]); deg=int(pr[3]); ninf=int(pr[5]); odd[y]=([tuple(out[k+1+i].split()) for i in range(deg)],ninf); k+=1+deg
    shift=max((a-b).ab() for a,b in zip(unew,u))
    return {'odd':odd,'shift':float(shift),'err':float(err),'newton_last':dl},None
