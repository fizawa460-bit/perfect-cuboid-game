import math
exec(open('hyb.py').read().split('for name,const,tc')[0])
log=math.log; al=g['ALPHA']; sig=math.sqrt(1+al*al); c_new=1/sig; r1=math.asinh(1/sig)
def lu(la, ch, k, c, Kshort=0.0, coef=1/3, lemma="P''", r0=r1):
    rb=lambda t: g['rbad'](t,coef); L=g['L']
    lpref=log(2*math.pi)+la
    tmin=ch["R0"]
    while rb(tmin) < r0 + L/2: tmin += 0.01
    f=lambda t: lse(log(k)+g['logNv'](t), lpref-log(g['A_V'])-c*(rb(t)-r0-L/2))
    lo,hi=tmin,tmin+3*la+200; gg=(math.sqrt(5)-1)/2
    for _ in range(200):
        m1=hi-gg*(hi-lo); m2=lo+gg*(hi-lo)
        if f(m1)<f(m2): hi=m2
        else: lo=m1
    return min(f(lo),f(tmin))
old=g['log_untransportable']
cases=[("Psi16",7,5.5),("H={id} (K_near)",1,1.5),("H={id,tau}",3,3.5),("H=A3",5,25/6),("H=S3 (C')",11,49/6)]
for lab,usep,sd in [("old",False,121),("P'' only",True,121),("19 only",False,19),("P''+19",True,19)]:
    g['log_untransportable']= lu if usep else old
    kw=dict(c=c_new) if usep else {}
    print(lab, ["%s %.2f/%.2f"%(n,*bound(cst,tc,seedless=sd,**kw)) for n,cst,tc in cases])
