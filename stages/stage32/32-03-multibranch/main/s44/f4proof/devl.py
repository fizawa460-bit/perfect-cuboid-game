import pickle, itertools
from fractions import Fraction as Fr
D=pickle.load(open('disj.pkl','rb'))
def ev(f,x): return f[0]*x[0]+f[1]*x[1]+f[2]*x[2]+f[3]*x[3]+f[4]
def cnt(o,x):
    if any(ev(c,x)!=0 for c in o['cons']): return 0
    free=o['free']
    def valid(yf):
        vals={}
        for e,f,cf in o['ys']:
            val=ev(f,x)-sum(c*y for c,y in zip(cf,yf))
            if val.denominator!=1 or val<1: return False
            vals[e]=val
        for e,y in zip(free,yf): vals[e]=y
        return all(vals[e]>=2 for e in o['ge2'])
    if not free: return int(valid(()))
    B=int(max(x))+3
    return sum(valid(yf) for yf in itertools.product(range(1,B+1),repeat=len(free)))
def active(s,t,c1,c2):
    res=[]
    for k,o in enumerate(D):
        x=(s,t,c1,c2) if o['kind']=='END' else (s+1,t+1,c1,c2)
        n=cnt(o,x)
        if n: res.append((k,n))
    return res
def delta(s,t,c1,c2):
    return sum((o['w'] if o['kind']=='START' else -o['w'])*n for k,n in active(s,t,c1,c2) for o in [D[k]])
if __name__=="__main__":
    import subprocess
    for c in ((2,5),(1,1),(3,7)):
        out=subprocess.run(['./latc','sk3.txt','24',str(c[0]),str(c[1])],capture_output=True,text=True).stdout
        L={tuple(map(int,l.split()[:2])):int(l.split()[2]) for l in out.split('\n') if l}
        g=lambda s,t:L.get((s,t),0); bad=0
        for s in range(0,22,2):
            for t in range(0,22,2):
                if delta(s,t,*c)!=g(s+1,t+1)-g(s,t): bad+=1
        print(c,'mismatch',bad)
