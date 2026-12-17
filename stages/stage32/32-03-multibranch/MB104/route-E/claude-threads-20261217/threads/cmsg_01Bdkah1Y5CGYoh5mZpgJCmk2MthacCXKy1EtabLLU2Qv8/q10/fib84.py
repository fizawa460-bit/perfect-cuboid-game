exec(open('/home/user/k2/npk.py').read().split('K={}')[0])
import pickle
legs=[]
for a,b,(n,fl) in zip(A,B,info):
    if sum(1 for x in info if x==(n,fl))==84:
        q=div(a,b); legs.append((complex(float(a.r),float(a.i)),complex(float(b.r),float(b.i)),q*q,a,b))
print(len(legs))
fib=[]
used=set()
for i,(a,b,q2,A_,B_) in enumerate(legs):
    if i in used: continue
    F=[j for j,l in enumerate(legs) if abs(float(l[2].r-q2.r))+abs(float(l[2].i-q2.i))<1e-30*(1+abs(float(q2.r)))]
    used|=set(F); fib.append(F)
print('fibers',len(fib),set(len(F) for F in fib))
F=fib[0]
for j in F: print(legs[j][0],legs[j][1])
pickle.dump([(F,[(legs[j][3],legs[j][4]) for j in F]) for F in fib],open('/home/user/q10/fib84.pkl','wb'))
