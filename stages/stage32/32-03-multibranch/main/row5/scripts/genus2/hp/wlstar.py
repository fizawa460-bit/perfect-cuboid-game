"""Star version: 6 ODE integrations from each odd point W_j to a common base m0; all 15 pair cycles from them.
Returns j(E'') with lattice from the saturated integer kernel."""
import numpy as np, pickle, sys
sys.path.insert(0, '/tmp/g2'); import paths
def c2(z): z = complex(z); return f"({z.real:.17g}+({z.imag:.17g})*I)"
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j
JF = open('/tmp/g2/hp/jfrom.wl').read()
def base(W):
    best = None
    c = W.mean(); sc = max(abs(W - c))
    for rr in np.linspace(0, 1.5, 16):
        for th in np.linspace(0, 2*np.pi, 48, endpoint=False):
            m = c + rr * sc * np.exp(1j * th)
            if min(abs(m - W)) < 0.05 * sc: continue
            dm = min(paths.seg_dist(W[k], W[j], m) for j in range(6) for k in range(6) if k != j)
            if best is None or dm > best[0]: best = (dm, m)
    return best
def gen(fn, ci, pair=(0, 1), wpi=52, pg=42, dig=40):
    d = pickle.load(open(fn, 'rb')); n = d['n']; x, an, au = d['covers'][ci]
    crit = []; ys = []
    for y in range(6):
        for c in an[y][1]: crit.append(c); ys.append(y)
    K = len(crit)
    others = [y for y in range(6) if y not in pair]
    oddl = [(y, z) for y in others for z in an[y][0]]
    ydb = pair[0] if an[pair[0]][1] else pair[1]
    kd = [k for k in range(K) if ys[k] == ydb][0]
    W = np.array([(z - R1) / (z - R2) for _, z in oddl])
    dm, m0 = base(W)
    a0 = ",".join(c2(v) for v in x[:n + 1]); b0 = ",".join(c2(v) for v in x[n + 1:]); cr = ",".join(c2(c) for c in crit)
    odd0 = ",".join("{%d,%s}" % (y, c2(z)) for y, z in oddl)
    return dm, f"""{JF}
Module[{{n={n},a0,b0,c0,ys={{{','.join(map(str,ys))}}},odd0={{{odd0}}},av,bv,cv,P,Q,gg,eqs,vars,sol,rr,W,dd,mobf,sp,res,m0,R,sg,J,per,wp=72}},
a0=SetPrecision[{{{a0}}},wp];b0=SetPrecision[{{{b0}}},wp];c0=SetPrecision[{{{cr}}},wp];
av=Array[AA,n+1,0];bv=Array[BB,n+1,0];cv=Table[If[k<=3,c0[[k]],CC[k]],{{k,{K}}}];
P[t_]:=av.t^Range[0,n];Q[t_]:=bv.t^Range[0,n];
gg[y_,t_]:=Switch[y,0,P[t],1,-Q[t],2,P[t]-Q[t],3,P[t]+Q[t],4,P[t]-I Q[t],5,P[t]+I Q[t]];
SeedRandom[1];rr=SetPrecision[RandomReal[{{-1,1}},2n+2],wp];
eqs=Join[Flatten[Table[{{(gg[ys[[k]],t]/.t->cv[[k]])==0,(D[gg[ys[[k]],t],t]/.t->cv[[k]])==0}},{{k,{K}}}]],{{rr.Join[av,bv]==rr.Join[a0,b0]}}];
vars=Join[av,bv,Table[CC[k],{{k,4,{K}}}]];
sol=Quiet[FindRoot[eqs,Transpose[{{vars,Join[a0,b0,c0[[4;;]]]}}],WorkingPrecision->wp,MaxIterations->100]];
res=Max[Abs[(eqs/.Equal->Subtract)/.sol]];
mobf[z_]:=(z-SetPrecision[{c2(R1)},wp])/(z-SetPrecision[{c2(R2)},wp]);
W=Table[mobf[t/.Quiet[FindRoot[(gg[o[[1]],t]/.sol)==0,{{t,SetPrecision[o[[2]],wp]}},WorkingPrecision->wp]]],{{o,odd0}}];
dd=mobf[cv[[{kd+1}]]/.sol];m0=SetPrecision[{c2(m0)},wp];
sp[a_,m_,oth_]:=Module[{{c=m-a,g,s0,f1,f2,u}},
  g=c/(a-oth);s0=Sqrt[Times@@(a-oth)];
  f1=NIntegrate[2 Sqrt[c] (a+c u^2-dd)/(s0 Times@@Sqrt[1+g u^2]),{{u,0,1}},WorkingPrecision->{wpi},PrecisionGoal->{pg},MaxRecursion->40];
  f2=NIntegrate[2 Sqrt[c]/(s0 Times@@Sqrt[1+g u^2]),{{u,0,1}},WorkingPrecision->{wpi},PrecisionGoal->{pg},MaxRecursion->40];
  {{Sqrt[c] s0 Times@@Sqrt[1+g],f1,f2}}];
R=Table[sp[W[[j]],m0,Delete[W,j]],{{j,6}}];
sg=Table[If[Abs[R[[j,1]]-R[[1,1]]]<Abs[R[[j,1]]+R[[1,1]]],1,-1],{{j,6}}];
J=Table[sg[[j]] R[[j,{{2,3}}]],{{j,6}}];
per=Flatten[Table[2 (J[[j]]-J[[k]]),{{j,5}},{{k,j+1,6}}],1];
{{N[res,3],Max[Abs[Abs[R[[All,1]]]-Abs[R[[1,1]]]]],jfrom[per]}}]"""
if __name__ == '__main__':
    dm, code = gen(sys.argv[1], int(sys.argv[2]))
    open(sys.argv[3], 'w').write("ToString[" + code.replace(JF, '').strip() + ",InputForm]")
    sys.stderr.write("min seg dist %.3g\n" % dm)
