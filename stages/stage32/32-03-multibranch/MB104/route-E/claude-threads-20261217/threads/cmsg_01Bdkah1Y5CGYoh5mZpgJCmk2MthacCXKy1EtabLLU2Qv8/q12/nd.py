import pickle,sys
from fractions import Fraction as Fr
sys.path.insert(0,'.')
from fac import factor
P=pickle.load(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/q10/iotaq0211.pkl','rb'))
d=P['d']  # descending monic
c=Fr(d[-1])*(-1)**(len(d)-1)   # product of roots
print('deg',len(d)-1,'prod of delta =',float(c))
for name,n in (('num',c.numerator),('den',c.denominator)):
    f=factor(n); print(name,{k:v for k,v in sorted(f.items(),key=lambda t:str(t[0]))})
