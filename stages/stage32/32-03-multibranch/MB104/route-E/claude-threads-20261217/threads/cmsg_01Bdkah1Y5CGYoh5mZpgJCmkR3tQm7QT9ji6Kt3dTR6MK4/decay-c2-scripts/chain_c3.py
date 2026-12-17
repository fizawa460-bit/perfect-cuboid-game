import math, os
os.chdir('/home/user/work')
exec(open('comb2.py').read().split("old=g['log_untransportable']")[0])
def make_lu(parts):
    # parts: list of (log prefactor relative to 2 pi a, r0, c); area bound = min over parts
    def lu2(la, ch, k, c_unused, Kshort=0.0, coef=1/3, lemma="P''", r0_=None):
        rb=lambda t: g['rbad'](t,coef); L=g['L']
        rmin=max(p[1] for p in parts)
        tmin=ch["R0"]
        while rb(tmin) < rmin + L/2: tmin += 0.01
        def area(t):
            return min(log(2*math.pi)+la+lp-cc*(rb(t)-r0-L/2) for lp,r0,cc in parts)
        f=lambda t: lse(log(k)+g['logNv'](t), area(t)-log(g['A_V']))
        # scan then golden refine
        ts=[tmin+0.05*i for i in range(int((3*la+200)/0.05))]
        best=min(ts,key=f)
        lo,hi=max(tmin,best-0.1),best+0.1; gg=(math.sqrt(5)-1)/2
        for _ in range(100):
            m1=hi-gg*(hi-lo); m2=lo+gg*(hi-lo)
            if f(m1)<f(m2): hi=m2
            else: lo=m1
        return min(f(lo),f(tmin),f(best))
    return lu2
rows=[("C' (24), 19x",11,155.17),("Psi16 + GB + matched",11,74.50),("K_near + GB + matched",1,18.50)]
sig_=sig
Pdd=(0.0,r1,c_new)
Pddd=(math.log(1.24),0.5901,0.4471)
for lab,parts in [("P'' only",[Pdd]),("P''' only",[Pddd]),("min(P'',P''')",[Pdd,Pddd])]:
    g['log_untransportable']=make_lu(parts)
    print(lab, ["%s: %.2f/%.2f"%(n,*bound(cst,tc,seedless=1,c=c_new)) for n,cst,tc in rows])
# relevant depth at the fixed point for row 1
la=31.01*math.log(10)
rb=lambda t: g['rbad'](t,1/3); L=g['L']
f=lambda t: lse(log(4)+g['logNv'](t), log(2*math.pi)+la-c_new*(rb(t)-r1-L/2)-log(g['A_V']))
ts=[ch['R0']+0.05*i for i in range(4000)]
tb=min(ts,key=f); print("optimal t=%.2f, rbad-L/2=%.2f"%(tb, rb(tb)-L/2))
