import pickle,math,sys
from fractions import Fraction as Fr
import importlib.util
spec=importlib.util.spec_from_file_location('pp','padic_pp.py'); pp=importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
Q=pp.Q
d=pickle.load(open('rigid3v2_2_3_4.pkl','rb'))
targets=[('L',(0.0,0.25,0.5)),('L',(0.0,0.5,0.25)),('L',(0.25,0.0,0.25))]
for name,tg,kind,n,O,smin in d:
    if kind!='compact' or smin<1e-8 or (name,tg) not in targets: continue
    sq=[[Fr(float(O[i,j].real**2)).limit_denominator(400) for j in range(3)] for i in range(3)]
    rads=set()
    for j in range(3):
        for a in range(3):
            for b in range(3):
                q=sq[a][j]*sq[b][j]
                if q: rads.add(pp.sqf(q.numerator*q.denominator))
    rads.discard(1); dd=rads.pop(); Q.d=dd
    gens=[[[Q((1 if r==i else -1) if r==c else 0) for c in range(3)] for r in range(3)] for i in range(3)]
    gens+=[pp.exact_rot([sq[i][j] for i in range(3)],[O[i,j] for i in range(3)],dd) for j in range(3)]
    key=lambda M: tuple((x.a,x.b) for r in M for x in r)
    I=[[Q(1 if i==j else 0) for j in range(3)] for i in range(3)]
    seen={key(I)}; fr=[I]; cap=20000; maxden=0
    while fr and len(seen)<=cap:
        nf=[]
        for A in fr:
            for g in gens:
                B=pp.mm(A,g); k=key(B)
                if k not in seen:
                    seen.add(k); nf.append(B)
                    for r in B:
                        for x in r: maxden=max(maxden,x.a.denominator,x.b.denominator)
        fr=nf
    print(name,tg,'d',dd,'size',len(seen),'(capped)' if fr else '(finite)','maxden',maxden)
