# 具体的な模型（S4）の確かめ: 脚 = {0,1,2,3}（G=S4 が置換で作用）、f1=0、τ=(01)(23)、f2=τ f1=1、
# 印の安定化群 V=<(23)>、Σ は自明。
import itertools
def comp(a,b): return tuple(a[b[i]] for i in range(4))
def inv(a):
    r=[0]*4
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
G=list(itertools.permutations(range(4)))
P=[g for g in G if g[0]==0]                 # Stab(f1)
t=(1,0,3,2)                                  # τ=(01)(23)
V=[(0,1,2,3),(0,1,3,2)]                      # <(23)>
f1=0; f2=t[f1]
Stab=lambda x:[g for g in G if g[x]==x]
H1=sorted(set(Stab(f1))&set(V)); H2=sorted(set(Stab(f2))&set(V))
NGP=[g for g in G if sorted(comp(comp(g,p),inv(g)) for p in P)==sorted(P)]
NVH=[g for g in V if sorted(comp(comp(g,h),inv(g)) for h in H1)==sorted(H1)]
Vorb=lambda x:sorted({v[x] for v in V})
print("(A) S={0,1,2,3} は G で推移的:", sorted({g[0] for g in G})==[0,1,2,3])
print("(C1) N_G(P)=P:", sorted(NGP)==sorted(P))
print("橋 Stab_V(f1)=Stab_V(f2):", H1==H2, H1)
print("(C1^mu) N_V(H)=H:", sorted(NVH)==H1)
print("V 軌道 f1:",Vorb(f1)," f2:",Vorb(f2)," → 別の軌道:", Vorb(f1)!=Vorb(f2))
print("f2≠f1（Σ 自明なので自明な組でない）:", f2!=f1)
# 文字どおりの (C1^): N_G(H)=H か
NGH=[g for g in G if sorted(comp(comp(g,h),inv(g)) for h in H1)==H1]
print("文字どおりの (C1^) N_G(H)=H:", sorted(NGH)==H1, " |N_G(H)|=",len(NGH))
