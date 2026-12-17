from symcount import Ncon, typ, factorial
import sys,time
def t14(p): m=(p-1)//2; return tuple(sorted([4]*(m//2)+[1]+([2] if m%2 else []),reverse=True)) # placeholder
def one2(p): m=(p-1)//2; return tuple([2]*m+[1])
def cnt(p,mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    v=Ncon(p,tuple(sorted(mus)));assert v%factorial(p)==0;return v//factorial(p)
def s_opp(p,a,r):  # tau_r: swap ±i (digit r), a at ±1 fixed points: needs a even
    from symcount import s_count; return s_count(p,a,a,r)
def s_neg(p,a,r):
    m=(p-1)//2
    if m%2: return 0
    q=tuple([4]*(m//2)+[1])
    return cnt(p,(q,q,typ(p,a),typ(p,r)))
def s_adj(p,a,r):
    return cnt(p,(one2(p),one2(p),one2(p),typ(p,r),typ(p,a)))
p=int(sys.argv[1]); a0=int(sys.argv[2])
for p in [p]:
    m=(p-1)//2;t=time.time()
    for a in range(a0,m+1):
        r=m-a
        if a>=r: continue
        print(p,"{%d,%d,%d,%d}"%(a,a,r,r),"opp: s_r(swap r)=",s_opp(p,a,r),"s_a=",s_opp(p,r,a),"s_neg=",s_neg(p,a,r),"| adj s=",s_adj(p,a,r),flush=True)
    print("time %.1f"%(time.time()-t))
