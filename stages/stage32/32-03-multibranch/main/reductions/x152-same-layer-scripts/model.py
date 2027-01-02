# 有限の G 集合の模型で、(A)・(C1)・(C1^)・橋（Stab 一致）が成り立つのに
# 同じ層の2つの濃くした軌道が別物（Σ で移らない）になる例を探す。
# 記号: G = ガロア群の像, P = Stab(f1), tau ∈ G で f2 = tau f1（Σ は自明に取る）,
#       V = Stab(印 v)（X = G/V の点）。H = P∩V。
# 条件: (A) S = G/P は推移的（自動）
#       (C1) N_G(P) = P, (C1^) N_G(H) = H
#       橋 P∩V = tau P tau^-1 ∩ V
#       軌道が別: tau P ∩ V = 空（(tau f1; v) が G(f1; v) に入らない）
#       f2 ≠ f1: tau ∉ P
#       印が両脚の奇点に入る: x ∈ O_{f1}, x ∈ tau O_{f1}（O_{f1} = P x ∪ P tau^-1 x で満たす）
import itertools, sys
def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))  # a∘b
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def gen_group(gens,n):
    e=tuple(range(n)); G={e}; fr=[e]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=compose(h,g)
                if k not in G: G.add(k); nf.append(k)
        fr=nf
    return frozenset(G)
def subgroups(G,n):
    # 2元生成の部分群を全部（S4・S5 では全部の部分群が2元生成）
    Gl=sorted(G); seen=set(); out=[]
    for a in Gl:
        for b in Gl:
            H=gen_group([a,b],n)
            if H not in seen: seen.add(H); out.append(H)
    return out
def conj(t,H): ti=inv(t); return frozenset(compose(compose(t,h),ti) for h in H)
def normalizer(G,H): return frozenset(g for g in G if conj(g,H)==H)
def run(n):
    G=frozenset(itertools.permutations(range(n)))
    subs=subgroups(G,n)
    print("n=%d |G|=%d 部分群 %d"%(n,len(G),len(subs)))
    found=0
    for P in subs:
        if len(P)==len(G) or normalizer(G,P)!=P: continue        # (C1)
        for V in subs:
            H=P&V
            if normalizer(G,H)!=H: continue                      # (C1^)
            for t in G:
                if t in P: continue                              # f2 ≠ f1
                if conj(t,P)&V!=H: continue                      # 橋
                tP=frozenset(compose(t,p) for p in P)
                if tP&V: continue                                # 軌道が別
                found+=1
                if found<=3:
                    print(" 例: |P|=%d |V|=%d |H|=%d tau=%s"%(len(P),len(V),len(H),t))
    print(" 例の総数（P,V,tau の組）:",found)
    return found
for n in (3,4,5):
    run(n)
