# shared term builder with integrality of y-rows enforced (z = L w + rho split); negative terms must normalize
from exact2d import *
from pre2 import prep
from integ import integralize
def build_T(fn, n=4):
    out,reg=prep(fn,keep_S_eq=True)
    out2=[]
    for (eqs,ys),mu in out:
        for R,rho in integralize(list(ys),2):
            out2.append(((eqs,tuple(R)),mu))
    T=terms_from_prep(out2); cons=reg_to_cons(reg)
    T2=[]
    for mu,rows in T:
        r=rows if rows_good(rows) else normalize_rows(rows)
        if r is None:
            if mu<0: raise ValueError('negative term without unimodular normalization')
            continue
        T2.append((mu,r))
    return T2,cons
