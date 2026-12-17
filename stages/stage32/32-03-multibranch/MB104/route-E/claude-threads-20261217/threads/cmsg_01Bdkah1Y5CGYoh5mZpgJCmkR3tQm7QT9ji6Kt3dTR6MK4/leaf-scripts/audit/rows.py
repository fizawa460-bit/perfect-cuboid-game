import chain_ind as C
for lab,cst,tc,wC,E,lo,hi in [("K_near",3,1.5,0.0,2/3,18,25),("C'",11,49/6,2/7,26/49,23,30)]:
    b0=C.bound(cst,tc,C.I.KN,step=0.1,Tlo=lo,Thi=hi,d=0.005,island=False,wC=wC,E=E)
    b1=C.bound(cst,tc,C.K2,step=0.1,Tlo=lo,Thi=hi,d=0.005,wC=wC,E=E)
    print(lab,"old K no island %.3f (T*=%.1f) | K''+island %.3f (T*=%.1f)"%(b0+b1),flush=True)
