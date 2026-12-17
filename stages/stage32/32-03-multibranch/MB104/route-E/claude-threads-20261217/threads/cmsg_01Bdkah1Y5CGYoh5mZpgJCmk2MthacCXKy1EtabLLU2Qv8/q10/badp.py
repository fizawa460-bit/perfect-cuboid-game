import pickle,glob
from math import lcm
exec(open('/home/user/q10/ddf.py').read().split('for L in (32,8):')[0].replace("res=pickle.load(open('layerpoly_a0.pkl','rb'))",""))
def ints_of(co):
    co=co[::-1]; den=lcm(*[c.denominator for c in co]); return den,[int(c*den) for c in co]
P={}
q=pickle.load(open('iotaq0211.pkl','rb'))
P['s16']=ints_of(q['s']); P['d16']=ints_of(q['d']); P['L32']=ints_of(pickle.load(open('layerpoly_a0.pkl','rb'))[32])
P['q21']=ints_of(pickle.load(open('poly1111_q2.pkl','rb'))[21])
W=pickle.load(open('w42.pkl','rb')); P['plus42']=ints_of(W['plus']); P['minus42']=ints_of(W['minus'])
d84,F=ints_of(pickle.load(open(glob.glob('n0inv_84_*.pkl')[0],'rb'))); P['f84']=(d84,F); P['sq42']=(d84,[F[k] for k in range(0,85,2)])
B={k:[] for k in P}; Z={k:[] for k in P}
for p in primes(20000):
    for k,(den,X) in P.items():
        if den%p==0: B[k].append(p); continue
        f=[x%p for x in X]; trim(f)
        if len(f)!=len(X) or len(pgcd(f,deriv(f,p),p))>1: B[k].append(p)
        if f and f[0]==0: Z[k].append(p)
for k in P: print(k,'bad',B[k],' const≡0:',Z[k])
