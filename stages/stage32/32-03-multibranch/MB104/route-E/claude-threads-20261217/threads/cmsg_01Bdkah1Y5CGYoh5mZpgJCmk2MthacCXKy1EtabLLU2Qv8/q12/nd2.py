import pickle,sys
from fractions import Fraction as Fr
sys.path.insert(0,'.')
from fac import factor
w=pickle.load(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/q10/w42.pkl','rb'))
for k,d in w.items():
    d=[Fr(x) for x in d]; d=[x/d[0] for x in d]
    c=d[-1]*(-1)**(len(d)-1)
    print(k,'deg',len(d)-1,'sign',1 if c>0 else -1,'nonzero coeff parity:',[i for i,x in enumerate(d) if x!=0][:6])
    for name,n in (('num',c.numerator),('den',c.denominator)):
        f=factor(n); print(' ',name,{k:v for k,v in sorted(f.items(),key=lambda t:str(t[0]))})
