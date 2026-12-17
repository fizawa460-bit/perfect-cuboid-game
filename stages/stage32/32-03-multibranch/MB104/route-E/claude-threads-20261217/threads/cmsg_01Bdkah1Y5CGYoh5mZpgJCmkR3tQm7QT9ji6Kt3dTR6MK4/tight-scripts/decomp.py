# decomposition of the non-good count M(T) at the optimum of shellsK (iv)
import math, sys
sys.path.insert(0,'.')
import shells as S, shellsK as K
log=math.log; L10=S.L10; lse=S.lse
la=16.81*L10
T=30.0
k=4
Lam=T-S.kappaT(T); rho=(Lam-S.L)/2; rf=S.rho_f(T)
f=log(k)+S.logNv(T)
near=log(k)+S.logNv(S.ch['R0'])
r=(T-S.kappaT(T))/2-S.L
nearT=log(k)+S.logNv(T+S.L/2)
flo=log(S.sig*k*2*math.pi/S.A_V)+S.g['lsinh'](T)
area=log(2*math.pi)+la-log(S.A_V)-S.c_new*(r-S.r1)
print("T=%.1f Lam=%.2f rho=%.2f rf=%.2f"%(T,Lam,rho,rf))
for nm,v in [("f=4Nv(T)",f),("lnear 4Nv(R0)",near),("4Nv(T+l/2)",nearT),("floor sigma k 2pi sinhT/AV",flo),("area 2pi a e^-c(r-r1)/AV",area)]:
    print("%-30s %.2f"%(nm,v/L10))
U=K.U
d1=U(rf-rho); d2=U(Lam-L-rho) if False else U(Lam-S.L-rho)
print("U(rf-rho)=%.3e U(Lam-l-rho)=%.3e"%(d1,d2))
Mbad=lse(lse(near,nearT),lse(flo,area))
print("near+Mbad %.2f"%(Mbad/L10))
ft=log(5+3*K.KF)+f; dt=log(d1+2*d2)+log(1+K.KF)+Mbad
print("f-term %.2f  decayed-term %.2f  total %.2f ; 5.5*M -> %.2f"%(ft/L10,dt/L10,lse(ft,dt)/L10,(log(5.5)+lse(ft,dt))/L10))
