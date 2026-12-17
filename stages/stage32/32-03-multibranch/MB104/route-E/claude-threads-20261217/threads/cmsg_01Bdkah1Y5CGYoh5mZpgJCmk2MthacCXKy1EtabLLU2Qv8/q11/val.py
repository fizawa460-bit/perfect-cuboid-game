import pickle
from fractions import Fraction as Fr
exec(open('shift.py').read().split("d=asc(P['d'])")[0].replace("P=pickle.load","P0=pickle.load"))
B='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/q10/'
n84=pickle.load(open(B+'n0inv_84_False_False_False_False.pkl','rb'))
lp=pickle.load(open(B+'layerpoly_a0.pkl','rb'))
w=pickle.load(open(B+'w42.pkl','rb'))
for p in (3,5):
    polygon(asc(n84),p,f'1111 84 (1/n0) p={p}')
    polygon(asc(lp[32]),p,f'0211 32 (n0) p={p}')
    for k in w: polygon(asc(w[k]),p,f'1111 w42 {k} p={p}')
print(str(lp[32][:3])[:300])
