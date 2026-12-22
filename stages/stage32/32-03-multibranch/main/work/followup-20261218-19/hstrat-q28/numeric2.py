import pickle
from mpmath import mp,mpf
mp.dps=50
sols=pickle.load(open('/tmp/q28/sols_num.pkl','rb'))
sols=[{k:-v for k,v in s.items()} for s in sols]
def tr(a,b,c): return ((a-c)/(b-c), b*(a-c)/(a*(b-c)), (a-c)*(b-1)/((b-c)*(a-1)))
def inv(a,b,c):
 ap,bp,cp=tr(a,b,c); return (a+ap)+2*(b+bp)+3*(c+cp)
vals=[inv(s['a'],s['b'],s['c']) for s in sols]
pairs=[]
used=set()
for i,v in enumerate(vals):
 if i in used: continue
 close=[j for j,w in enumerate(vals) if abs(v-w)<mpf('1e-30')]
 pairs.append(close); used.update(close)
print('inv distinct groups',len(pairs),'sizes',sorted(len(p) for p in pairs))
s=sols[0]; ap,bp,cp=tr(s['a'],s['b'],s['c'])
dists=sorted((abs(s2['a']-ap)+abs(s2['b']-bp)+abs(s2['c']-cp),i) for i,s2 in enumerate(sols))
print('closest transformed',dists[:2])
# check D and F(y) for sol0
a,b,c,k,s0,s1,s2,h,y=[s[v] for v in ['a','b','c','k','s0','s1','s2','h','y']]
for X in [mpf(0),mpf(2),mpf(-1)]:
 P=k*(X-a)**4*(X-b)**2*(X-c); Q=X**2*(X-1); C3=X**3+s2*X**2+s1*X+s0
 print(X,'D',P-Q-k*C3**2*(X-h))
print('F(y)',k*(y-a)**4*(y-b)**2*(y-c)+y**2*(y-1))
