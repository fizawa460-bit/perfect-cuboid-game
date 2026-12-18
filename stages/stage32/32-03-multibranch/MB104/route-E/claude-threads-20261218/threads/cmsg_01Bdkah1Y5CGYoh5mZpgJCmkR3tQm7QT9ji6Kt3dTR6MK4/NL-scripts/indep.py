# Independent evaluation of the new chain at given T (formulas re-typed; only geometry helpers from the audited chain.py).
import sys,math; sys.path.insert(0,sys.argv[1])
import chain as G     # audited helpers: err, sup, band, nv, LF, Dinv, constants, S, DIA
pi=math.pi; c=G.c; r1=G.r1; Rc=G.Rc; L=G.L; SIG=G.SIG
def at(T,eps0=0.235,t=2.0,e=2.055543,row=(9,5.5,2/11,6/11),starts=(G.S,G.DIA)):
    cst,tc,wC,wE=row
    La=G.sup(lambda m: G.err(T,m,m,0)<L,0.0,T)
    rf=G.sup(lambda m: G.err(T,m+1,La,1)<eps0 and T-m-2>=G.TAU,0.0,T)
    K=G.LF(T)+8*pi                                   # Lemma G: steady-state constant of E^T
    b1=G.band(G.Dinv(T-Rc),G.Dinv(T))                 # Lemma F: lost cell area (y-count)
    b2=G.band(G.Dinv(T-L-Rc),G.Dinv(T))               # Lemma F2: lost share area (C-count)
    fw=G.nv(0,L)+max(0.5,wE)*G.nv(L,T); Nlow=G.nv(0,T)
    sC=La-t
    # E^T(s) <= alpha*a + beta + K,   with (alpha,beta) from a start
    def E(s,start):
        if start is None: return 2*pi*math.exp(-c*(s-r1)),0.0
        s1,u,Ca,Cb=start
        f=math.exp(-c*(s-s1)); return (2*pi-u*(2-Ca))*f, -u*(4-Cb-Nlow)*f
    best=math.inf
    # |C| <= Ca a + Cb, where Ca,Cb use the plain decay (as in the audited chain) for the start's |P| bound
    Ca=(3/(2*pi))*(2*pi/3)/e*2*pi*math.exp(-c*(sC-r1)); Cb=(K+b2)/e
    for st in [None]+[(s1,u,Ca,Cb) for s1,u in starts if rf-Rc>=s1 and sC>=s1]:
        ya,yb=E(rf-Rc,st); ca,cb=E(sC,st)
        y_a=1.5/pi*ya; y_b=1.5/pi*(yb+K+b1)            # y(rho_f) <= (3/2pi)[E^T(rho_f-Rc)+b1]
        C_a=ca/e; C_b=(cb+K+b2)/e                      # |C| <= [E^T(La-t)+b2]/e
        A=y_a+(1+wC)*C_a; B=fw+y_b+(1+wC)*C_b
        if tc*A<1: best=min(best,(cst+tc*B)/(1-tc*A))
    return math.log10(best),La,rf
if __name__=='__main__':
    for T in (16.86,16.87,16.875,16.88,16.885,16.89,16.9):
        print(T,"%.5f La=%.4f rf=%.4f"%at(T))
