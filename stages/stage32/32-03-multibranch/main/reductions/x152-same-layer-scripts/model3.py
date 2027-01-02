# 大きめの群で反例の模型を探す（S6、PSL(2,7) の 7 点作用、S3×S3、S4×S2）
import itertools, time
exec(open("model.py").read().split("def run(n)")[0])
def all_subgroups(G,n,maxgen=3):
    Gl=sorted(G)
    # 共役類の代表で a を絞り、b は全部 → 2元生成の部分群を全部、その共役も入れる
    reps=[]; seen_c=set()
    for g in Gl:
        if g in seen_c: continue
        cl={compose(compose(h,g),inv(h)) for h in Gl}
        seen_c|=cl; reps.append(g)
    subs=set()
    for a in reps:
        for b in Gl:
            subs.add(gen_group([a,b],n))
    # 共役で閉じる
    out=set()
    for H in subs:
        for h in Gl:
            out.add(conj(h,H))
    # 3元生成も少し足す（初等アーベル 2^3 など）: 2元生成の部分群に1つ足す
    if maxgen>=3:
        base=list(out)
        for H in base:
            if len(H)>16: continue
            for g in Gl:
                if g in H: continue
                K=gen_group(list(H)+[g],n)
                out.add(K)
    return list(out)
def search(G,n,name):
    t0=time.time()
    subs=all_subgroups(G,n)
    N={H:normalizer(G,H) for H in subs}
    sn=[H for H in subs if N[H]==H and len(H)<len(G)]
    print(name,"|G|=",len(G),"部分群",len(subs),"自己正規化",len(sn),"%.0fs"%(time.time()-t0),flush=True)
    found=0
    Pc=[P for P in sn]
    for P in Pc:
        for V in subs:
            H=P&V
            if H not in N: N[H]=normalizer(G,H)
            if N[H]!=H: continue
            for t in G:
                if t in P: continue
                if conj(t,P)&V!=H: continue
                if frozenset(compose(t,p) for p in P)&V: continue
                found+=1
                if found<=3: print("  例 |P|=%d |V|=%d |H|=%d tau=%s"%(len(P),len(V),len(H),t),flush=True)
    print("  総数",found,"%.0fs"%(time.time()-t0),flush=True)
def perm_from_cycles(n,cycles):
    p=list(range(n))
    for c in cycles:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
# S3×S3（6点）
a=perm_from_cycles(6,[(0,1)]); b=perm_from_cycles(6,[(0,1,2)]); c=perm_from_cycles(6,[(3,4)]); d=perm_from_cycles(6,[(3,4,5)])
search(gen_group([a,b,c,d],6),6,"S3xS3")
# S4×S2（6点）
a=perm_from_cycles(6,[(0,1)]); b=perm_from_cycles(6,[(0,1,2,3)]); c=perm_from_cycles(6,[(4,5)])
search(gen_group([a,b,c],6),6,"S4xS2")
# PSL(2,7) on 7 points
a=perm_from_cycles(7,[(0,1,2,3,4,5,6)]); b=perm_from_cycles(7,[(1,2,4),(3,6,5)]); c=perm_from_cycles(7,[(0,6),(2,3)])
G=gen_group([a,b,c],7); print("PSL27 order",len(G))
search(G,7,"PSL(2,7)")
# S6
search(frozenset(itertools.permutations(range(6))),6,"S6")
