# re-prove the failed leaves of group 2000 with group 2001 (soundness: elsewhere Δ2001 = Δ2000 + Δ547 + 69/70 Δ640 >= Δ2000 >= 0 off-wall)
import sys,os,glob,pickle,time
sys.path.insert(0,'/home/user/s44/c2N')
from fractions import Fraction as Fr
from exact2d import *
FAIL=sys.argv[1]
tot=0; allf=0
for fn in sorted(glob.glob(FAIL+'/*.fail')):
    cell=os.path.basename(fn)[:-5]
    terms,reg=pickle.load(open(f'inst/{cell}.pkl','rb'))
    T=gterms_to_q(terms,drop=())
    for k,(rows,F) in enumerate(pickle.load(open(fn,'rb'))):
        c=[tuple(Fr(x) for x in r) for r in rows]+reg_to_cons(reg,drop=())
        t0=time.time(); nodes,lv,fl,st=solve_any(T,c,5)
        tot+=lv; allf+=len(fl)+len(st)
        print(cell,k,'leaves',lv,'fail',len(fl),'left',len(st),'sec',round(time.time()-t0),flush=True)
        if fl: pickle.dump(fl,open(f'{cell}_{k}.fail2','wb'))
print('total leaves',tot,'fail+left',allf)
