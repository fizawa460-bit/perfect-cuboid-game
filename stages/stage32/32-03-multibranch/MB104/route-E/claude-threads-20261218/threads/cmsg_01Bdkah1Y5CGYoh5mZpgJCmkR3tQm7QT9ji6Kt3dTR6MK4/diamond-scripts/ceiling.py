"""Lonely-diamond ceiling for s <= l: in pants_tree surfaces every cone is a diamond member with outer pattern SSSS.
For s < l only n1 (n3) reach past the bigon, through e_b (e_a) near its midpoint; that crossing area is computed
(a) by the Lemma-K star model (SSSS - FFFF) and (b) exactly in Fermi coordinates about gamma
(cosh d = cosh h cosh t cosh u + sinh h sinh t, h = altitude 1.2264, area element cosh t du dt; collar width 0.44 > s-h).
True per-member coverage <= [2 pi + crossing]/4, so any valid per-P g(s) obeys g <= that, F >= (1-g/pi)e^{c(s-r1)}."""
import math, numpy as np, cases, geo
pi=math.pi; L=geo.L; c=1/math.sqrt(1+(pi/L)**2); r1=math.asinh(c)
h=math.asinh(math.sinh(L)*math.sin(pi/4))
def fermi(s,n=4000):
    # area of {t>0: cosh h cosh t cosh u + sinh h sinh t < cosh s}
    um=math.acosh(math.cosh(s)/math.cosh(h)) if s>h else 0
    if um==0: return 0.0
    u=(np.arange(n)+0.5)/n*um; tot=0.0
    for uu in u:
        A=math.cosh(h)*math.cosh(uu); B=math.sinh(h); C=math.cosh(s)
        # solve A cosh t + B sinh t = C for t>0
        R=math.sqrt(A*A-B*B); ph=math.atanh(B/A); tt=math.acosh(C/R)-ph
        if tt>0: tot+=math.sinh(tt)
    return 2*tot*um/n     # both sides of the foot
print("h=%.4f  collar half-width asinh(1/sinh(l))=%.4f"%(h,math.asinh(1/math.sinh(L))))
for s in [1.3,1.4,1.45,1.5,1.52]:
    ss=cases.RD(s,'S','S','S','S',N=1<<16); ff=cases.RD(s,'F','F','F','F',N=1<<16)
    model=4*(ss-ff); ex=2*fermi(s)
    g=(2*pi+ex)/4
    print("s=%.3f crossing model %.5f fermi %.5f | ceiling g<=%.5f  F>=%.4f"%(s,model,ex,g,(1-g/pi)*math.exp(c*(s-r1))))
