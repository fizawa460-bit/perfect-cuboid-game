import pickle,itertools
from decimal import Decimal as Dm,getcontext
getcontext().prec=60
exec(open('controls.py').read().split("def jq")[0])
D='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/fill10/'
def jl(a,b,c,d):
    lam=((c-a)*(d-b))/((c-b)*(d-a)); t=lam*lam-lam+1
    return 256*t*t*t/(lam*lam*(lam-1)*(lam-1))
def js(f):
    d=pickle.load(open(D+f,'rb'))
    L=[Cx(Dm(a),Dm(b)) for y in (2,3,4,5) for a,b in d['odd'][y][0]]
    return sorted([float(jl(*q).ab()) for q in itertools.combinations(L,4)])
for a,b in [('0016','0123'),('0017','0100'),('0020','0103'),('0024','0049'),('0026','0086')]:
    A=js('q_c6_015444_%s.pkl'%a); B=js('q_c6_015444_%s.pkl'%b)
    print(a,b,' '.join('%.2e'%(abs(x-y)/x) for x,y in zip(A,B)))
    print('    |j|:',' '.join('%.1e'%x for x in A))
