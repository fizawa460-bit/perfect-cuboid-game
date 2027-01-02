# m=4, fibre types with >=2 full simple fibres: (3,0,3) and (2,2,2). mod p only.
from cover import *
import sys,time
m=4
def quad_disc_cond(F,Pc,Qc,Pe,Qe,e,f,einf,finf):
    # G = Qe*P - Pe*Q (quartic form), divisible by L_e*L_f; quotient quadratic disc (scaled)
    g=[F.sub(F.mul(Qe,Pc[j]),F.mul(Pe,Qc[j])) for j in range(5)]
    # divide by linear forms successively using generic homogeneous division with scaling
    def divlin(g,x,isinf):
        d=len(g)-1
        if isinf:   # root (1:0): top coeff zero; quotient = g[0..d-1] shifted? form sum g_j W^j Z^(d-j), W^d coeff=0 -> divide by Z
            return g[:d]   # coefficients of W^j Z^(d-1-j)
        en,ed=x
        # (ed W - en Z) * sum q_j W^j Z^(d-1-j) = g ; solve from top with scaling by ed: multiply g by ed^(d) to keep integral
        # use recursion q_{d-1}=g_d/ed, q_{j-1}=(g_j + en q_j)/ed ; scale q_j by ed^(d-j)
        q=[None]*d
        q[d-1]=g[d]                       # = ed^1 * true
        for j in range(d-1,0,-1):
            # true q_{j-1} = (g_j + en*trueq_j)/ed ; scaled s_{j-1}=ed^{d-j+1} trueq_{j-1} = ed^{d-j} g_j + en * s_j
            q[j-1]=F.add(F.mul(F.pow_(ed,d-j),g[j]),F.mul(en,q[j]))
        # s_j = ed^{d-j} true q_j ; make uniform: multiply s_j by ed^{j} -> ed^d true q_j
        return [F.mul(F.pow_(ed,j),q[j]) for j in range(d)]
    h=divlin(g,e,einf); h=divlin(h,f,finf)
    c0,c1,c2=h
    return F.sub(F.mul(c1,c1),F.smul(4,F.mul(c2,c0)))
def pow_(F,a,k):
    r=F.const(1)
    for _ in range(k): r=F.mul(r,a)
    return r
PF.pow_=pow_
p=int(sys.argv[1]) if len(sys.argv)>1 else primes_below(1<<26,1)[0]
F=PF(p); P=points(F,m); names=list(P)
quads=list(itertools.combinations(names,4))
cnt=0;surv=[];t0=time.time()
for A in quads:
    for B in quads:
        if set(A)&set(B) or A>B: continue
        rest=[x for x in names if x not in A+B]
        Pl=[P[s] for s in A]; Ql=[P[s] for s in B]
        val={x:(formval(F,Pl,P[x]),formval(F,Ql,P[x])) for x in rest}
        for pr in pairings(rest):
            cnt+=1
            conds=[F.sub(F.mul(val[x][0],val[y][1]),F.mul(val[y][0],val[x][1])) for x,y in pr]
            g=gcdall(F,sorted(conds,key=len)); r,cy=strip_cyclo(F,g)
            if len(r)>1:
                # add discriminant (double point) conditions for type (2,2,2)
                Pc=formcoef(F,Pl); Qc=formcoef(F,Ql)
                extra=[quad_disc_cond(F,Pc,Qc,val[x][0],val[x][1],P[x],P[y],x=='inf',y=='inf') for x,y in pr]
                g2=gcdall(F,[g]+extra); r2,cy2=strip_cyclo(F,g2)
                # type (3,0,3): all four equal
                x0=pr[0][0]; y0=pr[1][0]
                c3=F.sub(F.mul(val[x0][0],val[y0][1]),F.mul(val[y0][0],val[x0][1]))
                g3=gcdall(F,[g,c3]); r3,cy3=strip_cyclo(F,g3)
                surv.append((A,B,pr,len(r)-1,len(r2)-1,len(r3)-1))
print('p',p,'cases',cnt,'pair-survivors',len(surv),'time',round(time.time()-t0))
for s in surv: print(' ',s)
