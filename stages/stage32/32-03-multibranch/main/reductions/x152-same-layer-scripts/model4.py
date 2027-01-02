# 正しい形 (C1^μ): N_V(H) = H（印を動かさない中心化群が自明）での模型探し。
# 条件: (A) S=G/P 推移（自動）, (C1) N_G(P)=P, (C1^μ) N_V(H)=H, 橋 P∩V = τPτ^-1∩V,
#       同じ層で V 軌道が別: τ ∉ V P,  f2 ≠ f1: τ ∉ P。非退化のため V≠1, H≠1 も数える。
import itertools
exec(open("model.py").read().split("def run(n)")[0])
def normalizer_in(K,H): return frozenset(g for g in K if conj(g,H)==H)
def run4(n):
    G=frozenset(itertools.permutations(range(n)))
    subs=subgroups(G,n)
    NG={H:normalizer(G,H) for H in subs}
    tot=0; nondeg=0; shown=0
    for P in subs:
        if len(P)==len(G) or NG[P]!=P: continue
        for V in subs:
            H=P&V
            if normalizer_in(V,H)!=H: continue
            VP={compose(v,p) for v in V for p in P}
            for t in G:
                if t in P or t in VP: continue
                if conj(t,P)&V!=H: continue
                tot+=1
                if len(V)>1 and len(H)>1:
                    nondeg+=1
                    if shown<3:
                        shown+=1
                        print("  例: P=%s\n      V=%s\n      H=%s tau=%s"%(sorted(P),sorted(V),sorted(H),t))
    print("n=%d 総数 %d、V≠1 かつ H≠1 のもの %d"%(n,tot,nondeg),flush=True)
for n in (3,4,5): run4(n)
