import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import chain_c2 as C
pi=math.pi
def parts(T,eps0=0.235,row="C''"):
    cst,tc,wC,wE=C.ROWS[row]
    La=C.sup(lambda m: C.err(T,m,m,0)<C.L,0.0,T)
    rf=C.sup(lambda m: C.err(T,m+1,La,1)<eps0 and T-m-2>=C.TAU,0.0,T)
    T0=T-C.Rc; NL=C.nv(T0,T); fw=C.nv(0.0,C.L)+max(0.5,wE)*C.nv(C.L,T); fL=C.nv(T-C.L,T); Nlow=C.nv(0.0,T)
    print("T=%.3f La=%.3f rf=%.3f  NL=%.3g sigLF=%.3g fw=%.3g fL=%.3g Nlow=%.3g"%(T,La,rf,NL,C.SIG*C.LF(T0),fw,fL,Nlow))
for T in (16.745,16.87): parts(T)
