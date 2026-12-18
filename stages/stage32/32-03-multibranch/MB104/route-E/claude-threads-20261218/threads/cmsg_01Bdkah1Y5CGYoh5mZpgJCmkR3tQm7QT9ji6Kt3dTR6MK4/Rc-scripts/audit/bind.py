import sys; sys.path.insert(0,'.'); import mychain as M, math
for (T,rg,eps0) in ((16.49,1.2,0.549013),(16.87,1.0,0.235),(13.665,1.02,0.2759)):
    La=M.supbis(lambda m: M.err(T,m,m,0.0)<M.ell,0.0,T)
    rf_eps=M.supbis(lambda m: M.err(T,m+rg,La,rg)<eps0,0.0,T)
    rf_dep=T-rg-1-M.TAUS
    rho=(La-M.ell)/2
    print("T=%.3f rg=%.2f La=%.4f rf(eps)=%.4f rf(depth)=%.4f rf+l=%.3f<=La ; rho=%.3f err(rho+rg)=%.4f vs eps0 %.4f ; T-La/2-1=%.2f"%(T,rg,La,rf_eps,rf_dep,rf_eps+M.ell,rho,M.err(T,rho+rg,La,rg),eps0,T-La/2-1))
    # monotonicity of predicates
    ok=True; prev=True
    for i in range(1,4000):
        m=T*i/4000; p=M.err(T,m+rg,La,rg)<eps0
        if p and not prev: ok=False
        prev=p
    prev=True; ok2=True
    for i in range(1,4000):
        m=T*i/4000; p=M.err(T,m,m,0)<M.ell
        if p and not prev: ok2=False
        prev=p
    print("   predicates monotone (rf, La):",ok,ok2)
