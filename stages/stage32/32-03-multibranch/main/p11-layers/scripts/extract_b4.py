"""Shrink a refined_<D>.pkl (all 33 coordinates) to b4_<D>.pkl (only b4 = -sum of the roots of D). usage: python extract_b4.py <D>"""
import pickle, sys, os
from flint import acb, arb, ctx
D=int(sys.argv[1]); ctx.prec=int(D*3.33)+64
src=pickle.load(open(f'refined_{D}.pkl','rb'))
out=pickle.load(open(f'b4_{D}.pkl','rb')) if os.path.exists(f'b4_{D}.pkl') else {}
for k,s in src.items():
    if k in out: continue
    b=-sum(acb(arb(a),arb(c)) for a,c in s[5:10])
    out[k]=(b.real.mid().str(D,radius=False),b.imag.mid().str(D,radius=False))
pickle.dump(out,open(f'b4_{D}.pkl','wb')); print('b4 values',len(out))
